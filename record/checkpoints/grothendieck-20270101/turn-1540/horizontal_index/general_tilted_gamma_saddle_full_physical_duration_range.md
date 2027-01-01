# Tilted exact duration multiplier: positive signed saddle throughout the full subcritical physical source-count scale

**Scope.** Strengthens the exact gamma multiplier relative positivity of 13931805 and the actual two-dimensional full-W6 triangle extension f813865c. The earlier un-tilted kernel argument needed D=o(√W), W=m/d≈N^{1/3}, because derivatives of real positive analytic H ratio cost O(D) across angular width W^-1/2. Here match angular slope to a TILTED gamma kernel saddle, retaining positivity and exponential rate for ALL D=o(W). Apply to actual literal full matched five-tag selected library at D=N^α for 0<α<1/3, i.e. every fixed power strictly below the physical source count limit. This is signed duration smoothing and selected compensation, not actual dense quantum polynomial marks, not the entire unmatched W6 or BGS universality.

## 1. Analytic gamma log derivatives and shifted positive integer law

Use either exact one-dimensional multiplier f_q^± of f813865c Eq2, q≈N, d≈N^{2/3}, W=q/d. They are the gamma ratio analytic interpolations normalized at n=0, with usual real positive branch on |x|≤δ W (including negative x); positive physical integers on support reproduce products. Write ℓ_q(z)=log f_q^±(z). The same digamma argument gives, uniformly |z|≤3δW,

    ℓ_q(z)= z log(1−z/W)+O((|z|+1)^2/q).                (1)

