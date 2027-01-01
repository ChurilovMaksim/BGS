# Actual all-rational-return primitive-matched plateau, and uniform signed canonical compensation over every 41-adic displacement charge

**Literal and representation scope.** Main fa83288b1f7bf56c3998f97c3a9764f74e6e8ffb, original fixed τ=10^-80, sufficiently large odd N. This is a new extension of the *selected finite triangular matched representation* of TRACE1210, to every true physical compatible return (all rational twists, all primary return periods, uniform constants), with the exact positive diagonal pressure zero of TRACE1249. For the actual N=41^n canonical J₂, it yields a signed, *additive representation-dependent* uniform displacement-charge compensation from the self-inversive correction. It is not the evaluation of all original geometric-distinct pairs with selected displacement; the actual unmatched part of each full trace remains. See the exact physical charge dictionary and caution in companion SHA5b5fa314629d770f084bcd82fe731da04846268c280d02fe5414c76c88241f8f. Physical twist θ is not a zero-twist cover translation.

## 1. Exact primitive Fredholm germ of arbitrary physical return

Fix a genuine compatible physical twist θ, with a returned clock d≥1 (not necessarily exact least physical twist period at this stage). Let V_(θ,d) be the actual N-dimensional return unitary from the plane comb model (TRACE1239); choose the global per-step metaplectic phase as for the original odd pin, which does not change any trace square or the paired ratio. In this plane convention the exact all-character comb trace at every multiple dk is

    Tr V_(θ,d)^k = Σ_(x∈G_(dk)) β_(N,dk)(x) χ_(θ,dk)(x). (1)

Here the same one-step plane operator, with the usual global normalization, sends one fiber to the next by the bare dual map. The trace formula is the exact comb Fourier identity, not merely a parameter-dependent phase identification of a scalar intensity. Original sector coefficient β is normalized by the per-step scalar ζ_N in TRACE1208 §1 (all phases there are multiplicative on repeats). Equivalently one can work entirely with the plane normalization of both β and V, which differs from original β by a common unit scalar to power dk. Character χ_(θ,dk) is the winding multiplier e(ω(n_(dk),θ)) (integral coordinate changes/conjugation permitted as in TRACE1972 §1). On a reroot by L^d this character is unchanged since θ is fixed by the dual d-step map and changes of root lifts add (L^(dk)−I)Z², whose character is trivial. On a repeated d-compatible block of length m0, the actual winding of s repeats is (I+L^m0+…+L^((s−1)m0))n_m0, so its physical θ character is exactly the s-th power of the original character. This verifies consistency with all powers of the one return unitary, including exact phases. Global unit phase per return has no effect on the assertions below.

