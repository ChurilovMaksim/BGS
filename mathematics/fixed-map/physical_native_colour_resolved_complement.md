# Winding-colour resolution of the original W6 long-alignment complement

Registered scope: **BGS-TRACE-910**.

Core result: the cross-colour complementary canonical signed subtotal, also after the vetted sparse, near-template and dressed-torsion exclusions, equals the genuine four compatible-fibre signed defect of TRACE-610 up to o(1). No sign, tightness, or cancellation of that defect asserted. The full 16 source/target blocks use a marked fixed double cover.

Use odd N, literal τ=10^-80, m/N∈[5/4,7/4], exact W6 roots x labeled via H L=F H on G_m=Fix(L^m), and w(t)=16(1−4|t−3/2|)_+². Let G=(Z/2)^2, n_m(x)=(L^m−I)x̃ and c(x)=n_m(x) mod2. The color is well-defined because L≡I mod2, it is additive on G_m, and c(L^j x)=c(x). Let W_s be the normalized symmetric union weight of TRACE-897. Define C_k(Q;m)=Σ_(x,y:c(y)−c(x)=k) overline(β_x)β_y Q(x,y), where Q is a real symmetric mask.

## 1. Canonical W_s supplies exactly the zero difference colour

In TRACE-896 localize a single relative origin to the fixed polynomial number of displacement classes y−x=v. The discarded Gaussian far part and the D_jD_k Bonferroni overlaps in TRACE-897 are bounds on **termwise absolute** mass, so any bounded color multiplier preserves those errors. For v in a retained class c(y)−c(x)=c(v) is constant across the x-sum. Thus the original nonzero-class oscillatory integral estimate, polynomial census, and bounded relative error sum remain valid with 1_{c(v)=k} or a character χ(c(v)). In the zero displacement class only k=0 occurs and D(x,x)=1. TRACE-896's quantitative proof (oscillatory N^-1/4, combined exp(10^4 ℓ)≤N^.00002, finite saddle error polylog/N, superpoly Gaussian tail) permits a safe O(N^-1/5) total one-origin off-diagonal error. Re-rooting preserves c and β exactly. Bonferroni and exchange prove

C_k(W_s;m) = 1_{k=0} m Σ_x |β_x|² + O(N^(4/5))

uniformly in the band, allowing a larger fixed constant; weakening to m 1_{k=0}+o(m) also suffices. Thus the canonical mark is 4 in zero color and zero in each other color. This subtraction is not inferred from positivity of a signed orbit sum.

## 2. Exact complement by four compatible fibres

For ξ∈G put χ_ξ(k)=(-1)^(ξ·k). Under the exact odd-comb conventions of mathematics/fixed-map/physical_native_four_fibre_cross_color.md §§1–2 (TRACE-610),

T_ξ(m)=Tr U_ξ^m=Σ_x χ_ξ(c(x)) β_x.

U_ξ is the actual one-step unitary in the fixed compatible character fibre, U_0 the original. Opposite sign winding convention has no effect mod2; the common scalar lifts are the same ones in this identity. Define V_ξ(N)=N^-2 Σ_m w(m/N)|T_ξ(m)|². Exact finite Walsh inversion gives C_k(1;m)= (1/4)Σ_ξ χ_ξ(k)|T_ξ(m)|². Consequently

N^-2 Σ_m w(m/N) C_k(1−W_s;m)
 = (1/4)Σ_ξ χ_ξ(k)V_ξ(N) − 4·1_{k=0} + O(N^-1/5).

In particular zero-color complement is (V_0+V_1+V_2+V_3)/4−4+o(1), and the combined cross-color complement is V_0−(V_0+V_1+V_2+V_3)/4+o(1). Here the subscripts 1,2,3 stand for three nontrivial characters, not temporal clocks. This is precisely TRACE-610's signed four-fibre defect, no separate estimate or changed-coupling average. All known zero-circulation forward relinkings, including TRACE-771 and ‑608, lie in the zero difference color by TRACE-609, so their local signed completions cannot furnish this independent channel.

