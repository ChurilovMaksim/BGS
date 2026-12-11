# A twist character costs polynomial frequency after a two-sided transfer sandwich

**BGS-TRACE-566 (scoped).**

Let L be the genuine equivariant analytic torus transfer on the N-cover (native, or the [explicit modular Weyl construction](hyperbolic_modular_weyl_compatible_fourth_mixing.md)). In tensor order s≥1 let H_ell be multiplication by e(N ell·x), ell∈Z², and allow a constant unit-norm tensor permutation P implementing any balanced mixed trace of degree s. The naive multiplier norm can grow as exp(C N|ell|). The **exact sandwich** with q steps on each side instead satisfies, with constants fixed by T,score and its weight, independent of ell,N,q,s,

    || L^q H_ell L^q ||_w ≤ exp(C s|β| q + C λ⁻q N||ell||₁).                          (1)

Here λ⁻q means λ raised to −q; β multiplies the one-body kick (β=Nt for the actual native model). Consequently q=ceil(log_λ(2+N||ell||₁)) requires only a polynomial (2+N||ell||₁)^(C s|β|) bound. Real β is understood for identifying the actual return; analytic multiplier estimates use |β|. The estimate does not require the noncommuting base insertion to preserve the complementary subspace.

For the true native fourth moment with 0<|β|≤10⁻³² and the [proven polylogarithmic uncertainty rate](hyperbolic_weyl_wrapped_strip_polylog_escape.md), there are C,c,D>0 such that, for η=cβ²/log¹²(2N), m≥2q+1,

    | |Θ_m|⁻¹ Σ_(θ∈Θ_m) e(ell·θ)|Tr V_(θ,m)|⁴ −2·1_(ell=0) |
          ≤ C η⁻¹ N² (2+N||ell||₁)^D exp(−ηm).                                      (2)

The same holds for any other balanced degree-two trace product, with its exact Haar expectation in place of 2; constants are uniform over those permutations. The modular analytic orbit-sum family has the same result for a sufficiently small fixed score-dependent β-window. For a sequence with fixed β≠0 in the indicated window and ηm/log(2N)→∞, there exists a fixed b>0 such that, uniformly in all axis-parallel rectangles I⊂T² with both sides ≥exp(−b ηm),

    E_(uniform θ∈Θ_m∩I) |Tr V_(θ,m)|⁴ → 2.                                           (3)

This includes Heisenberg m∼uN for any u>0 and rectangles centered at the distinguished pin. It does NOT include a single twist. The relative count of twists in every such I is (1+o(1))|I| uniformly, and |Θ_m| grows as λ^m. The actual scalar first-energy average in the same rectangles tends to 1, so the conditional variance of |Tr V|² tends to 1. This is not a microscopic Haar/sine law; a separate [higher-degree corollary](physical_native_conditional_microscopy_exponential_twists.md) states the much later clocks required for that.

## Push the middle Fourier shift toward both weighted endpoints

Use the frequency weight w(v)=exp(α(|s₀(v)|−|u(v)|)), with u,s₀ unstable and stable linear eigencoordinates. A one-step bare multiplier maps v to Tv unitarily on internal fibers. Each Fourier step n of the actual post-transport exponential multiplier e^(iβK) has coefficient operator B_n. The operator-valued weighted Wiener algebra inequality gives

    Σ_n ||B_n|| exp(αC_T||n||₁) ≤ exp(C_g s|β|).

Indeed the Weyl Lie multiplier has coefficient norm ≤2s|c_n| at n and the indicated exponential weight is submultiplicative; expand the entire exponential. Choose α small enough for an analytic score; the actual native trigonometric score requires no extra condition on its fixed α. No bound on a numerical Ruelle eigenbasis is used.

For each fixed sequence n₁,…,n_(2q), in order of application to an input frequency v, the output frequency is

    v'=T^(2q)v+T^q N ell+Σ_(j=1)^(2q) T^(2q−j)n_j.

