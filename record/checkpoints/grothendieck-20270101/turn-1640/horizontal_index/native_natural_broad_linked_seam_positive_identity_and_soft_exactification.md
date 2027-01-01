# Actual natural common-loop seam identity: broad +1, proper two-axis mismatch −1

**Candidate scoped local theorem (including natural negative mismatch in §4).** For the common-loop splice of `native_linked_common_loop_weighted_compensation_for_double_pair_null_module.md` (6dcdb98b), the naturally broad full local aperture, without selecting a negative phase cone, has normalized complex seam integral tending to **+1**, uniformly in the old cut. The reason is exact area-gauge cancellation followed by the elementary two-variable Fourier identity. Moreover a uniformly vanishing local amplitude change makes this positive identity exact, with the same weighted Wiener control as the linked proof. Thus the negative two-cone library in 6dcdb98b is a genuine selected subresolution; one cannot identify it with the natural complete local splice. This is not a full profile enumeration nor a BGS proof.

## 1. Exact local connector relative to an arbitrary old closed cut

Use actual potential f_h=-φ+Δp, θ_h, q_c(u,s), area primitive Q_c, reference-axis endpoint measures A_c(u,0)r^u_h(u)du and B_c(0,s)r^s_h(s)ds of primary exact `native_open_flight_cross_chart_global_fermionic_profile_completion.md` (1403c484), §4–5. On arbitrary product-chart cover use the Markov-fragment extension of 6dcdb98b §3. Choose J=N^.6, so r^u,r^s=1+O(J/N²) in a common normalization on finite atoms. q is the actual physical product-coordinate area density, positive, uniformly Hölder, with bounded reciprocal. The actual tangent-gauge identity is

    exp[-T_φ(u,s)] = q_c(u,s)/[A_c(u,0)B_c(0,s)].

Here T denotes isolated scalar seam. Let x=(u_0,s_0) be a cut of the OLD closed cycle, and (u,s) the two fresh endpoint labels at this chart. In the linked common-loop splice, one shore has two seams (u_0,s),(u,s_0), the opposite shore has one seam (u,s), and compare the old cycle to its exact old amplitude, so divide by its former seam (u_0,s_0). The subtraction of the old seam follows by telescoping the axis reanchoring stable/unstable differences, as in TRACE1486, not by inserting an infinite old periodic weight. On modulus the lower shore also has positive amplitude; on phase it is conjugate. Consequently the modulus relative to the old scalar includes

    exp{-[T_φ(u_0,s)+T_φ(u,s_0)+T_φ(u,s)-T_φ(u_0,s_0)]/2}.

Multiplying the two fresh endpoint factors A_c(u,0) B_c(0,s) cancels all A,B factors EXACTLY (the old labels cancel in the ratio). Thus the local kernel, with positive physical du ds measure, is

    K_{N,x}(u,s) = sqrt[q(u_0,s)q(u,s_0)q(u,s)/q(u_0,s_0)] r^u_h(u)r^s_h(s)
                × exp{ [T_Δp(u_0,s)+T_Δp(u,s_0)+T_Δp(u,s)-T_Δp(u_0,s_0)]/2 }
                × exp{i[T_θ(u_0,s)+T_θ(u,s_0)-T_θ(u,s)-T_θ(u_0,s_0)]}
                × exp{±2π i N [Q(u_0,s)+Q(u,s_0)-Q(u,s)-Q(u_0,s_0)]}.       (1)

The orientation of the last sign depends on which shore carries the old cut, and the same conjugation applies to the θ term if shore reversed. This exact isolated formula retains finite-atom h factors; absolute time-dependent errors are not dropped in signed aggregate. All charts use local physical leaf coordinates with tangent normalization at chart center. From the actual local product Hölder charts, uniform scalar Hölder ball, actual small Δp and θ, and contracted seam sums, there are constants C,α>0 so, on charts of diameter O(Δ),

    sqrt[...] = q(x)+O(Δ^α),
    exp{scalar terms in (1)}=1+O(Δ^α),
    |r^u_hr^s_h-1|=O(J/N²).