For every fixed k the same statement holds after removing the vetted E family (saturation of sparse planar carry V_K and TRACE-800 low-template D_κ) and the symmetric dressed torsion tube. For k≠0 the nonzero per-v signed absolute C(v) bounds for V_K,D_κ can be summed directly with color restriction, since c(v)=k is fixed. Absolute two-origin overlap bound gives the same for the saturated union. For k=0, adding v=0 gives the mΣ|β|² same-color contribution, which cancels its complete W_s term; the absolute W_s outside E is already negligible. Dressed torsion deletion is termwise absolute, valid with any such mask. This does not claim signed equality after an additional hard restriction to the narrow positive-typical carry histogram. On the exact survivor, positive cross-color mass remains asymptotic to (3/4)(Σ|β|)² by TRACE-609's four color partition, since W_s abs mass polynomial, the exp(o(m)) E direction count times Cauchy per bare v is exp(o(m)), and the dressed tube is exp-small. The [.74,.76] restriction preserves the **positive** fraction but not automatically its signed value.

## 3. Individual source/target colours via a fixed cover

Fix c(x)=a and c(y)=b in a single nonzero retained displacement v. Necessarily b=a+c(v). TRACE-896 writes the class signed sum, up to per-v absolute Cauchy error O(ℓ log N/N)+exp-small, as a pressure-zero weighted periodic sum of a base test f_(v,N) with fixed-exponent Hölder norm poly(N); it incorporates the exact limiting carrier of integer degree, modulus ratio, and the natural physical Gaussian. Thus multiplying the original x-sum by a source character χξ(c(x)) preserves those absolute errors. To estimate the main term for ξ≠0, take the fixed double covering ℝ²/Λξ, Λξ={n∈Z²:ξ·n even}. The physical map descends to it because its lift is L-equivariant on lattice; the base structural conjugacy lifts. Each base periodic root of even ξ-c has two periodic lifts and every other root has none. Therefore

Σ_x χξ(c(x)) exp(−S_mφ(x)) f_(v,N)(Hx)
 = Σ_(cover roots x') exp(−S_m φ̃(x')) (f_(v,N) pulled back)(x')
   − Σ_(base roots x) exp(−S_mφ(x)) f_(v,N)(Hx).

Both fixed pressure-zero equidistribution theorems have the same normalized area main integral and exponentially small errors times the Hölder norm: use weighted_periodic_equidistribution.md on each mixing hyperbolic torus, or repeat its marked transfer derivative and geometric boundary proof on the fixed lattice. The pressure, boundary and unit leading factor are checked on these very covers for the color weights in mathematics/fixed-map/physical_native_relinking_positive_mass.md §1. The lifted map preserves normalized physical cover area, so lifted and base main integrals agree exactly. This yields exp-small for the principal χξ-weighted test; no signed oscillation input on new cover carriers is required. The base ξ=0 uses TRACE-896 itself. Walsh inversion then bounds each nonzero displacement class with fixed base colour, and combine census/errors. On v=0, diagonal colour squared mass is 1/4+O(N^-1) by the same positive partition. Re-rooting preserves individual colors and overlaps are still bounded absolutely.

Thus define the 4×4 Hermitian matrix B_{a,b}(Q)=N^-2 Σ_m w Σ_{c(x)=a,c(y)=b} overlineβ_x β_y Q. The full long union has B(W_s)=I_4+O(N^-1/5). Let H_{ξ a}=χξ(a)/2 be the unitary Walsh matrix and G_{ξη}=N^-2 Σ_m w overline(T_ξ(m))T_η(m) the genuine four-fibre trace Gram matrix, with common unit phase aligned by exact comb identity. Exact unrestricted B(1)=H^* G H/4, so B(1−W_s)=H^* G H/4−I_4+O(N^-1/5). No assertion that this finer 16-block formula survives a **signed** sparse/template deletion without additional base-color control; the difference-color deletion in §2 already does. No spectral gap or sign conclusion.

## Finite algebra check

Exact integer-complex V8 check using 256 deterministic four-color amplitude vectors verified 1024 Walsh inversions including diagonal colours; in each case sum of nonzero difference colours was |T_0|² minus average four |T_ξ|². Analytic estimates and physical identifications are above, not inferred from that finite arithmetic.

The same 16 entries hold for the natural position-only union of TRACE-898. Its discarded coarse ghost and fine far contributions are already negligible in absolute mass, unchanged by a color selector; on the zero deck mode the same fixed short packet census and double-cover transfer apply with position-only Planck weight. The absolute multiple-origin bound also does not use color.
