# Exact slow-only coherent conditional projection of dual scalar bands onto one fast variable

**Scope.** This is an exact ordinary semiclassical L² bridge for the actual local position/Fourier scalar-band model of `native-breakthrough-31/native_coarse_ims_to_actual_local_scalar_fourier_bands.md` (including arbitrary entangled model vectors). It answers its §4 second-stage measurement disturbance question. No new classical fastest-gap, pair exclusion, or full microscopic trace estimate is asserted. The localizer on slow variables is exact and rank one; the fast variable is never measured. The original model boxes and wrong-pair events may be accounted for as additional probability errors below.

## 1. Conditional vector and exact one-coordinate identities

Let h>0, f∈L²(R^{1+d}), d=3 in the actual four-endpoint model. Write (u,x) for one fast and d slow coordinates. Use the unitary semiclassical Fourier convention F_h with kernel (2πh)^(-d/2)e^{-i x·p/h}. For positive slow widths r_j, let s_j=h/r_j and use the normalized product Gaussian coherent states

 ψ_{q,p}(x)=φ_r(x-q)e^{i p·(x-q/2)/h},  φ_r(x)=∏_j (π r_j²)^(-1/4) exp(-x_j²/(2r_j²)).

Widths may depend arbitrarily on the parent coarse outcome chart, but are fixed **before** its second-stage (q,p) is selected. Define the unnormalized scalar fast vector g_{q,p}(u)=∫overline(ψ_{q,p}(x)) f(u,x) dx, in the standard weak/Bochner sense. With the measure dν=dq dp/(2πh)^d, exact Plancherel in slow p gives

 ∫ ||g_{q,p}||² dν=||f||².                                                (1)

For any jointly measurable fast position mask I_q independent of p (no regularity required), the same Plancherel identity at fixed u,q, followed by Tonelli, gives exactly

 ∫ ||1_{I_q^c}g_{q,p}||² dν
   = ∫du dx |f(u,x)|² ∫dq |φ_r(x-q)|² 1_{I_q^c}(u).                    (2)

The Fourier transform F_h in fast u commutes with the bounded slow analysis. In the slow Fourier representation the coherent state is, up to a unit scalar, φ_s(y-p)e^{-iq·(y-p/2)/h}. Integrating q now gives for any fast momentum mask J_p independent of q,

 ∫ ||1_{J_p^c} F_h g_{q,p}||² dν
   = ∫dv dy |F_h^{1+d}f(v,y)|² ∫dp |φ_s(y-p)|² 1_{J_p^c}(v).          (3)

Both equations concern the very same g_{q,p}. There is no claim of simultaneous sharp measurement of slow position and momentum: this is a coherent rank-one POVM, and the two identities use its two different exact marginals. They also hold when the mask is intersected with a q-only or p-only measurable good-center event, respectively. General joint good events are used only after the unconditional positive bounds.

## 2. Transfer of arbitrary scalar bands and incorrect-center costs

Suppose the physical canonical chart model provides position and dual-frequency bands

 X={ (u,x): |c_+ + b_1^+(u)+Σ_j b_j^+(x_j)|≤δ },
 Y={ (v,y): |c_- + b_1^-(v)+Σ_j b_j^-(y_j)|≤δ },

where incoming sign/reflection conventions and signed structural increments are absorbed in the real b_i^±. Use them only in their local chart intervals, extend them measurably outside, and include all external-box mass among the initial leakage. Let L_+=||1_{X^c} f||² and L_-=||1_{Y^c} F_h^{1+d} f||².

For R≥1 and ε>0 choose q-only good centers G_+ on which, for every x within the coordinatewise Rr_j box of q (and relevant chart interval),

 |Σ_j [b_j^+(x_j)-b_j^+(q_j)]|≤ε .                                       (4)

Define p-only G_- likewise, using Rs_j and b_j^-. This includes arbitrary nonuniform/adaptive slow leaf increments. Let

 I_q={u in fast model box: |c_++b_1^+(u)+Σ_j b_j^+(q_j)|≤δ+ε},
 J_p={v in fast Fourier box: |c_-+b_1^-(v)+Σ_j b_j^-(p_j)|≤δ+ε}.             (5)

On original band X and q∈G_+, indicator in (2) vanishes whenever |x_j-q_j|≤Rr_j for every j. On complementary Gaussian shifts the total mass ≤C_d exp(-cR²). Hence

 ∫_{q∈G_+} ||1_{I_q^c}g_{q,p}||² dν ≤ L_+ + C_d e^{-cR²}||f||²,          (6)
 ∫_{p∈G_-} ||1_{J_p^c}F_h g_{q,p}||² dν ≤ L_- + C_d e^{-cR²}||f||².     (7)

For chart boundary crossings in (4), include their kernel probability in the displayed error, or require centers/boxes to lie inside the fixed inner chart. These statements require no operator-norm estimate on the fast or slow localizer, no differentiability of b, and no flatness of each conditional outcome. The total weighted probability of center pairs not satisfying G_+×G_- is exactly the corresponding integral of ||g||². If this probability is known small from actual geometry, it is added only once. Equations (6)–(7) also upper bound their left sides on any subset of the jointly good center pair set, by positivity. A jointly-dependent fastest-gap event is therefore permissible at the final use, without inserting it into a Plancherel step.

## 3. Exact averaged one-dimensional Fourier consequence

For measurable finite intervals or arbitrary measurable finite-measure masks I,J on the real line,

 ||1_J F_h 1_I||op ≤ ||1_J F_h 1_I||HS = sqrt(|I||J|/(2πh)),              (8)

by the exact constant-modulus Fourier kernel. Thus if on a measurable set G⊂G_+×G_- of slow outcome centers one has |I_q||J_p|/(2πh)≤a² for a<1 fixed, then each g=g_{q,p} satisfies

 (1-a)||g|| ≤ ||1_{I_q^c}g|| + ||1_{J_p^c}F_h g||.

Indeed ||1_J F_h g|| ≤ a||1_I g||+||1_{I^c}g||≤a||g||+||1_{I^c}g||, and ||g||≤||1_JF_h g||+||1_{J^c}F_h g||. Squaring, integrating over G and using (6)–(7) gives

 ∫_G||g_{q,p}||²dν ≤ [2/(1-a)²](L_+ +L_-+2 C_d e^{-cR²}||f||²).            (9)

This works without any exclusion of fast model amplitudes outside a smaller Planck cell: the scalar fast intervals come directly from the two old support bands and the slow center values. Thus, whenever actual adaptive cumulative multipliers make the *slow* local Gaussian increments small as in (4) and simultaneously the fast dual interval product a strict fraction of h, all those good outcome center pairs are impossible at positive mass in the limit of vanishing errors. This is only the conditional geometry-to-quantum bridge; it does not establish that the actual near-mode supplies such center pairs.

For the full original ensemble sum (1), (6), (7), (9) over parent unnormalized model vectors. Different parent charts, signed scalar constants, and fixed-for-that-chart widths simply give separate identities. Gaussian tails are uniform in widths after rescaling. If R grows slowly, ensure (4) holds at those widths; alternatively choose R large fixed compared with the relevant strict Fourier gap. There is no number-of-outcomes factor in any error.
