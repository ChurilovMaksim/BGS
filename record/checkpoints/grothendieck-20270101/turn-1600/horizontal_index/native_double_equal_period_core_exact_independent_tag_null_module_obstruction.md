# Exact independent-tag null module for a genuine nonzero double equal-period primitive-pair core

**Actual obstruction, not disproof of BGS.** The new independent-tag cancellations for *single* complete long equal-period primitive-pair cores (c96dd35f, 20fa799b) cannot be generalized to all complete macroscopic primitive-excess cores merely by allowing arbitrary independent appended balanced primitive-name tag profiles. Here is a literal double-pair core, with all complete signed pair averages and all matched spectators retained, whose original canonical subtotal is **nonzero at every large tower dimension**, but every admissible nonempty independent balanced tag append contributes **exact zero**, term by term after its own complete matched multiplicities. This is a geometric-degree/algebraic obstruction to the independent append mechanism, not a magnitude lower bound on the residual. It requires a new linked transformation or other genuinely global cancellation for such cores.

## 1. Complete double-pair core and exact degree support

Use actual N=41^n, original τ=10^-80, true primitive period names and literal trace coefficients as TRACE1208, TRACE1958 and c96dd35f. Choose integers h,s with

    h=1.48N+O(1), s=.20N+O(1), p=h+s=1.68N+O(1),
    5∤h, 5∤s.

The O(1) integer adjustments to avoid multiples of 5 are possible at every N. Thus h>N, p strictly inside high canonical band [5N/4,7N/4], g=7N/4−p=.07N+O(1)>0, s>g. On each shore choose one h-period primitive and one s-period primitive, and require the h pair upper/lower distinct and the s pair upper/lower distinct. Complete sums over ALL such ordered pairs at each of these two periods. Primitive names across h and s are automatically disjoint. Define the actual exact complete signed pair coefficients

    c_d=|Σ_(γ:d) β_γ|²−Σ_(γ:d)|β_γ|²,
    β_γ=Tr T_{γ,N}.

Through every contributing input degree ≤7N/4 the actual full matched double-pair core is exactly represented by

    X=x^p c_h c_s (1−T^h)(1−T'^h)(1−T^s)(1−T'^s) Zmatch,

where Zmatch=Π_γ Gγ is the full actual common-matched germ, including all primitive names. Indeed an extra own-name common multiplicity on any of the four core names costs at least s>g, impossible at input≤p+g. The own H factors therefore reduce EXACTLY to their first markers, and all four missing G factors can be restored freely modulo contributing degree. This is the same exact degree reasoning as c96dd35f, not an absolute approximation over an enormous core-pair set. Summing the two independent complete period groups factors into the two actual signed coefficients c_h and c_s.

## 2. Arbitrary independent nonempty tags vanish exactly

Consider ANY additional balanced nonempty excess profile on primitive names independent of/disjoint from the core names, retaining all common matched primitive multiplicities, including its own names. Its excess clock is at most g for contributing coefficients, hence every nonzero tag excess name has period≤g<s: primitive-name disjointness is automatic in the contributing range. This includes arbitrary repeated/short/noncommon-flight tag profiles; no class/gamma/analytic-norm assumption.