Writing absolute eigencoordinates permits negative hyperbolic eigenvalues. In bounding log w(v')−log w(v), the stable part is controlled by transporting forward, and the unstable part by solving this same equation **backwards**:

    |s₀(v')|−|s₀(v)| ≤ λ^(−q)N|s₀(ell)| + Σ λ^(j−2q)|s₀(n_j)|,
    |u(v)|−|u(v')| ≤ λ^(−q)N|u(ell)| + Σ λ^(−j)|u(n_j)|.

Thus a given word, being one injective Fourier shift composed with internal contractions up to the coefficient norms, has weighted operator norm bounded by the exponential of the sum of these right sides times α and the product of ||B_(n_j)||. Summing absolutely proves (1). In particular no v-dependent unbounded multiplier is commuted across L, and one crucially does not pay λ^q for the unstable part of the central shift.

## A forced, not merely spectral, complementary power bound

Let Π be the rank-two constant invariant projector for s=2 and A'=L|_(I−Π). With the above η (decrease c if necessary), the [unweighted-power theorem](hyperbolic_weyl_wrapped_strip_polylog_escape.md) excludes spectrum outside 1−2η. In fact

    sup_(|z|=1−η)||(z−A')⁻¹|| ≤ C/η,          ||(A')^r|| ≤ (C/η)(1−η)^r.               (4)

Here is a forced Schur proof; a spectral radius alone would not justify (4). Decompose into base constants P and nonzero frequencies Q, both within the nonpermanent space. Their actual Q-resolvent R_β is uniformly bounded in this annulus. For a right-hand side e+h the Q-equation gives f_Q=R_β(h+Q L f); on constants the equation is zf=g+Δ₀(g)+d, g=Df, d=e+P L Q R_β h, with ||d||≤C||(e,h)||. Δ₀(g) is the same explicit unforced Schur operator applied to any g: ||Δ₀(g)||≤C β²√I, |〈g,Δ₀(g)−β²S(z)g〉|≤C|β|³ I, where the genuine native comparison uses b_g²≤C I and A(g)≤C I. Its actual singleton coercivity is −Re〈g,S(ζ)g〉≥I/2 at all ζ and its given constants absorb the relative errors on the stated β-window. Normalize ||f||=1 and suppose ||d||≤η. Squaring the forced equation adds at most Cη to the native unforced square bound (||g+Δ₀||≤C). Therefore I≤Cη/β², and ||Dg−(z/|z|)g||≤Cβ²√I+Cη. The finite wrapped-strip alternative (1) of the parent is violated, for c small, just as on an eigenmode. Hence the smallest singular value of the constant Schur matrix is ≥η. Homogeneity, the finite square inverse, and the bounded Q resolvent give (4) by the Cauchy power formula.

For the modular orbit-sum class use A instead of I in its relative norm and remainder estimates. Without any sign, the forced equation gives 1−|z|≤Cβ²A+Cη and δ:=||Dg−(z/|z|)g||≤Cβ²√A+Cη. In the orbit collapse the eight aligned vectors have direct-sum norm ≥(b_*−Cβ²)√A−Cη. The square of its positive part is ≥c'A−C'η², by (x−y)_+²≥x²/2−y². Absorbing the same relative remainders gives 1−|z|²≥dβ²A−Cη and hence A≤Cη/β², which contradicts the same finite uncertainty bound. This establishes (4) for that family without assuming coercivity at arbitrary unconstrained phases.

## Apply (1) only after cyclically redistributing the clock

The weighted fixed-point trace of P H_ell L^m is exactly the base-character-weighted mixed trace on the true compatible grid. Since H_ell is bounded at each fixed ell,N, ordinary trace-class cyclicity gives the exact same trace with P L^q H_ell L^q followed by L^(m−2q); P commutes with the transfer. Although H_ell need not preserve Π, its invariant diagonal trace is exactly 1_(ell=0) times the Haar product, since L^q Π=Π L^q=Π and the invariant functions are constant. On the other diagonal block use (1), (4) and ||A'||₁≤CN² on one factor. This gives (2) after absorbing the factor exp(η(2q+1)) into the polynomial. No assertion about a nonnormal complementary operator power has been deduced solely from eigenvalues. In degree one the only base-constant equivariant vector is identity; on Q, ||L₀||≤q₀<1 and ||(L−L₀)|_Q||≤C|β|. Since identity reduces, the same polynomial insertion has a gap bounded away from zero (in the actual native tiny window), yielding the first-moment assertion as well. If needed, shrink the general analytic-score β_* for this degree-one statement.

For counting, each nonzero character ell of norm ≤B has exact zero grid average as long as C B<λ^(m/2). Indeed aliases are ell=(T^m−I)n, and q_T((T^m−I)n)=det(T^m−I)q_T(n) for the nonzero-integer invariant q_T(n)=det(n,Tn). Thus every nonzero alias has norm ≥c_T |det(T^m−I)|^(1/2)≥c'_T λ^(m/2).

Finally choose a sufficiently small fixed a>0, B=floor(exp(aηm)), b<a/2. For large N all frequencies ||ell||∞≤B in the comparison satisfy m≥2q+1, counting is exact, and summing (2) over O(B²) modes gives o(1) even after multiplying by exp(2bηm); choose a,b in terms of the uniform polynomial degree and shrink c if needed. The factors η⁻¹ N²(2+N)^D are negligible by the hypothesis for fixed β. Smooth expanded/trimmed rectangles using a nonnegative powered Fejér kernel of power S=ceil(Cηm) and bandwidth B, with one-dimensional trimming radius Δ=O(S/B) and two-dimensional outside-square mass O(exp(−4S)), as in the actual [positive twist-box argument](physical_native_bloch_near_grid_energy.md). Then Δ=o(exp(−bηm)), and the tail is o(exp(−2bηm)). For positive fourth/second energy the total unconditional mass is bounded, so the smoothing sandwich, and the identical counting sandwich, prove (3) and its stated normalization. For other, potentially signed mixed products the polynomial-frequency estimate (2) is immediate; a box statement follows by polarization or a positive fourth-degree envelope whose conditional control is established separately. No delicate signed passage is needed for the real nonnegative observables in (3).