For ± factors the segment endpoints differ length z, and O(1) offset in numerator/denominator does not change estimate. Cauchy on slightly smaller disks yields for real |x|≤δ W (δ sufficiently small), and corresponding complex neighborhood,

    ℓ'_q(x)=−2x/W+O(x²/W²+1/d),
    ℓ''_q(x)=−(2+O(δ))/W+O(1/q),
    ℓ'''_q(z)=O(W^-2).                                   (2)

On |x|=o(W), Wℓ''→−2 uniformly. At x=0 exact derivative is ψ(q)−log q or ψ(q+1)−log q, hence O(1/q) (for root location O(1) estimate; even O(1/d) sufficient since W/d=o1). For complex q' in fixed-radius relative disk around q, the same gamma integral and expansion applies uniformly if |x|=o(W) fixed as parameter, giving |ℓ_{q'}(x)|≤C(x²+1)/W. Cauchy in q thus

    |∂_q ℓ_q(x)|≤C(x²+1)/(q W),  |x|=o(W).             (3)

Use exact finite taper a_k=f_q^±(k)P_M(k) for integer k∈[-M,M], M half-integer≈δW, P_M=[1−(z/M)^{2L}]², L≈aW small a. Every REAL a_k≥0 even at negative k (gamma arguments positive), and P_M≈1 exp-close on |k|≤M/2 (strict interior), a_0=1. These negative degrees are auxiliary kernel only, not physical durations. Kernel P_W(θ)=Σ a_k e^{-ikθ} entire periodic. Exact physical multiplier recovered by angular convolution and exp tail control as in 13931805/f813865c; no change to physical coefficients.

For y real o(1), let x_y be the unique continuous real maximum of φ_y(x)=ℓ_q(x)+y x on [-M,M], given by ℓ'_q(x_y)+y=0. Strict concavity (2) ensures interior when |y|=o1; x_y=O(W|y|+1), derivative dx_y/dy=−1/ℓ''(x_y)≈W/2 on x_y=oW. For such y, real strong concavity gives

    φ_y(x) ≤ φ_y(x_y)−c (x−x_y)²/W, |x|≤M.             (4)

For |x−x_y|≤C√W Taylor and (2) yield φ_y=φ_y(x_y)−(x−x_y)²/W+o(1) on fixed scaled compact, uniform y=o1. Hence discrete gaussian summation (fractional center harmless) and taper ≈1 there give uniformly

    Z_W(y):=P_W(iy)=Σ a_k e^{yk}
                =(1+o(1))√(π W) e^{φ_y(x_y)}.           (5)

For fixed ξ real, the centered tilted kernel satisfies by same dominated Riemann sum

    e^{i x_y ξ/√W} P_W(ξ/√W+iy)/Z_W(y) → e^{-ξ²/4}.     (6)

This is a positive tilted INTEGER law calculation; no original kernel positivity assumed as function θ.

## 2. Uniform normalized angular gaussian after tilt (including alias boundaries)

Need an integrable bound around saddle rather than only fixed ξ. The compact C¹ interpolation f(x)P_M(x)e^{yx} on [-M,M], zero outside, has absolutely summable aliases after two integrations by parts. Poisson and same holomorphic rectangle shift as 13931805 (each ξ=θ+2πn shift imaginary coordinate η=−sgn ξ min(κ W|ξ|,κ0M)) apply. On real x, ℓ_q'(x) real, so analytic second-derivative bound gives

    Re ℓ_q(x+iη)+ y x ≤ φ_y(x)+ C η²/W
                         ≤φ_y(x_y)−c(x−x_y)²/W+Cη²/W.  (7)

Here use (2) complex version and real linear term imaginary, NOT the uncentered x² bound that could lose exp(C x_y²/W) at a distant saddle. Taper: for |x|≤M/2 and |η|≤κ0M small cap, |(x+iη)/M|≤.6, so bound ≤2. For |x|≥M/2, x_y=o(W), and |x−x_y|≥c|x|; the previous global bound |P_M|≤C exp(c1(x²+η²)/W) with c1 as small as desired (choose taper a≪δ²), absorbs some real centered decay in (7). Thus all horizontal integrations retain exp(φ_y(x_y))√W times exp(-cW min(ξ²,|ξ|)). At vertical edges x=±M retain exp(φ_y(x_y)−cW) since saddle x_y=oW. Positive imaginary term absorbed by small cap. For large aliases use exactly double zero estimate |P_M(±M+iη)|≤C (L/M)^2 |η|² exp(CL|η|/M); L/M=O(1), linear Fourier gain beats exponential and yields summable (1+|ξ|)^-3. This controls all alias boundary sides after tilt, no false Gaussian localization of a hard cutoff. By (5), dividing by exact normalizer yields

    |P_W(θ+iy)|/Z_W(y) ≤ C e^-cWθ²+C e^-cW, |θ|≤π,    (8)

uniform y=o(1). This is the shifted analog of 13931805 Eq4, crucial when x_y≫√W. Kernel entire permits angular contour shift next even though gamma interpolation is only local in degree.

## 3. Signed analytic positive saddle with complex angular phase matching

Let H_D(z)=exp(D h_D(z)), zero-free analytic, real positive on real interval, normalized log h_D real there, uniformly bounded with all fixed derivatives on common larger disk. Assume D→∞, D=o(W). Let u in a compact interval strictly inside positive real disk. Want uniform asymptotic for exact duration transform F_q H_D(u) at degree cutoff K=A D; for now use tapered full kernel, difference from exact is exp(-cD)+exp(-cW+CD) absolutely as earlier Cauchy argument (choose A large for any fixed desired rate). 

Define M_H(y)=(u e^-y) (log H_D)'(u e^-y), real O(D) with derivative O(D). Solve

    x_{y}=M_H(y).                                        (9)

Because x_y increasing with derivative ≍W, and |M_H'|≤CD=o(W), there is unique solution y=O(D/W)=o1 by intermediate value at ±C D/W. It may be negative (e.g. H_D=1/H(-z)). Then x_s=x_y=O(D). All real arguments u e^-y remain in common disk. Shift angular θ contour from real to θ+iy exactly, since H_D(u e^{iθ}) times finite kernel entire in θ in that strip, both periodic. For θ real near0,

    H_D(u e^-y e^{iθ})/H_D(u e^-y)
              = e^{i x_s θ} exp(O(D θ²)),                (10)

analytic log derivative and (9); real x_s matters for modulus. Put θ=ξ/√W. Since D=oW, correction exp(O(D θ²))→1, and (6) centered kernel gives e^-ξ²/4, positive real limit. Bound (8) and (10) dominate scaled integrand by C e^-cξ² on small fixed θ arc, since D/W→0. Far angles use H ratio ≤exp(CD) (uniform analytic log) times e^-cW, negligible. Therefore normalized integral = (1+o1)/√(π W) (∫ e^-ξ²/4/(2π)=1/√π). Use (5):

    F_q H_D(u) = exp Φ_H(u,q) ·(1+o(1)),                 (11)
    Φ_H=log H_D(u e^-y)+ℓ_q(x_s)+ y x_s,

uniform u, q≈N. This is REAL POSITIVE asymptotic even for signed Taylor coefficients because actual transform has real coefficients; no evenness of f or exact complex kernel positivity required. Exponent differs log H_D(u) by O(D|y|+x_s²/W+|y x_s|)=O(D²/W+1)=o(D). Thus exponent rate preserved throughout D=o(W), not merely D=o√W. The absolute Cauchy/taper tail in recovery of exact cutoff is negligible RELATIVE even when H_D(u)<1 exponentially, by choosing K=A D with A sufficiently large for all bounded log envelopes. If degree count shifted by fixed derivative order, same tail bound. At general two-variable multiplication with product separate H_D(u),E_D(v), both have real positive exponents and can tilt independently (including opposite y signs) as long both W scales diverge and D=o(each).

**Derivative and analytic multipliers upper.** On shifted contour, replace H_D by its fixed derivative H_D^(a), bound |H_D^(a)/H_D|≤C_a D^a on common smaller disk by bounded log derivatives. Equations (8),(10) yield absolute transformed derivative ≤C_a D^a exp Φ_H, by same normalized ξ integral bound (without asserting its sign). More generally product H_D(u)E_D(v) times a bounded analytic multiplier (or polynomial D envelope), with u,v real positive compacts and independent gamma kernels, gives product bound D^C exp(Φ_H+Φ_E) by shifting both angular variables and using near-angle bounded multiplier; far angles exponentially suppressed e^-c min(W_q,W_j)+CD. This includes rational 1/(u+v) factors near positive angular arcs (bounded there) when global analytic expression has removable singularity; outside use entire germ's exp(CD) bound and Gaussian suppression. For small v without gamma localization, apply Cauchy in v at small radius and exact scalar f_j≤1 as in f813865c. In that case shift q contour only, multiplier analytic bounds uniform on that small complex v-circle. These upper estimates need no sign for derivatives or mixed multipliers.

## 4. Envelope derivative when q=N u (needed by exact direct reflected rows)

For physical q=uN vary u real across compact, d fixed N, so W_q changes smoothly. The selected continuous saddle is differentiable since strict implicit derivative in (9) is ≍W; y and x_s satisfy both stationarity equations. Differentiate explicit Φ_H:

    d/du Φ_H(u,uN) = e^-y (log H_D)'(u e^-y)
                         + N ∂_q ℓ_q(x_s).              (12)

Indeed coefficients of dy cancel since derivative log H in y is -x_s and +y x_s contributes x_s; coefficients of dx_s cancel by ℓ'_q+y=0. No differentiation of asymptotic o1 in (11). By (3), second term O(D²/W+1/W)=o(D). Therefore if h_D→h uniformly analytic and h'(u)>0 on compact, (12)=D h'(u)+o(D) uniformly, between cD and CD. This controls actual direct endpoint localization in v even for D≫√W. If q shifts by O(d+S) with S=o(N/D), continuous exponent relative ratio exp(O(D(d+S)/N))=1+o1 because D/W→0. For traces where q=uN integer only, (12) is a real interpolation comparison between integer samples, not a differentiation of discrete duration support. The exact supported physical degrees all in K≪W, so interpolation formula (11) applies everywhere being compared.

## 5. Application: full original W6 stretched-exponential tag compensation for every fixed α<1/3

Use literal full reflected source and notation of f813865c: D_+≈N^α, D5/D_+=fixed L0 p^-3, K=O(D)=O(N^α), 0<α<1/3, true min duration d=ceil(N^2/3/4), physical maximum k≈W≈N^1/3. All actual endpoint Gibbs densities and corrected/literal phases RETAINED, same exp-small e^-c√N+O(KlogN) geometry/atom and spectator errors valid. Light shifts cutoff N^γ with α<γ<1−α (e.g. α<γ<1/3), so discarded exponential light tail beats absolute schedule entropy and D N^γ/N→0. Exact actual light L_N(1)=1 and parity retained. Combined tagged row suppression of f813865c §§3–4 already required only D=o(N^1/3), so exact combined full k≥2 result −8/3+o1 valid without change. Need only strengthen plus-only positivity §5 there, as follows.

Fine H=H_+ with h_D→h_p(z)=−pz−log(1−pz), h'_p>0 on compact. Write G_D(u)=exp Φ_H(u,uN)>0, whose derivative of log between cD,CD by (12), and log G_D(u)=D h_p(u)+o(D). Direct rows u=t−v+O(light/N), 0≤v≤.5: near v≤M/D, exact q multiplier H=G_D(u)(1+o1), positive, and exact j multiplier of E(v)=1/H(−v) equals1+O(Dv²) by Cauchy at2v (constant exact, all n>j/d unsupported zero); cutoff tail exp-small. Thus positive near-direct contribution proportional to G_D(t)/D. Beyond M/D but v≤ε small fixed, same Cauchy bound exp(CD v²), q positive and derivative lower gives |row+1|≤C G_D(t)e^-cDv/2. Hence tail ≤C e^-cM G_D(t)/D. v≥ε: tilt both H(u) and E(v) (latter negative y allowed), yield rate D[h_p(u)−h_p(−v)]+oD strictly below h_p(t) with fixed gap, uniformly. Riemann sum error for near endpoint controlled by log derivative O(D), discrete spacing1/N with D/N→0; Dirichlet integral scale G_D(t)/D, compare using continuous Φ not derivative of o1. Thus direct sum =(1+o1)∫_0^(1/2) G_D(t−v) dv, positive ≍G_D(t)/D, common for all light shifts (relative shifts O(D N^γ/N)=o1). Additive −1 row negligible. Asymptotic relative comparison via fixed M then M→∞ holds uniformly t.

For reflected and strict-seam terms the exponent h_p(t−1+v)−h_p(−v) strictly smaller than h_p(t) uniformly (earlier e847ad38). At v≥ε apply tilted two-variable derivative upper from §3 to exact Pascal derivatives and real shifted q,j (d shifts normalized o1 with exponent o1 by D/W→0); at small v use q tilt and small-v Cauchy with gap h_p(t−1+ε)+Cε²<h_p(t). Multiply by finite triangle polynomial N^C still negligible against fixed pressure gap since D polynomial. All exact branches/parity/equality counted, no need replace by continuum derivative limit. For cutoff row A=(uR_u+vR_v)/(u+v), same tilted multiplier upper yields direct near-small v bound |N c_cutoff|≤C D G_D(t)e^-cDv/2, scaled q differences ≤C D^{a+1} G_D(t)e^-cDv/2 by Pascal and shifted-­q comparison (12). Fully direct d,d−1 pair bound relative O(dD/N+d²D²/N²)=o1 now holds for ALL D=oW=N/d. Other reflected/partial cutoff arguments have fixed exponential gap, as before. Thus complete fine plus-only actual signed response positive with rate exp(cN^α), no cancellation from light signs because all retained light shifted direct mains common relative and L_N total1. This is the same proof as f813865c §5 replacing only its un-tilted D≪√W relative estimates by the accurate saddle (11),(12).

Conclusion: actual fully matched finite original W6 selected library with **any fixed 0<α<1/3** achieves W_+≥exp(cN^α), combined five-tag W=−8/3+o(1), disjoint tag complement −W_+−8/3+o(1). All source count K=O(N^α) strictly below physical max, no arbitrary duration extension and no nonunitary reflection argument. This is not a bound for full unmatched primitive library, nor cancellation of all noncommon-flight pairs. No polynomial-size extension of earlier D-sublog dense quantum induced return analysis (its error budget still different) or proof of J₂/Sine₂ claimed.

## 6. Bounded finite replay (not the asymptotic proof)

`verify_tilted_gamma_saddle_full_range.py`, SHA256
`f9ed9479845bfa82ca98448dfd90dbaa2c07811d22b06826e48f2a65e200fcc0`,
normal and optimized Python byte-identical JSON result
`3a1de265fc85f3f108099590655c8943ac225dfc7da98ca50a8cd7408561428f`: PASS.
Eight positive Taylor-coefficient cases and six signed alternating
coefficient cases (both duration multipliers). The exact relative positive
ratios versus the saddle exponent progress .8496,.8839,.9121,.9346;
signed alternating relative ratios 1.0812,1.0456,1.0276.
Old untilted substitution may lose a factor as small as
1.84e-142 in these positive finite cases. Signed negative-saddle shifts
range from -6.472 to -5.577, evaluated at 360-digit precision.
These bounded computations check sign and phase conventions, the distant
saddle contribution, and nontriviality of the correction; they neither
certify uniform complex-contour estimates nor extend the physical geometry.