For a fixed balanced nonempty tag excess e, let A_e be the exact full primitive excess profile germ with its own H_{γ,eγ} and all remaining G factors, as f874b9a7 Eq.(1). At T=1, on each primitive name with e>0 every term of H has positive-shore coefficient P_{j+e}(1)=0 since the exact numerator and denominator primitive ratios coincide at marker1. Thus A_e(x,1,T')=0 identically. Similarly A_e(x,T,1)=0 because e has a negative-support name. In particular A_e and BOTH first separate derivatives vanish at T=T'=1. For the empty tag A_0=Zmatch, and Zmatch(x,1,1)=1 exactly. Statements here are exact formal power-series identities; there is no need to divide by a primitive G or bound a signed combined tag envelope.

The joint actual core+tag germ through contributing degree is simply the above four core markers times x^p times A_e times c_h c_s, by the core own-degree argument. For every admitted original direct or reflected monomial, no high marker T^h or T'^h may occur, because h>N and degrees are nonnegative; all such monomials have total numerator degree>N and are inadmitted. Remove these high marker terms exactly; only their zero-mask choice survives. Then the reduced germ under consideration is

    x^p c_h c_s (1−T^s)(1−T'^s) A_e.                     (1)

Let k be its remaining input clock (including tag and matched spectator clocks). Reflection never decreases input, so k≤g. Every remaining marker degree on a single shore is at most s+k by the primitive support semigroup. Hence total degree ≤2s+2g<N, so ALL direct corners of (1) are admitted, with no parity/equality/cutoff exception. The reflected output obeys

    m=p+k+N−(a+b) ≥ p+N−2s−k ≥ p+N−2s−g >7N/4,

because p≈1.68N,s≈.20N,g≈.07N. Thus no reflected contribution at all. The original finite triangular mixed coefficient functional here is exactly the ordinary unprojected mixed derivative at T=T'=1 followed by x-clock extraction. This applies to every actual admissible term no matter what its tag geometry.

But (1−T^s)(1−T'^s) has value and first derivatives zero, mixed derivative s² at 1. Therefore

    ∂_T∂_T'[(1−T^s)(1−T'^s) A_e]|_(1,1)
               = s² A_e(x,1,1)
               = 0            if e nonempty,
               = s²           if e empty.              (2)

The identity is exact before summing/tag weighting and includes all own-name repeats and all common matched spectators. Every genuine nonempty independent attach class is in the null module of this projected response; no count-dependent, negative pressure, one-cycle or moment-tuned independent tag can change it. With zero tag the only contribution is at m=p, equal to

    W_double core= N^−2 w(p/N) s² c_h c_s.              (3)

The actual weight w(p/N)>0. By (2) no independent append, even a sum of arbitrary tag classes as above, can supply its negative. This is unlike the single long-pair core where high marker inadmission leaves the core zero mask with no smaller marker pair and hence the spectator derivative itself remains.

## 3. Actual finite nonzero, including literal phase feedback

We must not assume c_h c_s is nonzero simply because there are many roots. TRACE1958 gives the exact all-character physical coefficient b_{N,d}(x;t), a finite exponential polynomial in real coupling t with algebraic frequencies and coefficients. Fixed geometry root labels are those of G_d=ker(L^d−I), and at t=0 and t=τ the same L-period primitive orbits label the bare and true physical primitive root amplitudes, up to a common unit scalar that cancels in c_d. For a primitive name γ choose one fixed representative x_γ in its geometric L orbit, and extend its coefficient by b_{N,d}(x_γ;t). Both real-line conjugates and products remain finite algebraic-coefficient exponential polynomials (possibly different frequencies), as TRACE1958 §1. Thus c_d(t)=Σ_(γ≠δ) b(x_γ;t) conjugate b(x_δ;t) is of exactly that class. This does not claim analytic continuation of nonlinear physical roots for all real t; the finite all-character extension is enough.

At t=0, for any d with 5∤d on the 41^n tower, the actual bare adjoint arithmetic count TRACE1958 §3 gives |Tr U_N(0)^d|²=|K_N|=1. The exact primitive trace identity and uniform absolute proper-repeat estimate TRACE1208 (explicit no-C^k-loss power estimate in native_exact_w6_primitive_matched_determinant_ratio.md §1, and geometric divisor sum in literal-primitive-log-and-clark-transfer.md) give |Σ_(γ:d) β_γ(0)|≤C/d. For a completely explicit independent bare bound, the exact full-period root Gaussian modulus M_d^-1/2 times the number of imprimitive roots is O(1): at most one divisor d/2 and all others ≤d/3, so Σ_{a|d,a<d} M_a ≤ C(λ^{d/2}+d λ^{d/3})≤C λ^{d/2}. Thus the signed primitive trace numerator remains O(1) without relying on a τ-only power estimate at t=0. The exact bare root modulus in TRACE1958 equation (2) is M_d^-1/2, M_d=|G_d|=λ^d+λ^-d−2. Primitive orbits count (M_d−O(d λ^(d/2)))/d. Hence

    Σ_(γ:d) |β_γ(0)|²=1/d+O(λ^(-d/2)),
    c_d(0)=−1/d+O(d^-2+λ^(-d/2)) ≠0                   (4)

for all large d=h,s. TRACE1958's qualitative Lindemann–Weierstrass evaluation lemma now proves c_d(τ)≠0: evaluation zero at the fixed nonzero algebraic τ would force that collected finite exponential polynomial identically zero, contradicting (4). The algebraic frequency framework and exact common normalization are inherited as in TRACE1958. No effective lower bound nor actual phase sign follows. Equation (3) is nonetheless literally nonzero for every sufficiently large tower N and these chosen h,s. The obstruction (2) is thus not vacuous on an actually present core, rather than a synthetic polynomial example.

## 4. General structural interpretation and limits

The same exact argument applies whenever high core marker inadmission leaves a nonempty surviving balanced small marker factor on each shore, and the remaining input range is entirely fully admitted direct with no reflected output. Any independent nonempty balanced tag vanishes on each marker axis, so its product is second-order on BOTH axes and killed by the original mixed derivative. The empty matched factor value is1, leaving the nonzero core derivative itself. This is an exact null module of the independent append operation in the literal finite triangular response, not a generic assertion about all linked physical profile rearrangements. A tag that **links** the old core long primitive names by changing their trajectories/periods is not an independent append and is not excluded by (2). Also the same signed double-pair core can be compensated by other unrelated profile classes in the unrestricted sum. No inequality on total W6, quantitative lower bound from transcendence, or BGS obstruction is inferred. The theorem specifically marks where the proved independent-tag compensation strategy must be enlarged, after its genuine success for complete single-pair cores.

## 5. Bounded exact controls

`verify_double_core_independent_tag_null.py` SHA
`baf95a4e598db746e779847d4f5ddd079129f9961683b765602cb6e2ced27fc2`;
normal/optimized replay byte-identical result SHA
`f58ea45bb9158f642ba50cf17d9173853a121d3660cb6e4aa909d5bec99749c2`:
PASS. Exact Fraction canonical weight and exact integer finite triangle
on 100 odd dimensions 101,…,299, two thousand arbitrary additional
nonempty marker-axis-vanishing tag germs with extra semigroup-supported
spectator monomials, all zero; zero-tag gives the positive synthetic
coefficient s²w(p/N) exactly, with no reflected positive-weight branch.
The simulated marker coefficients are not the actual primitive phases;
actual nonzero c_h c_s follows separately by the exact arithmetic and
Lindemann–Weierstrass argument above. No uniform nonzero magnitude claim.