For the scalar claim apply the contraction estimate separately on each past/future half seam: every term is bounded by the fixed Hölder norm times CΔ^α λ_−^{−α|j|}, whose sum is O(Δ^α). No derivative of the finite-atom density is used. And by the exact area identity for the rectangle,

    Q(u_0,s)+Q(u,s_0)-Q(u,s)-Q(u_0,s_0)
        = -q(x)(u-u_0)(s-s_0)+O(Δ^{2+α})                 (2)

uniformly for |u-u_0|,|s-s_0|≤Δ. This is integration of q over the signed rectangle; no C² assumption on Q.

This also clarifies normalization: the amplitude at coalescing endpoints is q(x), not √q nor q². One old seam is divided out; both fresh endpoint factors cancel precisely one corresponding product A B. The two charts of a loop give separately (1), with opposite phase orientations but the same real leading coefficient.

## 2. Uniform broad signed oscillatory integral

Set r=N^−1/2, R=loglog N, Δ_0=cRr sufficiently small compared with the support margin of each chart in 6dcdb98b. Choose fixed even real ψ∈C_c^∞(−1,1), 0≤ψ≤1, equal 1 near 0. For every old cut x in its chart support, let

    Ψ_x(u,s)=ψ((u-u_0)/Δ_0)ψ((s-s_0)/Δ_0).

Define I_N(x)=N ∫ K_{N,x}(u,s) Ψ_x(u,s) du ds. The difference to the constant-quadratic model is bounded uniformly in x by

    C R² [Δ_0^α +J/N² + N Δ_0^{2+α}]
       ≤ C [R⁴ Δ_0^α + R² J/N²] = o(1).                   (3)

Indeed absolute area is O(Δ_0²), the modulus and scalar correction errors in §1 are O(Δ_0^α+J/N²), and the oscillatory error is bounded by 2πN times the area remainder (2). All scales here are genuinely subpower R, not a growing power of N.

For the constant model take the Fourier convention ψhat(ξ)=∫ ψ(v)e^{−2πiξv}dv. By rescaling and integrating first in v, with t=NΔ_0² q(x),

    N q(x) ∫ Ψ_x e^{±2π i N q(x)(u-u_0)(s-s_0)}du ds
       = t ∫ ψ(U) ψhat(tU)dU
       = ∫ ψ(z/t) ψhat(z)dz → ψ(0)²=1.                  (4)

Evenness gives either sign; more generally Fourier inversion at 0 suffices. The convergence uniform because q(x)≥q_*>0, t≍R²→∞, and ψhat is integrable. In fact because ψ is constant near 0, the error is O_M(t^−M) for every fixed M by Schwartz tails. Thus

    sup_x |I_N(x)-1| = o(1).                              (5)

This is a pointwise uniform local fact, not an asserted small Wiener norm of I_N−1. One may also delete smooth central strips |u−u_0|≤2r R^−3 or |s−s_0|≤2r R^−3, by multiplying each aperture coordinate by a fixed smooth cutoff zero on |·|≤rR^−3 and one on |·|≥2rR^−3. The normalized absolute missing area is O(N Δ_0 r R^−3)=O(R^−2), hence (5) remains. Any such strip deletion is a genuine retained geometric aperture, not a manipulation of phase. It gives offset magnitudes between rR^−3 and C Rr, useful for approximate cut recovery; unlike the comparable shifts of the negative cone proof it does NOT alone ensure exact cut recovery with a fixed common threshold.

## 3. Exact positive local scalar by arbitrarily small smooth aperture corrections