For each original physical primitive geometric orbit γ of least period l, the map L^d partitions it into exactly g=gcd(l,d) cycles γ' of least return period k0=l/g, each consisting of k0 roots. The original physical orbit is traversed d/g times in a full γ' cycle of physical length dk0. To each γ' with root x choose the exact trace-class monodromy

    B_(γ',N,θ,d) = χ_(θ,dk0)(x) T_(γ,N)^(d/g).                 (2)

T_γ is the original cyclic W6 monodromy at root x (TRACE1208 §1). Different cyclic choices have the same Fredholm determinant by the original finite-product cyclic trace/repetition identity; different γ' may carry distinct twist phases. The exact return decomposition at exponent k groups (1) by those γ' with k0|k: each contributes k0 Tr B_γ'^(k/k0). All-root count is correct since G_(dk) is the fixed set of (L^d)^k. The preceding winding calculation proves that every repeated θ phase is exactly incorporated in (2), and TRACE1208 proves the other original action, parity, Gaussian and winding phases multiply. Thus

    det(I−z V_(θ,d))=∏_(γ' primitive for L^d) det(I−z^(k0) B_γ') (3)

as an analytic germ near zero. Absolute local convergence follows from the uniform exponential physical-clock amplitude bounds and root count |G_(dk)|≤C λ^(dk). For fixed d the convergence disk may shrink with d here; no claim of a uniform *unmatched* disk is necessary. Since (1) consists of all powers of one actual unitary, the germ analytically continues to its finite self-inversive determinant exactly. No auxiliary independent physical markers used.

## 2. Uniform exponential return-clock diagonal and uniform light factor

Set H=log λ. Original TRACE1208 GC bounds on T_γ^p (rank-one and transverse splitting, trace norm and operator norm) give, with one constant independent of d,l,k0,N,x,

    ||B_γ'||≤.415^(d k0),  ||B_γ'||_1≤C ρ_(d k0),
    |Tr B_γ'^s|≤C ρ_(d k0)^s,  ρ_t=e^{−(H−κ)t/2}.            (4)

Here choose a fixed κ<H/4 dominating the actual tiny uniform one-step stability/Planck modulus difference for all sufficiently large N. To see the power bound without an accumulating C^s, use the original rank-one ground plus transverse splitting with cross products zero, original ||T^p||_1 and ||T^p|| bounds in TRACE1208 §1, and apply to p=(d/g)s. The ground eigenvalue modulus ≤λ^(−l/2) exp(ε l) for arbitrarily tiny fixed ε by actual graph bound, and the relative transverse operator/trace norms decay geometrically in l. This also proves the same trace norm bound for the power (2), not only the trace. θ multiplies by a unit scalar, so none of these bounds depends on θ.

For every k≥1, the exact leading positive diagonal of (3) is

    Σ_(γ':k0=k) |Tr B_γ'|² = (1/k) Σ_(x∈P^d_k) |β_(N,dk)(x)|², (5)

where P^d_k denotes true least period k under L^d. θ phase cancels exactly, including return orbits that use repeated original physical orbits. Full root square sum TRACE1249 is 1+O(e^-c dk) uniformly all dk≥1 and large odd N. The omitted return-imprimitive roots are in union G_(dj), j|k, j<k, empty if k=1; each j≤k/2, so the positive omitted mass is bounded by C k e^{H d k/2} e^{−(H−κ)d k} ≤C exp(−c' d k), by (4) and root count. Therefore

    Σ_(γ':k0=k) |Tr B_γ'|² = 1/k+O(e^−c d k/k).             (6)

This is uniform all d,θ,N,k, using actual exact quantum pressure zero rather than an accumulated O(dk/N²) modulus bias. No signed repeat estimate is needed for return primitive restriction of this positive quantity. Also by (4) and count of return orbit factors ≤C λ^(dk)/k,

    Σ_(γ':k0=k) ρ_(dk)^4 ≤ C exp(−(H−2κ)dk)/k.              (7)

Use the exact paired determinant ratio of TRACE1208 with formal entire-monodromy markers for every γ' in (3), and select equal multiplicities inside positive and negative factor image. For x=AB, T=C/A, T'=D/B, the leading term for each k factor is x^k(1−T^k)(1−T'^k)|Tr B_γ'|². The same coefficient analytic factorization as TRACE1210 §3 applies with this return primitive library, using (4),(6),(7). For completeness choose a fixed radius R_*>1 sufficiently close to one and fixed small c>0. For a factor with dk large, Cauchy in the marker on |ξ|=c/(ρ_(dk) R_*^k) gives marker coefficients bounded by C(c^-1 ρ_(dk) R_*^k)^s at degree s≥1, because the Fredholm logarithm series are absolutely bounded there by uniform trace norm times |ξ|R_*^k and geometric powers. Therefore paired terms s≥2 and the difference between factor logarithm and leading term cost O(ρ_(dk)^4 R_*^{6k}) per orbit; for sufficiently large dk factor differs from 1 by <1/2 on the tridisk. For remaining dk≤C0 there are finitely many possible d,k, and uniformly finitely many roots, with all trace norms bounded and ||B||≤.415^(dk). The original TRACE1210 fixed small-degree marker contour (radius (.7 R_*)^−k, shrink R_* if needed) gives uniform analyticity of each paired factor. These finitely many small physical-clock cases occur only for bounded d. Summing large factor errors (7) and leading errors (6) on a fixed tridisk gives O(e^−c_1 d), since d≥1 and R_*^{6k} can be absorbed in exp(c d k/2). Subtracting universal log R with coefficient 1/k yields the exact analytic identity

    Z_(θ,d)^(mat)(x,T,T') = R(x,T,T') L_(N,d)(x,T,T'),       (8)
    R=(1−xT)(1−xT')/[(1−x)(1−xTT')],
    L_(N,d)(x,1,T')=L_(N,d)(x,T,1)=1,
    L_(N,d)(0,T,T')=1,
    ||L_(N,d)−1||_(fixed tridisk) ≤ C e^−c_2 d.

For bounded d the last inequality follows by enlarging C to cover the uniformly bounded finite small-clock factors and the uniformly bounded rest; no logarithm across zeros of those small factors is needed. The phase muliplier in (2) cancels from each equal-multiplicity contraction exactly, so the matched germ and L depend on d but not θ as long as physical θ returns at d. Exact support p≥max(r,s) of each monomial x^p T^r T'^s follows from degree bounds of local Fredholm ratios and the log/exp analytic germ operations. Cauchy on a smaller fixed tridisk yields uniform weighted absolute coefficient sum

    Σ_(p,r,s) (1+p²+r+s)|[x^p T^r T'^s](L_(N,d)−1)| ≤ C' e^−c_2 d. (9)

In particular no heavy N^-2 term nor hidden d-dependent cutoff cost in this return-clock matched germ. Equal marker multiplicities here are a legitimate formal selection using actual monodromies, not random phases.

## 3. Exact finite self-inversive seam and uniform return ramp/plateau

Use the same physical triangular reflection of numerator degrees j+k>N in TRACE1210 §1. The overall determinant phase c_N(θ,d) cancels between positive and negative coefficients, so the reflection operation is exactly the same H_N in x,T,T' as for the single pin. It is performed on each physical return's full ratio first and then select equal return-primitive marker multiplicities in the chosen direct/reflected representations. Thus the resulting K_(N,d)^mat(k) is an actual additive selected form factor of V_(θ,d), for any returned θ. TRACE1210 Eq.(D) gives exact response of each monomial times universal R, with p≥max(r,s), D0=N−r−s:

    K_N^(x^p T^r T'^s R)(k)= r s 1_(k=p)+min((k−p)_+,D0) if D0≥1;
                           = r s 1_(k≥p) if D0=0;
                           = 0 if D0<0.

This algebraic identity needs no new dynamics and is valid for original odd N, all k≥1. Subtract the unshifted universal min(k,N) in every nonconstant coefficient row of (8): the sum over r,s at fixed p is zero by zero margins, and the total p=0 coefficient is one. For D0≥1 the term difference in absolute value is ≤p²+p+r+s; for D0≤0 it is ≤p²+r+s since N≤r+s. Applying (9) yields

    |K_(N,d)^mat(k) − min(k,N)| ≤ C e^−c d                    (10)

uniform **all** d, all k≥1, all physical compatible θ at d and large odd N. Truncation to p≤k is justified as in TRACE1210 because reflected clock never decreases p; alternatively infinite coefficientwise series with the weighted summable absolute bound gives the same estimate, subtracting min(k,N) using full row sums. This is not a claim about the full unknown form factor, only its exact same-return-primitive selected finite representation.

## 4. Canonical displacement-charge uniform signed compensation

Return to N=41^n, original m in [5N/4,7N/4], Q_m=G_m/NG_m and H_m=Θ_m[N]. For every θ∈H_m let d(θ) be its exact least physical twist period. At θ=0, d=1. At order 41^c nonzero θ, d=5·41^(c−1)≥5 divides m (proof in companion SHA5b5fa314). Thus m/d<N for θ≠0, while m>N for θ=0. The actual primitive geometric diagonal Fourier \hat D_m(θ)=m/d+O_D(N^-D) uniformly (companion (5)), θ=0 exact mZ_m with exponentially small normalization error. For the actual full primitive-distinct R_m, its Fourier equals full physical intensity minus \hat D_m plus uniform exponential repeat error (W17). Split the full physical intensity using (10)'s exact selected triangular representation, separately at each θ's own true return. Define the signed selected plateau compensation on each exact displacement charge q by

    F_m(q)= |H_m|^-1 Σ_(θ∈H_m) overline(χθ(q)) [K_(N,d(θ))^mat(m/d(θ))−\hat D_m(θ)]. (11)

Then (π_m)_*R_m=F_m+U_m+E_m, where U_m is the inverse Fourier of the actual unmatched physical triangle intensity (the difference between the true full physical intensity and selected K^mat), and ||E_m||_1 exponentially small by W17 and |H_m|≤N². This is an exact additive split including every original sign, but F_m need not be the sum of an intrinsic geometric-distinct subset in the direct pair representation, since the finite triangle representation was a change of signed coefficient expansion before matching. It is an actual signed selected representation-dependent subtotal in precisely the established TRACE1210 sense. No absolute cancellation of U_m is asserted.

At θ=0 the bracket in (11) equals N−m+O(1). For θ≠0 it has modulus ≤C e^−c d(θ)+O_D(N^-D) by (10) and the true torsion positive diagonal theorem. The sum of these absolute errors over all θ∈H_m is bounded uniformly, because there are at most 41^(2c) characters of exact order 41^c and their periods are 5·41^(c−1); hence Σ_c 41^(2c) exp(−c_* 5·41^(c−1))<∞. The arbitrary superpoly error absorbs |H_m|≤N². Inverse Fourier and triangle inequality in counting ℓ¹ gives

    ||F_m − (N−m) Unif(Q_m)||_1 ≤C.                          (12)

This error is in total variation of the signed charge subtotal uniformly all m, including the growing full quotient—not merely a per-charge O(1) bound to be multiplied by |Q_m|. Hence any bounded deterministic or adaptive charge selection J can be tested with only O(||J||∞) raw error and O(N^-1) canonical summed error.

Taking J=1 recovers the original selected −4/3 triangular plateau compensation in the canonical normalization. New explicit split: the average of |Q_m|^-1 over proportional clocks with bounded continuous test is

    c_* = 4/5 + Σ_(a≥1) [40/(5·41^a)] 41^(−2a)
        = 4/5 + 40/[5(41³−1)] = 6893/8615  (verify rational below).

The clipped top valuation a=n contributes O(41^-A+1/N) after discarding tail a>A; same Riemann sum argument as SHA5b5fa314 §3. Since ∫_0∞w(u)(1−u)du=−4/3, the charge-zero and charge-nonzero selected signed canonical compensation limits are respectively −(4/3)c_* and −(4/3)(1−c_*), with total −4/3. These differ from the positive direct geometric diagonal fractions 36146/43075 and its complement: the self-inversive compensation is uniformly allocated over charges, whereas the direct same-geometric diagonal has an arithmetic cyclic echo. This distinction between uniform selected compensating plateau and nonuniform physical primitive diagonal is unconditional. The actual unmatched inverse-Fourier contribution U_m may still be order one canonically and has not been evaluated. In particular (12) is not an all-charge signed BGS proof.

## 5. Stronger exact direct-return boundary below half degree

If k<N/2, in the triangular coefficient map of TRACE1210 each monomial x^p T^r T'^s contributing to clock k has p≤k and r,s≤p. Directly r+s≤2k<N, so no direct terms truncate, while reflected output p+N−r−s≥N−p>k. Therefore no reflected terms enter: the complete selected form factor is literally mixed derivative of the unprojected matched Fredholm product at T=T'=1. Each local factor is exactly 1 when either respective source variable equals 1, so only one gamma factor survives both derivatives. Differentiating the local positive determinant ratio at T=1 gives the exact log-derivative series Σ_(s≥1) k0 x_+^(s k0) ξ^s Tr B_γ'^s with a common minus sign (the two sides multiply positively). Equal marker degree identifies the same s on both sides; no other local degrees contribute at T=1. Hence

    K_(N,d)^mat(k)=Σ_(γ':k0|k) k0² |Tr B_γ'^(k/k0)|²
      =Σ_(x∈G_m) per_(L^d)(x)|β_(N,m)(x)|², m=dk.            (13)

The second equality counts exactly k0 distinct rooted points per true return primitive γ', and one factor k0 remains. For every original primitive x∈P_m, d|m implies per_(L^d)(x)=m/d=k. The other roots have total positive square mass O(e^-cm), so uniformly all d|m with k<N/2,

    K_(N,d)^mat(m/d)= (m/d) Z_m + O(m e^-cm).                (14)

In the canonical H_m all nonzero θ have d≥5, hence k<N/2. Their bracket in (11) is therefore O_D(N^-D) uniformly by the exact arithmetic positive diagonal. Replacing the leading coefficient in (12) by the actual unmarked selected correction gives the much stronger exact-pinned form

    ||F_m − [K_(N,1)^mat(m)−mZ_m] Unif(Q_m)||_1 = O_D(N^-D). (15)

Choose the arbitrary inverse power in the companion diagonal compression to absorb |H_m|≤N². Thus the entirety of the selected plateau compensation on each exact polynomial torsion charge is uniformly allocated to superpolynomial precision after retaining its true original scalar, and *all nonuniform charge corrections* of the actual signed residual at this precision lie in the true unmatched part. The weaker (12) is retained for comparison and all claimed constants follow by (10).

## 6. Full exponential displacement group: actual signed redistribution and uniform plateau on fixed-twist annihilator

Now apply triangular matching to **every** physical compatible θ∈Θ_m, not just H_m. Let d(θ) be the least positive period under the bare dual map R, d|m. Pairing is exact via TRACE1972. Under the uniform ROOT law on G_m, define the unnormalized positive geometric cyclic diagonal

    D_m^0(v)=Σ_(j=0)^(m−1) Unif[(L^j−I)G_m](v).                 (16)

Here image subgroup uniform law counts the exact kernel fibers, so its Fourier at θ is 1 iff χθ annihilates (L^j−I)G_m. The induced dual clock under the symplectic winding pairing is R or inverse, i.e. conjugate to the standard dual L^T action; indeed n_m(L^j x)=L^j n_m(x) for compatible winding classes. Thus this condition is precisely d(θ)|j, giving the exact Fourier of D_m^0 as m/d(θ). This time no claim that the actual D_m equals Z_m D_m^0 is made at every individual general high-order character.

For arbitrary d|m put e_(N,m,d)=K_(N,d)^mat(m/d)−(m/d)Z_m. Exact matched phases cancel, so this depends only on d, not θ. By (14) e_(N,m,d)=O(m e^-cm) for every d≥4 on the canonical physical band. For d=2,3 (when dividing m), min(m/d,N)=m/d and (10) plus Z_m−1 exponentially small gives e_(N,m,d)=O(1). For d=1 retain exact e_(N,m,1)=K_(N,1)^mat(m)−mZ_m=N−m+O(1). This includes all four physical fixed twists, whether or not N-torsion (2-torsion here is outside H_m on the odd tower). Let A_e⊂G_m be the annihilator of Θ_e⊂Θ_m for e|m. For an exact-period-d character indicator I_d, integer divisor Möbius inversion gives

    I_d(θ)=Σ_(e|d) μ_Mob(d/e) 1_(θ∈Θ_e),
    F^{-1}(I_d)(v)=Σ_(e|d) μ_Mob(d/e) Unif(A_e)(v).          (17)

The second equation holds with normalized inverse finite Fourier: average over subgroup Θ_e vanishes unless v∈A_e, and |Θ_e|/|Θ_m|=1/|A_e| by perfect character pairing, so each inverse subgroup indicator is precisely a probability measure. Consequently its counting ℓ¹ norm is one, and that of inverse I_d is at most τ(d). No assumption on geometric intersection sizes, group order, or absolute trace summation is needed.

Define the actual selected full displacement compensation F_m^full(v) by inverse Fourier transform on Θ_m of K_(N,d(θ))^mat(m/d(θ))−\hat D_m(θ). This is a true additive signed representation-specific selection of the full rooted ordered-history residual C_m^full(v)−D_m(v), where C_m^full uses all roots β (not just primitive). Indeed \hat C_m^full(θ) is exactly the physical |Tr V_(θ,m)|². Then the literal identity is

    F_m^full = Z_m D_m^0−D_m + Σ_(d|m) e_(N,m,d) Σ_(e|d) μ_Mob(d/e) Unif(A_e). (18)

By (17) and the exponentially small raw error for d≥4, the sum of those d≥4 terms has ℓ¹≤C m²·m e^-cm=O(e^-c' m). The d=2,3 terms have bounded ℓ¹ independently m. Thus

    F_m^full= Z_m D_m^0−D_m + [K_(N,1)^mat(m)−m Z_m] Unif(A_1) + O_(ℓ¹)(1), (19)

or one may keep the finitely many d=2,3 correction terms from (18) for exponential ℓ¹ error. This gives a fully specified actual signed selected subtotal over the *entire exponentially large displacement group*, valid under arbitrary bounded (even adaptive) displacement masks at O(1) total finite error per clock. Its zero-mass geometric redistribution part Z_m D_m^0−D_m retains the true nonuniform physical positive diagonal; its uniform plateau part lives on the exact annihilator of the four physical fixed twists. No pointwise inverse bound with an exponentially many-character triangle was used.

**Actual remaining signed object**: define U_m^full as inverse Fourier of true unmatched triangular physical trace squares at each θ's own least return; then C_m^full−D_m=F_m^full+U_m^full exactly. At θ=0 the full-root sum differs from the true distinct primitive J₂ by O(N e^-cm) per clock by W17, so the complete UNMARKED J₂ still has exact aggregate selected-plus-unmatched decomposition using (18). On arbitrary displacement masks it is important to retain C_m^full, because pointwise all-character exponential repeat error does not by itself imply an exponentially small ℓ¹ of its inverse over Θ_m; no such inference is made here. On the polynomial quotient Q_m, (1)–(2) of companion SHA5b5fa314 control the primitive restriction and the full F_m^full pushforward agrees exactly with (11) by group Fourier restriction (all four fixed twists outside H_m except zero). Formula (19) is not itself a bound on U_m^full and does not claim intrinsic geometric signs of individual pairs.

## 7. Explicit nontrivial weak signed spatial compensation law

For each fixed ordinary integer n≠0, χ_n(x)=e(n·x) on G_m is nontrivial for large m and has exact dual clock period m. Indeed if (A^j−I)n=0 mod (A^m−I)Z², A=L^T, for 0<j<m, write the difference as two integer marks at dates 0,j. Rotate the cut into their largest empty gap (≥m/2) exactly as dd325c9f §1; both dates have margin ≥m/6 for large m, and the rotated integer representative equals (A^m−I)v with v integer. The two-projection inverse estimate yields |v|≤C |n| λ^−m/6<1 (uniform even for polynomial |n|), hence v=0. The rotated difference then implies A^j n=n since the two rotated dates differ by j or j−m and A is invertible over integers, impossible for nonzero n and nonzero date difference by real hyperbolicity. The same proof with one mark gives nontriviality. Therefore (16) gives Fourier of D_m^0/m at every fixed n≠0 exactly 1/m for all large m. It follows D_m^0/m⇒Haar on the bare torus, uniformly on the proportional clock band. The uniform probability on A_1 also converges weakly to Haar: its Fourier at fixed nonzero n is 1 only if χ_n lies in the fixed dual group Θ_1, contrary to its exact full period m. The maintained actual geometric diagonal theorem `native_primitive_diagonal_displacement_fourier_profile.md` gives D_m/(m Z_m)⇒μ*check μ, with μ the actual structural area equilibrium, uniformly on the proportional clock band; its fixed-mode error O(1+log(2+|n|)) before dividing by m is uniform in m,N and hence justifies this use.

Combine (19), Z_m→1 exponentially, K_(N,1)^mat(m)=N+O(1) and the two canonical scalar Riemann integrals. The finite signed measures N^-2 Σ_m w(m/N) F_m^full on the ordinary structural displacement torus converge weakly to the explicit SIGNED probability-weighted measure

             (8/3) Haar − 4 (μ*check μ).                     (20)

Indeed the first two terms of (19) have limiting measure 4(Haar−μ*check μ), and the uniform plateau term has limiting measure −4/3 Haar. Uniform bounded total variation needed for the passage follows immediately from (19): positive diagonal measures have mass mZ_m, plateau mass O(N), and error O(1), so weighted canonical total TV is O(1). Fixed-mode convergence or trigonometric-polynomial approximation thus gives all continuous test functions. At every fixed nonzero spatial frequency n, its exact limiting signed coefficient is −4|μ̂(n)|²; the actual structural nonzero Fourier anchors of TRACE1426/1950 companion give genuinely nonzero negative harmonics. In particular (20) is in general NOT merely the uniform signed mass −4/3. It distinguishes the geometric redistribution from the universal plateau and gives an explicit actual selected spatial signed compensation law. It is not the full actual ordered-pair signed measure, whose true unmatched U_m^full may still contribute macroscopic mass (and arbitrarily larger total variation). No claim that the original physical unmatched part has the limit (20) or that BGS is established.
