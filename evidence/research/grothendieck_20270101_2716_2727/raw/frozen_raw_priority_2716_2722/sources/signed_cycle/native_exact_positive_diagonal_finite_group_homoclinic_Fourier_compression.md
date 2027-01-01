# Exact finite-root homoclinic Fourier compression of the physical positive diagonal W6 law

**Actual theorem (new candidate).** On the literal fixed native map τ=10^-80, all sufficiently large odd N, every proportional clock aN≤m≤bN, let G_m=Fix(L^m) be the bare label group and

    μ_(N,m)(x)=|β_(N,m)(x)|² / Σ_(G_m)|β_(N,m)|²,

or the corresponding normalized measure on its true primitive roots, extended by zero to G_m. These are exact physical W6 diagonal weights, not a surrogate classical Gibbs pressure or scrambled phases. Write A=L^T, dual group G_m^≅Z²/(A^m−I)Z², and e(t)=exp(2πit). For any K≥1, integer r≥0 define the arithmetic orbit-sum library

    S_(m,r,K)={ Σ_(j=1)^r A^(t_j) n_j mod (A^m−I)Z² : 0≤t_j<m, n_j∈Z², |n_j|∞≤K }.

Zero labels are permitted, so S_0={0} and the library is nested. There exist fixed c_0,C>0, 0<q<1 and σ>0, independent of N,m,r,K, such that

    sup_(χ∉S_(m,r,K)) |hat μ_(N,m)(χ)| ≤ q^r + C K^(−σ)+ C exp(−c_0m).   (1)

In particular for each D>0 one can choose r~C_D log N, K=N^C_D, with |S|≤exp(C_D(log N)^2), and uniform outside bound O_D(N^-D). More strongly for every fixed 0<ξ<1/2 choose r~N^ξ and K=exp(C N^ξ), giving an outside bound O(exp(−c N^ξ)) with |S|≤exp(O(N^(2ξ)))=exp(o(N)). These are amplitude bounds on EVERY finite group character outside the explicit sparse library; no restriction on the height of an integer representative is used. It is not a bound on the SUM of exponentially many coefficients, and not a spectral law of actual U_N. The primitive diagonal is nonuniform, and additive orbit-sum classes (not just individual low-frequency orbits) are genuinely necessary. The result can feed the positive diagonal factors in the marked Wick reduction, not evaluate unmatched signed interference.

## Primary inputs and scope of weighted-Wiener strengthening

Use main `fa83288b1f7bf56c3998f97c3a9764f74e6e8ffb`:
* TRACE625 `physical_native_exact_wiener_sector_harmonics.md` SHA 3f4db4cf19de5fc71ff00a200c10d21d38e432540e50ddf5df50afb1441ec34f: real-h exact kernels (W3), pulled-back periodic Gaussian graph (W4),(W5), exact full W6 sector (W6), transverse trace ratio .22^m, not approximate phase. We verify its modest weighted Wiener extension below rather than assume it.
* `physical_primitive_diagonal_phase_modulus_joint_20261208.md` SHA 7310988e622304dd985a4b3a34e87a22a69143586b23a72f7424ba53b84c23c8. Its §2 gives actual small conjugacy in ordinary Wiener algebra, analytic physical strips ρ=10^-4, forward residual ≤10^4 τ, inverse derivative perturbation ≤10^8 τ, Gaussian analytic Taylor map, and exact orientation. These estimates are made below in weighted Wiener norm with explicit margins.
* `physical_native_all_frequency_uniform_first_response_and_peak_orbit_20261208.md` SHA 8573de8a9b43f5c7bdb9cc192fd5b3720b1befc77a7666b6ff209aeb524838a0: continuous Gibbs homoclinic translation RN law and continuous all-frequency first response. The finite-group statement (1) is stronger in a different direction, at the exact N-dependent quantum modulus and with arbitrary total integer frequencies; the continuous source does NOT imply (1) by weak convergence.
* GC `gaussian_cocycle_and_modulus.md` §§5.1–5.11 (as cited in TRACE625), exact normalized right and left sections and graph trace. Positive diagonal and true primitive relative masses are maintained TRACE1249, TRACE1879 and `native_primitive_diagonal_displacement_fourier_profile.md`: Σ|β|²=1+O(e^-cm), primitive removed |β|² mass exp-small uniformly on proportional clocks by actual one-root exponential cap and O(1) total absolute repeat mass, not a signed estimate.

