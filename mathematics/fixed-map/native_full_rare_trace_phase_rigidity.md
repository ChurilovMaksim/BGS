# Exact interaction-clock symmetry rigidity and nonreal full rare returns

Registered scope: **BGS-TRACE-979**.

## Statement and scope

Let $N=41^n$ with $n\ge 2$, $T=5N/41$, and $U(s)=e^{isA_N}M_N$ be the original zero-boundary model. The bare scalar is defined by $M_N^T=\omega_N I$, and all traces below are normalized by $N$. Fix any nonzero real algebraic $s$, including the literal $N\cdot 10^{-80}$.

1. Among unitary and antiunitary conjugations permuting the actual $T$ kicks, even with an adjoint target and an arbitrary scalar phase at each date, only direct unitary cyclic shifts occur.
2. At every positive multiple $kT$, the phase-adjusted trace $z_k(s)=\omega_N^{-k}\mathrm{tr}_N(U(s)^{kT})$ is nonzero, its squared modulus is transcendental, and it lies on no line of algebraic slope. The phase-adjusted return spectrum has no nontrivial isometry of the circle.

These are exact nonidentity statements. They do not bound how close a return may be to either zero or one in a limit, control the signed Heisenberg-band sum, or settle BGS-TRACE-005 or BGS-BGS-001.

Use the raw modular Weyl convention from [TRACE-939](physical_native_bare_canonical_curvature.md): $v=(k,l)$, $L(k,l)=(3k+2l,4k+3l)$, $Q(v)=l^2-2k^2$, and $D_vD_w=e_N(\Omega(v,w)/2)D_{v+w}$ with $\Omega(v,w)=lk'-kl'$ and half taken modulo $N$. Reversing the overall Weyl sign conjugates displayed phase factors and does not change the obstructions. Set $A_j=M_N^j A_NM_N^{-j}$ and $K_j=e^{isA_j}$, with dates modulo $T$.

## 1. Complete signed linear/antilinear date permutation classification

Suppose W is a unitary or antiunitary, and W K_j W^−1=K_{σ(j)}^δ for every j, with σ one fixed permutation and δ=1 (direct) or δ=−1 (adjoint target). Write ε=1 for linear W and ε=−1 for conjugate-linear W. All eigenvalues of A are real algebraic. Exponentiation x↦e^{isx} is injective on the finite union of the positive and negative spectra of A, since any collision would give s(a−b)=2πk, an algebraic number equal to a nonzero integer multiple of transcendental π. Hence the exact Hermitian logarithm statement on the allowed finite spectrum is
W A_j W^−1=εδ A_{σ(j)}.
No operator-norm smallness or principal-log choice is required, and the factor ε is essential for antiunitaries.

The native orbit key is Q plus the length-five orbit modulo 41. This is necessary because all norms lie between −162 and 1 and N>163, and sufficient for primitive split marks, because both split components are units and the order-T Cartan group contains the full principal unit subgroup. The only nonsingleton native orbit buckets are [(-1,-1),(-1,1)] and [(1,-1),(1,1)]. Exact one-step L sends (-1,1)→(-1,-1) and (1,-1)→(1,1), and all marks have full period T. Therefore tr_N(A_j A_k) for j≠k is zero except k−j=±1, where the value is −56/4000²=−7/2000000. The value also follows from 2 cos(2α)/400² with cos α=−3/5. This real graph is preserved under both signs and both linearity choices. Thus σ must be an automorphism of the T-cycle, hence a rotation or reflection. After a common M-shift assume its shift is zero.

There is an exact short witness
z=tr_N(A_0 A_1 A_2)=−(97/800000)e_N(12),
with both Re and Im nonzero for N≥1681. Integer closure v+Lw+L²u=0 is exact (all total coordinates bounded by 300 <N), and the only surviving bracket is 24, Gaussian numerator −7760000 against denominator 4000³. A reflected list is reversed after common date shift; its trace is conjugate since all A_j Hermitian. The witness rules out unitary direct reflection, either unitary adjoint permutation, either antiunitary direct permutation, and antiunitary adjoint rotation: the required identity is z or conjugate(z) on the left, while the right is (εδ)^3 times z (rotation) or conjugate(z) (reflection).

