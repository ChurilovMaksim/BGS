# Universal single critical cell width with zero quadratic and negative cubic proper-loop pressure

**Result.** Sharpen 87fcf098: one naturally specified critical proper-cell scale, given by a universal scalar sinc integral, has leading Z2=0 and strictly negative Z3, with ALL relative cycle lengths allowed. There is no need to mix coarse and critical chart groups, tune a dimension ratio, or select cycles of length three or five. It yields the same all-type absorbing chart reservoir in original unmarked direct and finite W6 constructions. New input is an exact limit of the previously merely bounded crossed trace t3. This is a local physical pressure mechanism, not proof of full J₂ or Sine₂.

## 1. Exact crossed pinching trace at every fixed critical cell width c

Use the notation and geometry of 87fcf098 with any fixed c∈(0,5/8], M=ceil(D/c), and micro-mask fractions α_u,α_s, p=α_uα_s fixed sufficiently small. In particular A=[[0,G],[G*,0]], V=diag(V_u,V_s) with pinched Grams V_u=E_u X,V_s=E_s C. Realized actual local connector perturbations are superpolynomial in the mesochart D and exact endpoint densities retained. The pinched Gram comparison, normalized s2 limit, op≤pc+o(p), s3≤(c+o1)s2 and leading exact Bass Z2,Z3 formulas of 87fcf098 apply verbatim at this fixed c. We show

    t3=Tr(A V A V)/(2 p³D)=Tr(G V_s G* V_u)/(p³D)
       → μ(c)^2,                                                (1)
    μ(c)=(1/c)∫_[0,c]^2 sinc²(π(a−b)) da db.