## 1. Small positive-exponent Wiener regularity of the actual zero-ground graph

For a fixed small s=1/10 define Banach-valued weighted Wiener norm

    ||f||_A_s = Σ_(n∈Z²) (1+|n|∞)^s ||hat f(n)||.

It is an algebra norm for scalar/operator products (and compatible vector-valued maps) since the weight is submultiplicative. Pullback by L or S=L^-1 increases this norm by at most 7^s<1.22 (their maximum column/row sums are ≤7); by their t-th powers, at most C_s λ^(s|t|), since the real eigenspaces are fixed and separated. The exact ordinary Wiener norm A_0 is unchanged under pullback. These elementary bounds are the only new norm prices in the graph recurrence.

First extend the SMALL conjugacy proof in the cited diagonal source §2. The exact forward equation u∘S−S u=R_τ∘(id+u) is solved on the fixed-bare torus by its stable past and unstable future geometric sum. Its weighted inverse operator is bounded by an absolute constant <100: each term costs ≤C_s λ^(−(1−s)|t|) after fixed eigenprojection constants (λ=3+2√2). For analytic R on the fixed physical strip ρ=10^-4, substitution in A_s of x+u costs for each mode n at most (1+|n|∞)^s exp(2π|n|_1||u||_A_s). The derivative with respect to u has additional 2π|n|_1 factor from the exponential series, just as ordinary Wiener. On ball ||u||_A_s≤ρ/4 the Cauchy Fourier sums with these fixed powers are bounded by 10^15 and 10^20, respectively: majorize s by 1, use product geometric moment sums at half strip, and the original sup bound on R. These conservative bounds are larger than the unweighted ones but tiny relative to τ. The original R_τ sup≤10^4τ, so affine inverse contraction Lipschitz bound ≤100·10^20·10^4 τ≪1 and the fixed point has ||u||_A_s≤10^22 τ. Continuous uniqueness identifies it with the original physical structural conjugacy (with inverse orientation as in the main proof). No analytic differentiability of the conjugacy in physical base is asserted.

The same substitution applied to the analytic inverse derivative with bound 10^8τ gives pulled-back derivative error ≤10^23τ in A_s. The elementary generating Hessian entries a/b_0,d/b_0,−1/b_0 and leading amplitude square root are then within 10^28τ in this norm by the same Neumann/binomial expansions about the fixed bare constants (b_0 close to −4). The fixed Gaussian trace-class analytic map on its .01 polydisk used in the original diagonal proof has coefficient bound 10^12·100^|j|. Substituting these weighted-A perturbations, using the submultiplicative norm and their smallness, bounds the zero-Planck kernel's deviation from the fixed Gaussian K_G in A_s(S_1) by 10^50τ≪10^-20. The inflated constants are deliberately very generous; all strip/matrix constants are the same fixed primary ones. No growing derivative order or Planck dependence is required.

For real h=(2πN)^−1, TRACE625 (W3) gives its actual K_h→K_0 uniformly on the fixed complex PHYSICAL strip. Pullback by the actual u just constructed transfers this convergence to A_s(S_1): a bounded holomorphic physical function on that strip has exp-decaying Fourier coefficients; the weighted polynomial factor and the substitution cost are summable because ||u||_A_s is much smaller than the strip width. Apply this to the difference K_h−K_0. Thus for all sufficiently large N one may use

    ||K_h−K_G||_A_s(S_1) <10^-10.                                 (2)

No numerical onset is claimed at literal τ. This is the exact real-h contour kernel, not the h=0 surrogate.