The remaining antiunitary-adjoint reflection would send A_j(α)→A_−j(α). Let J be ordinary coordinate conjugation, so J M J=M^−1 since M is symmetric unitary, and J A(α) J=A(−α) because transposition changes exactly the p phase orientation in the actual position kernel (all other parameters stay fixed). Thus J W after removal of common shift is a linear unitary intertwining A_j(α) with A_j(−α) for every date. The short quartic difference
tr_N(A_0 A_1² A_3)(α)−tr_N(A_0 A_1² A_3)(−α)=−6·10^−9 e_N(35)
rules this out. The only surviving bracket in its coefficient difference is 70, Gaussian numerator −1536000 against denominator 4000⁴, and total closure coordinates are strictly <1440 even for the L³ operand. These witnesses are exact finite algebra, independently reproducible with the executable checklist below.

Thus the only possible direct or adjoint permutations of the full actual sequence by unitary or antiunitary conjugation are direct unitary rotations, which are attained by M^b. This says nothing about symmetries not permuting the individual kicks. Common time rotation of a closed Weyl word preserves its Weyl area phase; rotations multiply counts rather than cancel. So the classification excludes a hidden linear or antilinear decimation or reversed chronological pairing as a mechanism for signs.

## 2. Full actual phase-unwound rare traces do not lie on any algebraic ray

For integer k≥1 define
z_k(s)=ω^−k tr_N[(e^{isA}M)^{kT}]
      =tr_N[(∏_{0≤j<T} e^{isA_j})^k],
and S_T=Σ_{j<T} A_j. All traces normalized. Its exact cubic coefficient satisfies
Im [s³]z_k(s)=−k³ tr_N(S_T³)/6.
Indeed in the ordered list of kT Hermitian generators each triple of distinct list positions contributes the correct symmetrized REAL part: three cyclic permutations give the same trace, and the reverse three its conjugate. For repeated positions, cyclic trace identifies the terms and the ordinary exponential factorial handles multiplicity. Therefore the real part before multiplication by i³ = −i is exactly tr_N((kS_T)³)/6. No higher-order claim follows.