Center both flat Fourier coordinates in [−1/2,1/2] by separate unitary phase multipliers; they commute with the cell projections and micro-mask projections, hence do not change any trace in (1). The centered Gram kernel after these gauges is D sinc(π D(y−y')). For each critical cell with lower endpoint x_i or y_j, rescale local coordinate a=D(x−x_i), b=D(y−y_j), each in [0,c_D], c_D=D/M→c, using the unitary L² rescaling. The exact flat block connector kernel in these coordinates is

    D^(-1/2) e^(2πi D x_i y_j) χ_{u,i}(a)χ_{s,j}(b)
       e^(2πi(y_j a+x_i b)) e^(2πi ab/D).

Replacing the final factor by 1 makes a rank-one block, with Hilbert–Schmidt error O(sqrt(p) D^(-3/2)) uniformly since a,b bounded and retained measures α_u c_D, α_s c_D. Over the O(D²) blocks this is global HS error O(sqrt(p/D)). The original G op bounded O(sqrt p), HS O(sqrt(pD)); for the rank-one block replacement one only needs its HS difference, not uniform operator convergence stronger than that. In the crossed trace, replacing one occurrence of G costs at most ||V_s||·||V_u|| times the two HS factors, hence O(p³)=o(p³D). Same for the other occurrence. Original G actual nonlinear/gauge approximation even smaller.

For pinched Gram block operators, use the micromask comparison of 87fcf098: V_s approximates the direct block pinching of α_u P_s F_D*F_D P_s, and V_u similarly with α_s. The total HS errors are o(p sqrt D), and op norms bounded O(p); replacing either V in Tr G V_s G* V_u costs o(p³D) by HS Cauchy and ||G||²=O(p), using the original flat G before block replacement if preferred. After rescaling, actual block models are exactly α_u χ_{s,j} S_{c_D} χ_{s,j} and α_s χ_{u,i} S_{c_D} χ_{u,i}, where S_l on L²[0,l] has kernel sinc(π(a−b)). Every trace term between different chart-axis blocks can therefore be computed as the sum over connector blocks i,j; the pinched Gram matrices have no cross-cell blocks.

For real ξ∈[−1/2,1/2], define

    L_l(ξ)=∫_[0,l]^2 sinc(π(a−b)) e^(2πi ξ(b−a)) da db.

This is real nonnegative by the positivity of S_l (Fourier interval kernel). Inner products of the rescaled rank-one connector vector with the relevant pinched Gram block are, uniformly in i,j and ξ,

    α_u [α_s² L_{c_D}(ξ)+o(1)]  on the s shore,
    α_s [α_u² L_{c_D}(ξ)+o(1)]  on the u shore.

Indeed the two micro-mask factors may be replaced by their mean independently in these inner products: local rescaled microinterval width D/M_f→0, kernel sinc times phase has uniformly bounded first derivatives, so subtracting each interval center bounds the error O(D/M_f), uniformly over all critical cells (the microperiod divides each critical cell exactly). For p fixed this is o(p constants); if shrinking p moderately the same high subdivision gives the relative errors. Signs of ξ opposite on the two shores are immaterial since L_l is even. Each pair block trace is the product of these inner products times D^-1, overall p³ D^-1 L_{c_D}(x_i)L_{c_D}(y_j)+o(p³/D). Sum over the M² pairs and normalize by p³D:

    t3 = D^-2 (Σ_i L_{c_D}(x_i))(Σ_j L_{c_D}(y_j))+o(1)
       → c^-2 [∫_{−1/2}^{1/2} L_c(ξ)dξ]^2.

The Riemann sums are uniform as c_D→c; the integrand is continuous jointly. Finally integration over ξ yields a second sinc factor exactly, so ∫ L_c=c μ(c). This proves (1). No random-phase averaging is involved: the integral is the actual deterministic uniform critical-cell center Riemann sum. The double block-local masks and separate endpoint phases were retained.

## 2. A unique universal width cancels the leading quadratic

The function μ(c) has representation

    μ(c)=2∫_0^c (1−r/c) sinc²(πr) dr,
    μ'(c)=2 c^-2 ∫_0^c r sinc²(πr) dr >0.

It is strictly increasing and continuous, and μ(1/2)<1/2 (strict sinc²<1 a.e. off diagonal). Moreover μ(5/8)>1/2 by a simple rational bound: for |x|≤π·5/8<2, the alternating cosine expansion of (1−cos(2x))/(2x²) gives

    sinc² x≥1−x²/3+2x⁴/45−x⁶/315.

The remainder after the last negative term is nonnegative, since subsequent alternating terms start positive and their magnitude ratios <1 uniformly on |x|≤2. Mean even difference powers on [0,c]^2 are 2c^(2k)/((2k+1)(2k+2)). Thus at c=5/8, using 9<π²<10,

    μ(c)≥ c[1−10 c²/18+162 c⁴/675−1000 c⁶/8820]
         =234924635/462422016 >1/2.

Consequently there is a unique c_*∈(1/2,5/8) such that μ(c_*)=1/2. Define each actual chart's proper-cell count M=ceil(D/c_*), with its fine micro-subdivision as before. This is a universal fixed cell-width rule, not dependent on the spectral probe, target clock, other chart dimensions or individual phases. Rounding c_D→c_* is sufficient, by the uniform asymptotics. From the exact Bass coefficients (87fcf098) and (1),

    Z2/(p²D)=1−2μ(c_*)+o1=o1,
    limsup Z3/(p³D)≤1+4 c_* μ(c_*)+3 μ(c_*)²−6 μ(c_*)
                       =2 c_*−5/4 <0.                         (2)

We used only s3≤c_* s2; no need to evaluate the third trace of S_c. Thus a single critical scale has zero leading quadratic and a strictly negative cubic. Both the fine and coarse extremes have positive cubic; this is a genuinely new intermediate spectral pinching feature. By continuity there is an interval of widths of size O(p) around c_* preserving the subsequent negative patch margin even with nonzero residual quadratic; exact c_* is the canonical unadjusted choice.

## 3. Unrestricted proper pressure is absorbing

Use the exact scaled analytic Bass envelope of 87fcf098 §3, |Z_l|/l≤C D(C0p)^l. Summing actual charts all with the single proper-cell rule c_* gives H_A with all relative loop types, no type restrictions, total dimension D_*≥many chart dimensions, and

    Z2^A=o(p²D_*)=o(p³D_*) (p fixed),
    Z3^A≤−c_3 p³D_* for some fixed c_3>0,
    log(H_A(u)/H_A(−v))=(Z2^A/2)(u²−v²)
                        +(Z3^A/3)(u³+v³)+O(p⁴D_*).

Choose p small relative to c_3 and the fixed q/v compact domain constants. The cubic is uniformly negative on the original positive triangle region u≥.2,0≤v≤.6, and the same small complex angular patches and small-v full disk as 87fcf098; direct u=t(1−a),v=ta also has u³+v³≥t³/4. Thus the exact all-type ratio and required derivatives are exp(−c_pD_*), with global analytic envelope exp(CD_*), precisely the absorption input to the signed gamma transfer. This reservoir is now **one universal local proper-cell geometry** with no coarse group admixture, length tags, or external dimension-ratio tuning. Intrinsic chart color distinguishes occupied reservoir charts from the separate core, and all types/counts are permitted subject only to the same physical total source cutoff.

All precise corollaries of 87fcf098 §5, f14d2381/00d4f428 massive degree-truncated core and 333a40b9 arbitrary primitive-name independent core hold replacing their absorbing H_A by this single-scale H_A, since the identical fixed complex patch and global analytic bounds suffice. In particular original fully matched fixed-small-fraction selected fine positive chart core has explicit absolute combined −8/3 (direct −4), and independent arbitrary small-weighted-norm primitive excess core has absolute optional-reservoir combined zero. These are selected physically exact profile completions; no claim that this universal local geometry yields an exhaustive partition of all original unmatched profiles, or that high-excess-clock cores obey the required norm. The full J₂ and Sine₂ remain open.