For completeness the weighted scalar/dual graph contraction still uses GC (5.1)–(5.6) literally over the same base. In the fixed right graph ball ||w||_A_s≤r_g=2.5·10^-4 orthogonal to e0, the numerator ≤ρ_0 r_g+ε(1+r_g) and denominator inverse ≤(1−ε(1+r_g))^-1 with ρ_0≤λ^-1 and ε=10^-10 by (2). The map G includes one pullback costing ≤1.22, so its image is strictly inside the same ball, and its difference quotient is at most 1.22 times the primary .172 bound, <.21. For the left graph the same single pullback on its functional argument gives the identical contraction bound; all products and inverses obey the stated weighted algebra inequalities. Continuous uniqueness identifies both sections with the actual graph, as before. In fact their norms of deviation from the bare sections are O(ε) by the contraction residual at the zero section. The scalar γ_h=e0* K_h(e0+w_h) therefore has ||γ_h−1||_A_s≤ε(1+r_g), since e0* K_G w_h=0. Its exact logarithm a_h obeys

    ||a_h||_A_s≤3·10^-10.                                         (3)

For B_h=K_h−γ_h v_h∘L ℓ_h, all normalized graph coefficients including ℓ_h and v_h differ in A_s by O(ε) from the constant reference (ℓ normalized by the exact denominator u_h v_h near1). Hence B_h/γ_h differs in A_s(S_1) by O(ε) from the reference complement K_G−P. Its bare trace norm is (√2−1)/2<.208; the same very loose ceiling .22 used in TRACE625 (W4) remains valid in the weighted algebra. This verifies all weighted graph constants used below. No h-derivatives of the true graph are needed.

## 2. Weighted exact transverse remainder and positive diagonal Gibbs representation

For 0<s≤1 the same Fourier weight satisfies the additive inequality

    (1+|n_1+…+n_m|∞)^s ≤ Σ_(i=1)^m (1+|n_i|∞)^s.

Consequently a weighted norm of a product of m functions is bounded by the sum of terms charging that weight to ONE factor, with ordinary Wiener norms of all others. This uses actual operator norm multiplication (or the trace-class ideal), not a weighted factor cost multiplied at all dates.

Let T_h=B_h/γ_h, so ||T_h||_A_s(S_1),||T_h||_A(S_1)<.22. The exact R_(N,m)=Tr∏_(t=m−1 down to 0) T_h(L^t x) of TRACE625 thus satisfies

    ||R_(N,m)||_A_s ≤ C_s Σ_(t<m) λ^(s t) (.22)^m
                   ≤ C_s m (.22 λ^s)^m ≤ C exp(−c m).             (4)

Indeed charge weighted norm to that factor using the additive inequality, pullback costs C_s λ^(st), and ordinary norms of every other factor stay ≤.22. Taking the trace does not increase trace norm. Since .22λ^.1<1, (4) is exponential. The exact logarithm series in weighted algebra gives ||log(1+R_m)||_A_s≤2||R_m||_A_s for sufficiently large m.

On the finite root group only, use TRACE625 (W6). Taking the modulus squared eliminates the exact unit phases; hence the actual normalized full diagonal probability has density proportional to

    exp[S_m V_N(x)+E_(N,m)(x)],
    V_N=2 Re a_h, E_(N,m)=2 Re log(1+R_(N,m)),
    ||V_N||_A_s≤6·10^-10, ||E_(N,m)||_A_s≤C e^-cm.                (5)

The factor λ^-m is constant and cancels in normalization. This is an exact true N-dependent Gibbs-weight identity on roots. We never replace it by the classical pressure potential at O(1/N) cost, which would be too large for arbitrary power saving. The measure is L-invariant because exact rooted β is cyclic; also the defining scalar Birkhoff terms and actual cyclic trace are invariant on G_m. The primitive restriction will be handled at the end by its exponentially small positive mass error.

## 3. Exact anti-concentrated local homoclinic translations on the full finite root group

For each coordinate unit vector e_i, i=1,2, set v_(i,m)=(L^m−I)^−1 e_i mod Z². These two elements generate G_m because any root lift x satisfies (L^m−I)x∈Z². On centered times |t|≤m/2, L^t v admits a real lift of norm at most C_v λ^(−|t|), with C_v≤10. To see it, split the lift v into fixed stable/unstable projections:

    P_s v=−(1−λ^−m)^−1 P_s e_i,
    P_u v=λ^−m(1−λ^−m)^−1 P_u e_i.