To prove tr_N(S_T³)≠0, expand three Weyl factors. For a closed triple a+b'+c'=0 from raw mark norms Q_a,Q_b,Q_c, put B=(Q_c−Q_a−Q_b)/2 and w=ω(a,b'). The indefinite Gram determinant yields
8w²=(Q_c−Q_a−Q_b)²−4Q_aQ_b=Δ,
since Q_a Q_b−B²=−2w². Since Q_a unit mod 41, prescribing w=24 uniquely gives
b'=( (k_a B+l_a w)/Q_a, (l_a B+2k_a w)/Q_a )
mod N. The Δ congruence guarantees Q(b')=Q_b and Q(c')=Q_c, and the split components are units. Thus asking b',c' to lie in the two raw mod-41 rails is sufficient for unique lift to their actual full Cartan dates. Fix the anchor a at date zero and multiply by T for rotations; the Weyl phase of closure is e_N(w/2), invariant under common Cartan rotation.

The exact integer Δ census has range −78732…26892. The residues Δ≡4608 mod 41 are only {-16999,−14375,−1911,57,4608}; at precision 1681 only 4608 remains. Thus the anchor coefficient of w=24 requires Δ=4608 for every n≥2, and the mod-41 rail check produces the following six triples, with products shown in Gaussian numerator units 4000³:

    a          b          c         product
    (-6,0)     (1,0)      (1,0)     -3880000+1196000 i
    (-1,0)     (-1,0)     (6,0)     -3880000-1196000 i
    (-1,0)     (6,0)      (-1,0)    -3880000-1196000 i
    (1,0)      (-6,0)     (1,0)     -3880000+1196000 i
    (1,0)      (1,0)      (-6,0)    -3880000+1196000 i
    (6,0)      (-1,0)     (-1,0)    -3880000-1196000 i

The coefficient of e_N(12) in the cyclic polynomial is therefore T·(−23280000)/4000³ and nonzero. All its coefficients are rational, because simultaneous negation of the three labels preserves the Weyl area phase and conjugates their raw amplitudes.

No cancellation by the root of unity is possible. Among exponents in the cyclotomic fiber t≡12 mod N/41, only ≤5 can be supported: they would satisfy w≡24 mod 41 (since n≥2), so Δ belongs to the five cases listed above, each permitting at most one w modulo N by Hensel with derivative 16w a unit. The fiber contains 41 distinct exponents; at least one has coefficient zero and the exponent 12 has nonzero coefficient. Any rational polynomial of degree <N vanishing at a primitive N-th root must be a multiple of Φ_(41^n)(x)=Σ_(b=0)^40 x^(bN/41), and its coefficients in each such fiber would then all agree (quotient degree <N/41). Contradiction. This proves nonzero full cubic in normalized trace, not just a Taylor term from selected paths.

For the final step, spectral decomposition gives algebraic eigenvalues and spectral projectors of A, with repeated eigenvalues grouped into projectors. M and ω are also algebraic. We apply the [Lindemann–Weierstrass linear-independence theorem, Theorem 3.2](https://arxiv.org/pdf/2306.14352v2#page=14). For each fixed N,k, z_k(s), its real and imaginary parts (for real s), and every algebraic linear combination of those parts are finite exponential sums with algebraic frequencies and coefficients. By Lindemann–Weierstrass, a nonzero such exponential polynomial cannot vanish at nonzero algebraic s after grouping equal frequencies. Since Re z_k(0)=1 and the imaginary cubic is nonzero, Re and Im are each nonzero at the literal kick. More generally, if Im z_k(s)=r Re z_k(s) for algebraic real r, this identity would hold identically; s=0 forces r=0, contradicted by the cubic. Therefore Im/Re is transcendental and z_k is not on any line of algebraic slope after bare phase unwinding. Equivalently z_k/conjugate(z_k) is transcendental. The result holds on the native tower n≥2 at every positive integer rare multiple kT. It gives no uniform lower bound on |z_k| or on its imaginary part, and no sign or asymptotic BGS conclusion. It rules out an exact all-date pairing that would make the actual phase-unwound first return real.

## 3. Exact finite verification

Run `python computations/verification/replay_native_full_T_symmetry.py` (or Python `-OO`). The checker uses integer Gaussian arithmetic and raises on any failure. The infinite-tower steps are the orbit lifting, cyclotomic argument, and analytic theorem stated above; they do not follow from the checker.

## 4. Every singular bracket fiber cancels in the full imaginary cubic

The same anchored triangle decomposition gives an exact signed cancellation, even when individual Hensel lift counts become large. Fix an ordered raw triple and Δ with p|Δ. If v_p(Δ)<n is odd there is no solution to 8w²=Δ. If v_p(Δ)=2r<n with r≥1, each supported unit-root branch after division by p^r generates the full p^r lifts w=w_0+p^(n−r)j, j mod p^r. Because n−r≥1, the mod-p rail legality test is constant along that progression; the Weyl phase sums to zero over the complete lifts. If Δ=0 mod N, roots w run over the subgroup of multiples of p^ceil(n/2), constant in residue mod p; the subgroup is nontrivial for n≥2 and the same character vanishes on averaging. Thus every singular (p|Δ) raw marked triple has zero total contribution in the full phase-unwound imaginary cubic. Only unit Δ remain, at most two roots per native ordered triple, so the exact full bound is |tr_N(S_T³)|≤2T(Σ_v |c_v|)³. No control of higher-order or all-order summation follows; this is a fixed derivative, not a perturbative remainder at the fixed pin.

## 5. Independent finite verification and additional consequences

Independent global modular replay at N=1681 computed every orbit (exact period T=205), and exact pair lag support only 0, ±1. Full anchored modular cubic closure gave exponent 12 coefficient −23280000, the unique nonzero entry in its 41-slot fiber at this dimension, and all coefficients real. Linear/antilinear sign matrix and α-reversal intertwining independently checked. Sharper closure coordinate bounds for the cubic and quartic witnesses are (189,253) and (954,1333), both below 1681. In the actual singular discriminant census the nonzero values are all of 41-valuation one, so no lifted roots at n≥2; Δ=0 cancels by the full character.

An independent exact compression produced 52 nonzero real-weighted unit branches, including coefficients −23280000 at both roots 17,24 for Δ=4608. For each n=2,…,13, independently lift roots by x ↦ x+41^j ((Δ−8x²)/41^j)(16x)^−1 mod 41^(j+1) and verify 8x²≡Δ (mod 41^n). After summing c cos(2πr/N), divide by 4000³ to get normalized tr_N(S_T³)/T. Every sign and enclosure below was certified with integer interval arithmetic, not just point approximations: π per Machin 16 arctan(1/5)−4 arctan(1/239), each arctan via alternating 80-term rational intervals at scale 10^45; fold angles to [0,π]; enclose cos by the upper even and lower odd truncations through orders 60 and 62, with directed rounding each step. Table entries [n, sign, lower, upper] use units of 10^−6: [[2,"-","-157946","-157945"],[3,"+","104576","104577"],[4,"+","155300","155301"],[5,"+","176960","176961"],[6,"-","-121696","-121695"],[7,"-","-67293","-67292"],[8,"-","-39574","-39573"],[9,"+","38271","38272"],[10,"+","106623","106624"],[11,"-","-64248","-64247"],[12,"-","-116715","-116714"],[13,"-","-64402","-64401"]]. Thus signs of this Taylor coefficient genuinely vary across the native tower's finite levels. This is not a finite evaluation of the full trace at literal s, much less evidence about its asymptotic sign.

Corollary: V_k=ω^−k U^{kT} has determinant 1 because A is centered and V_k is the exact product of exponential kicks. If its spectrum were preserved by any circle reflection λ↦β conjugate(λ), determinant gives β^N=1 and the nonzero normalized trace gives z_k/conjugate(z_k)=β, contrary to its transcendence. Nontrivial circle rotations are excluded already by z_k≠0. The return spectrum admits no nontrivial circle isometry, even when allowing a priori arbitrary axis. This does not exclude arbitrary antiunitary conjugation V_k→V_k^*, which always exists in its eigenbasis and is a distinct statement from date-permutation rigidity.

Literal physical finite-return signs were also verified on n=2,…,12, not just derivative signs. From Gaussian amplitudes, ||A||≤Σ (|Re c|+|Im c|)=4744/4000 exactly. For real s, differentiating the T ordered unitary factors four times gives sup |z_1^(4)(s)|≤(T·4744/4000)^4 by the multinomial identity and operator norms; no exponential factor is needed. The constant and quadratic terms have real coefficients, the linear trace is zero by centering, and the imaginary cubic is −s³ tr_N(S_T³)/6. At literal s=N·10^−80, compare the remainder |s|^4 (T·4744/4000)^4/24 with the interval-certified lower bound for |s³ tr_N(S_T³)|/6 via integer cross multiplication. Ratio upper bounds are <2.0·10^−5 up through n=12, giving exact literal Im z_1 signs +,−,−,−,+,+,+,−,−,+,+ for n=2…12. At n=13 this crude bound yields ratio ~102 and certifies no literal sign. These extremely weak dimension regimes are finite only and do not bear on fixed-τ asymptotics.

Two further exact consequences. (1) |z_k|² is transcendental at any nonzero algebraic s: it is an algebraic-coefficient exponential polynomial, and at s=0 its quadratic coefficient is −k² tr_N(S_T²)<0, from centering and cyclic quadratic trace; subtracting any algebraic candidate value cannot give an identical zero. Thus 0<|z_k|<1 exactly, with no numerical separation from endpoints. (2) Projective all-date permutations do not add cases. If W K_j W^−1=ζ_j K_{σ(j)}^δ, determinant gives ζ_j^N=1 (both determinants equal 1 even under antiunitary conjugation). Comparing one pair of spectral values expresses ζ_j=exp(is(εa−δb)) with algebraic a,b. Lindemann implies exponent zero and ζ_j=1, reducing to the existing classification. Independent rail audit at N=1681 and 68921 found exactly six anchors and only one nonzero entry in specified fiber, with order lifting λ^5≡1+2·41 mod 1681.