The uniform pointwise convergence (5) is not sufficient to substitute it directly in an exponentially large old unrelated signed root sum. Here is a way to exactify the local scalar without a small-norm claim. The normalized broad I_N has polynomial weighted A_σ' norm in the old bare root labels: use the separated one-dimensional leaf-coordinate bump construction and weighted isolated seam estimates in 6dcdb98b §4, with scale inverse r^−1 R³ at worst. For the q and Δp factors one may use the equivalent actual exponential seam-gauge expression prior to algebraic simplification (1), so no arbitrary full two-dimensional Hölder pullback of q is needed. The endpoint densities are fixed positive finite-atom measures, not functions evaluated in old x, and integrating preserves the uniform A bound. Hölder parameter bounds in fresh endpoint labels are as in 6dcdb98b §4 and d2bd32f9 §6.

Choose two small disjoint **positive** cone bumps ψ_+,ψ_- supported strictly inside the region Ψ_x=1, with offsets of size r, area phase near +2π±η, as in 6dcdb98b §4; strip deletion above leaves this region. Their normalized local integrals B_+=a+ib,B_-=c-id have a,b,c,d all between fixed positive bounds. The real 2×2 system with these columns is invertible uniformly, determinant −ad−bc. Let ε_N→0 be a deterministic bound dominating sup_x|I_N−1|, with ε_N≫that error (e.g. ε_N=max(R^−1/2,√upperbound(3–5))). Start broad mask (1−ε_N)Ψ_x and desired exact scalar (1−ε_N). Solve for REAL signed coefficients η_+(x),η_-(x) with

    η_+ B_+ + η_- B_- = (1−ε_N)(1−I_N).

Explicit real Cramer ratios have denominator ad+bc uniformly positive, and |η_±|≤C sup|I_N−1|=o(ε_N). Multiply the inverse as in 6dcdb98b weighted Wiener lemma, obtaining exp(polylog N) norm, no nonsmooth max in root parameters. The exact combined aperture

    Ψ^*_x=(1−ε_N) Ψ_x + η_+ψ_+ + η_-ψ_-

lies in [0,1] pointwise for all large N: on both correction supports Ψ_x=1, so there is ε_N margin from 1 and fixed margin from 0; elsewhere it is the original scaled aperture. It is uniformly within o(1) of Ψ_x and has exact normalized local integral

    N ∫ K_{N,x} Ψ^*_x du ds = 1−ε_N,                     (6)

independent of old root and chart, both orientations. Hence the signed endpoint/finite-shadow/guard argument of 6dcdb98b applies to this exactly positive local multiplier on any prescribed cut presentation: after integrating the fresh common-loop references the multiplier is +(1−ε_N)²/N², not a negative coefficient. Crucially this uses exact normalization (6), not replacing a pointwise small error in the original old phase sum.

**Scope.** The broad aperture is substantially larger than the fixed two-cone boxes. It includes a range of offsets, so exact literal inverse cut recovery requires an additional argument (bounded/controlled soft presentation normalization). Equation (6) is rigorous at the prescribed signed presentation level under the same signed transfer as 6dcdb98b; this note does not assert an unweighted once-counted equality of actual complete literal profiles. In particular broad guards and cut counting must not be silently borrowed from the strict comparable-offset geometry. At the local level the actual natural area integration is positive identity. The engineered negative subresolution of 6dcdb98b, with disjoint positive local weights ≤1 in smaller apertures, is therefore not the complete unmasked local integral. Any approach to true full W6 must control the complementary broader geometry or use a different exact combinatorial mechanism.

## 4. Natural proper two-axis mismatch reverses the sign (no phase-cone selection of the leading term)

There is a decisive difference between the broad unrestricted aperture and a geometric **proper mismatch on both leaf labels**. Let ℓ=c' r R^-1/2, so 1/(NΔ_0)≪ℓ≪r≪Δ_0; c'>0 fixed. Write b(v)=ψ(v/Δ_0), t(v)=ψ(v/ℓ). For large N the support of t is wholly inside the region b=1, whence 0≤b−t≤1 (smooth, zero near the old coordinate, full broad outside the thin strip). The natural proper aperture is

    Ψ^-_x(u,s) = [b(u-u_0)−t(u-u_0)] [b(s-s_0)−t(s-s_0)].   (7)