For t≥0 use L^t v; for t<0 use L^t(v+e_i)=L^(m+t)v (same torus point), since L^t preserves integer lattice, including negative t. Both directions have the asserted contracting size, using fixed projection norms≤2, and λ^{−m+|t|}≤λ^{−|t|}. Both are precisely periodic homoclinic shifts, not arbitrary independently chosen leaf directions.

Take σ=s/3=1/30. For any f in A_s, the difference between its cyclic sum shifted by v and the original sum, initially on the finite root group, has an explicit full bare-torus extension using the centered interval of m times:

    G_v(x)= Σ_(t centered) [f(L^t(x−v))−f(L^t x)].

Its weighted norm admits the uniform estimate

    ||G_v||_A_σ ≤ C_σ ||f||_A_s,                                (6)

independent of m. Indeed a mode n of f contributes at frequency A^t n multiplied by e(−n·L^t v)−1, whose modulus is ≤C min(1,(1+|n|∞)λ^−|t|). The A_σ frequency weight is ≤C (1+|n|∞)^σ λ^(σ |t|). Split the two geometric sums over |t| at log_λ(C(1+|n|∞)); the sum of λ^(σ|t|)min(1,C(1+|n|∞)λ^−|t|) is ≤C_σ (1+|n|∞)^σ. Multiplying the remaining weight gives exponent 2σ≤s. Sum absolute coefficients, not individual shifted phases. With C_v≤10 and σ=1/30, C_σ<10^4 by these explicit geometric sums (denominators 1−λ^−σ and 1−λ^(−(1−σ)), both fixed; the former exceeds .05). This includes both centered signs and both mark generators.

Translate the probability (5) by v. Its exact Radon–Nikodym multiplier on finite roots is exp(log weight(x−v)−log weight(x)). A full-torus Wiener extension is obtained from the centered sum G_v with f=V_N plus E_(N,m)(x−v)−E_(N,m)(x). The periodic indexing equality is ONLY used on G_m, as required. Write this multiplier R_(i,N,m), with the corresponding exact density identity on G_m. By (5),(6), translation isometry and the weighted algebra exponential bound,

    ||R_(i,N,m)−1||_A_σ ≤ e^(C_σ 6·10^-10 + 2C e^-cm)−1 <1/100  (7)

for sufficiently large N in the proportional corridor, uniformly i=1,2. In particular its unweighted Wiener coefficient sum is <1/100, and its Fourier tail beyond |n|∞≤K is ≤(1/100)(1+K)^−σ. This is a true physical diagonal RN multiplier, not an independent Gibbs resampling or claimed invariance under the localization shifts. Signs of the chosen lifts only affect integer representatives, not the characters or (7).

For every nontrivial character χ of G_m at least one pair (i,t) with i∈{1,2}, 0≤t<m satisfies

    |χ(L^t v_(i,m))−1| ≥ 2 sin(π/8)=c_sep>0.                    (8)

Because v_1,v_2 generate the group, there is some i with χ(v_i)≠1. Let a_t∈[−1/2,1/2) be the centered argument in turns of χ(L^t v_i). The cat satisfies L²−6L+I=0 as an integer matrix, so a_(t+1)−6a_t+a_(t−1) is an integer at every t. If every |a_t|<1/8 then its absolute value is <1 and it vanishes. The resulting bounded two-sided linear recurrence with distinct roots λ,λ^-1 has only the zero solution (or use m-periodicity). This contradicts χ(v_i)≠1. Thus (8) holds. This is exact finite-group separation, even for characters with exponentially large integer representatives or very high additive order. It parallels the continuous homoclinic peak-frequency argument but is here used on the complete native finite root group with two generators.

## 4. Sparse arithmetic orbit-sum recursion, with no sum over root entropy

Use the unnormalized Fourier value of the probability μ (so |hat μ(k)|≤1 and hat μ(0)=1). By the exact RN identity of §3 at v_i, with convention hat μ(k)=Σ μ(x)e(−k·x),

    (e(−k·v_i)−1) hat μ(k)
        = Σ_(n∈Z²) r_(i,N,m)(n) hat μ(k−n),                    (9)