It excludes simultaneous equality of either old/fresh coordinate, without considering any phase quadrant or individual trajectory action. Its normalized local integral is the four-term inclusion-exclusion

    N ∫ K Ψ^- = I_bb−I_tb−I_bt+I_tt.                     (8)

The actual nonlinear, scalar and finite-atom errors for each of the four terms are bounded by the SAME o(1) in (3), since every term is supported in the broad box and ≤1. For the constant quadratic comparison at any two separable widths D_u,D_s, the exact Fourier identity (4) holds with t=N q(x) D_u D_s; no equality of widths required. For b,b this t≍R²; for t,b and b,t it is ≍R^{1/2}→∞. All three normalized integrals tend uniformly to +1. For t,t, t≍R^-1 and absolute normalized area≤C R^-1, tending0. Therefore

    sup_x |N ∫ K_{N,x} Ψ^-_x du ds +1| → 0.             (9)

This negative sign is entirely the natural proper-cell/leaf-strip inclusion-exclusion: broad stationary phase gives +1 for each singly forbidden matching direction but their intersection has Planck-scaled area o(1). In contrast deleting the much thinner strips rR^-3 of §2 does not change +1. The intermediate window 1/(NΔ_0)≪ℓ≪r is precisely the reason for reversal. More generally the same proof works whenever NΔ_u ℓ_s→∞, Nℓ_u Δ_s→∞, Nℓ_uℓ_s→0 and the broad error vanishes. No phase-cone weight produces the LEADING negative term.

Use the exactification of §3 with target −(1−ε_N), now choosing two fixed negative cone boxes supported where (7)=1 (offsets ≍r≫ℓ, far inside broad box). Their real columns are −A+iB,−C−iE with positive amplitudes bounded away from zero. The same real Cramer system, determinant AE+BC, solves for signed corrections O(sup|I^-+1|)=o(ε_N) to the scaled proper aperture. The corrected aperture remains in [0,1] and uniformly differs by o(1) from (7). It is exactly zero in each central excluded leaf strip (correction boxes disjoint from strips), and has exact normalized integral −(1−ε_N), with exp(polylog N) weighted Wiener norm. Unlike earlier negative box construction, the correction is a vanishing perturbation of a predetermined natural broad proper-mismatch aperture, used only to avoid summing pointwise errors against old unrelated phases. At the opposite chart use the exactified broad + aperture of §3, optionally with its much narrower central-strip deletion. The local product is thus −(1−ε_N)²/N² (choose common ε_N dominating both errors), a natural signed linked presentation mechanism.

Both aperture types still have non-comparable admissible offset sizes. A rigorous transfer from these signed prescribed presentations to literal actual profile weight requires a separate controlled multiplicity/recovery statement, not provided by the local sign calculation itself.

## Bounded finite structural replay

`verify_natural_broad_linked_seam_finite.py` (SHA `966e45b0da8c2154643b5934b823b0fd0159aecceb8acda4e57299e66978c37a`) ordinary and `-O` identical output SHA `7ce02b139512915bae67cfc176f5087b6d3ce6761e122906eb400accf46ee31c`: 600 exact rational gauge cancellations, 9 direct compact smooth-cutoff two-dimensional quadratures (large t max error 4.98e−9), 30 exact Gaussian model checks including adverse wrong √q normalization, 1200 exact rational cone corrections, 3 compact proper-strip quadratures (last −0.78027), 6 exact Gaussian proper-strip models (last −0.999512), adverse overly thin (+0.99999988) and overly wide (−0.00012205) strips PASS. These bounded controls test algebra/Fourier, not actual nonlinear dynamics.