where r_(i,N,m) are the ordinary Fourier coefficients of the full-torus extension R_i−1. This is absolute convergence from (7). The transform arguments on the right are reduced in the finite dual group; integer aliases cause no issue because (9) is a direct identity on actual roots, not an inequality with summed frequency aliases. All modulations from L^t act by A^t on the finite dual group and A^m=I there.

For any given nonzero finite character choose i,t from (8) and replace k by A^t k. The measure μ is exactly L-invariant, so hat μ(A^t k)=hat μ(k). Divide (9) for this boosted character by its denominator ≥c_sep. Truncating its right side at |n|∞≤K and using (7), we obtain

    |hat μ(k)| ≤ q max_(|n|∞≤K) |hat μ(A^t k−n)| + C K^(−σ),     (10)

where q=(1/100)/c_sep<1/4; one may use q=1/4 uniformly. No assertion of all Fourier coefficients decaying along a single dynamic orbit is made. For example frequencies n+A^t n can have nonzero limiting coefficients approximately z(n)^2 by mixing. Equation (10) instead expresses them via a finite orbit-sum grammar.

If k∉S_(m,r,K) for r≥1, then for every t and |n|∞≤K, A^t k−n∉S_(m,r−1,K). Otherwise k=A^−t[(sum of ≤r−1 boosted bounded marks)+n] belongs to S_r, after reducing boost exponents modulo m. Also k is nonzero since 0∈S_r. Put M_r=sup_(k∉S_r)|hat μ(k)|, with empty supremum zero. Induction from M_0≤1 and (10) gives

    M_r≤q M_(r−1)+C K^(−σ)≤q^r+C' K^(−σ).                     (11)

There is NO multiplication by the number of characters, roots, or branches: the max recursion and the strict Wiener norm bound are the mechanism. Thus even if the finite dual group has exponential cardinality, all its coefficients outside the library are uniformly controlled.

The actual primitive restriction of μ changes it in total variation by O(e^-cm), using positive removed |β|² mass and full diagonal mass bounded below (TRACE1249 and TRACE1879). Consequently the primitive transform differs uniformly on EVERY character by this exp-small quantity, not merely low-height ones. This proves (1). The cardinality bound |S_r|≤[(2⌊K⌋+1)^2 m]^r follows by counting formal words (actual collisions can only lower it). For K=N^((D+1)/σ), r=ceil((D+1)log N/log(1/q)), (11) gives the polynomial claim and log|S_r|=O_D(log²N). For K=exp(N^ξ/σ), r=ceil(N^ξ/log(1/q)), with 0<ξ<1/2, it gives stretched exponential sup and log|S_r|=O(N^(2ξ))=o(N). A stronger uniform all-lag orbit-square Fourier profile could use the sparse library, but no sum of those exponentially many small coefficients is inferred here.

## 5. Natural use in actual affine/collision networks and limits

In the true marked raw Wick contraction SHA1d7a02a34cf865c7ce4d41f7dcfe1412f3cc7326a2006737b769eea1dcf831fb, the remaining opposite-sign pair's exact diagonal factor at external character χ is Z_m^pr hat μ_pr(±χ), with Z_m^pr≈1. Thus if its character lies outside S_(m,r,K), it is uniformly small even when all other root characters are enormous. Arbitrary fixed-order clock sums and polynomial singleton prefactors can be absorbed by any chosen power D or by exp(−cN^ξ). For a more general affine fused opposite-sign pair with linear map F_B from the root group into a charge group, uniform dual-character averaging samples its image I=im F_B^* uniformly, or a translate when an extra fixed mark is present. Hence its probability-mean absolute factor is at most

    C |(I+χ_0)∩S_(m,r,K)|/|I| + C(q^r+K^−σ+e^-cm).

This simple new bound on a high-dimensional arithmetic selection does not use a determinant bound on ker F_B and may help cases in which that determinant bound is weak but its image has large enough entropy. If I lies in the sparse library it gives no improvement; exact diagonal zero-charge support remains possible. All statements concern the positive diagonal weights; they do not prove cancellation in the actual full complex primitive interference or at the unmarked pin. The theorem supplies a strong finite-group Fourier compression without phase-independent randomization, not a local eigenvalue law.
