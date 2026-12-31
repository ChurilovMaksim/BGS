# Univalent analytic-multiplier stability and direct primitive-zeta evaluation formula for actual heated canonical bands

**Native scope.** Literal fixed map on the canonical odd tower N=41^n, unchanged τ=10^-80 and zero character. Uses actual corrected prequantum band TRACE765, exact strictly primitive determinant TRACE1128/1132, native short-trace arc cap TRACE113, exact finite heated Blaschke pair formula and new dimension-free moving subordination band bound (SHA 356d69d0…). The theorem replaces the entire linear-clock positive-time heated compact-band pair expression by explicit coefficients of the actual strictly primitive orbit zeta, with additive O(1/log N+N^-κ) error, without extracting zeta zeros, count UI or weak-law assumptions. This is a new stable analytic source identity, not an evaluation of those primitive coefficients or proof of J₂/Sine₂.

## 1. Multiplier-stable moving subordination coefficient bound

Inherit the normalized positive-real Herglotz source C_a(z) on |z|<1, analytic in the complex shape parameter a in a strip, and the univalent subordination mechanism of the prior dimension-free cap. For k in a fixed positive bounded interval, set F_a(z)=exp(−k C_a(z)/N), ψ_a(w)=w F_a(ψ_a(w)), and L_a(w)=log(ψ_a(w)/w), with the analytic origin value. The prior theorem proves ψ_a is an injective self-map, C_a(0)=1, and

            Σ_{j≥1} j |[w^j]L_a|² ≤ C/N,                               (1)

uniformly over all such normalized Herglotz functions (including complex shapes since their real parts remain positive).

Let g_a(z) be any jointly holomorphic multiplier on the disk and on a fixed complex neighborhood of the bounded real shape interval, with uniform supnorm ≤ε there. Define

    b_p^g(k,a)=[z^p] g_a(z) exp[−(kp/N) C_a(z)] .                     (2)

For fixed a the local analytic substitution w=z/F_a(z) (inverse ψ_a near zero, since F_a(0)≠0) gives by Cauchy's coefficient formula

    b_p^g(k,a)=[w^p] g_a(ψ_a(w)) · (w ψ_a'(w)/ψ_a(w))
             =[w^p] g_a(ψ_a(w)) (1+w L_a'(w)).                        (3)

Indeed F_a(z)^p z^{-p}=w^{-p} and dz/z=ψ_a'(w)dw/ψ_a(w); this is an exact local change of contour, not an assertion of a global inverse outside the univalent image. All functions on the right are analytic at zero. Since ψ_a maps the disk to itself, the bounded multiplier m_a=g_a∘ψ_a has supnorm≤ε. For any fixed B>0, projection P_{≤BN} onto Taylor degrees≤floor(BN) gives

 ||P_{≤BN} m_a wL_a'||H² ≤ ε ||P_{≤BN} wL_a'||H² ≤ ε sqrt(BN Σ j|[w^j]L_a|²) ≤ C_B ε.

The first inequality uses the triangularity of multiplication by an analytic Taylor series (discarded higher coefficients of wL_a' cannot affect lower coefficients) and the standard H² multiplier norm. The direct m_a term is also bounded in H² by ε. Thus (3) gives a uniform entire fixed-shape coefficient band ℓ² bound ≤C_B ε. Restrict to any band I_N={p:u_0≤p/N≤u_1}, 0<u_0<u_1≤B, with shapes a_p=k p/N in the real interval. The finite vector (b_p^g)_{p∈I_N} is holomorphic in a by (2). Apply vector Cauchy on circles of a fixed radius within the neighborhood to bound its ℓ² derivative norm by C ε, with no componentwise dimension loss. On the bounded real shape interval, componentwise fundamental theorem gives

 Σ_{p∈I_N}|b_p^g(k,a_p)|² ≤ 2||b_I^g(k,a_0)||² +2 length∫||∂_a b_I^g||² da ≤ C ε².       (4)

This multiplier stability is stronger than pointwise coefficient comparison (which loses √N on the moving diagonal). It relies only on the exact subordination Dirichlet bound and H² multiplication, not on trace energy of the source.

## 2. Direct strictly primitive zeta perturbation of the native radial source

Let D_U(ζ)=det(I−ζU_N), let B be the native corrected finite prequantum-band matrix identified in TRACE765 with ||B−U_N||op≤C N^-2, and let Z_prim(ζ) be the actual strictly primitive corrected orbit determinant, with exact relation

 Z_prim(ζ)=det(I−ζ B) exp L_N(ζ)

on a common fixed disk radius >1 and ||L_N'||≤C N^{1−κ} on a smaller fixed disk of radius still >1, κ>0, from TRACE1128/1132. This removes every nonprimitive repeat in the genuine calibrated corrected orbit trace determinant without moving its outer zeros. The constant phase of D_U is retained where useful.

For every ζ satisfying either |ζ|≤e^{−c/N} or e^{c/N}≤|ζ|≤e^{C_0/N}, with c>0 fixed, the exact native arc cap gives

 ||(I−ζU_N)^−1||op≤C_c N,
 ||(I−ζU_N)^−1||_1≤C_c N²/log N .                             (5)

To verify the second bound uniformly in center, if |ζ|≤1/2 it is immediate. Otherwise partition into native angles within turn distance 1/log N of the rotated probe (≤C N/log N levels, each cost O_c(N)) and the rest (each cost O(log N)); use the usual chord/radial lower bound on |1−ζλ|. The same applies outside the circle in the stated radial corridor. Neumann along the straight path U_N+r(B−U_N), r∈[0,1], gives invertibility and nuclear resolvent bound at most twice (5) for large N. Integrate the exact trace logarithmic derivative along this path to get a continuous-branch comparison

 log[det(I−ζ B)/D_U(ζ)]=O_c(1/log N).                        (6)

This bound is uniform across complex ζ in those regions and needs no global single-valued log branch; for analytic multiplier arguments below one can choose the canonical log at ζ=0 inside disk, or work directly with the determinant ratio. Outside estimates use the same path branch locally and hence the same multiplicative near-one estimate. No physical minimum gap is assumed.

For real a>0 define the actual finite Blaschke B_a(z)=overline{a_N} e^{-a} D_U(e^{a/N}z)/D_U(e^{-a/N}z), and its primitive analytic analogue

 \tilde B_a(z)=overline{a_N} e^{-a} Z_prim(e^{a/N}z)/Z_prim(e^{-a/N}z)=Σ_{p≥0}\tildeβ_p(a) z^p.

Here a_N is the actual leading determinant unit phase; any fixed unit scalar would leave the squared coefficients unchanged. The primitive function is not asserted inner. For bounded positive a its denominator is nonzero on |z|≤1 (inside radial margin larger than B radius error), and numerator/denom lie in the fixed continuation disk. Thus the series and boundary values are genuine analytic functions, not formal divergent primitive products.

Fix k range from s∈[s0,s1]⊂(0,∞), compact clock band [u0,u1]⊂(0,∞), and A larger than every a_p=k p/N on the band by a fixed positive margin. Consider a in a fixed complex rectangle containing the entire real shape range in its interior, with |Re a|<A by positive margin and bounded |Im a|. On |z|≤1 and ζ±=e^{-(A∓a)/N}z, both probes satisfy the inside condition of (5),(6). The zero-free factor obeys

 |L_N(ζ+)−L_N(ζ−)| ≤ C N^{1−κ}|ζ+−ζ−| ≤ C N^-κ,

because a remains in a fixed bounded complex set and the probes lie in the smaller fixed continuation disk. Consequently the ratio

 1+g_a(z)= [Z_prim(ζ+)/D_U(ζ+)]/[Z_prim(ζ−)/D_U(ζ−)]

is jointly holomorphic there and sup_{a,z}|g_a(z)|≤ε_N=C(1/log N+N^-κ). This directly uses the actual primitive analytic relation, including all its corrected physical phases; no generic source is introduced. From the exact Herglotz representation B_a(e^{-A/N}z)=overline a_N exp[−a C_a(z)] of the prior subordination proof (C_a positive-real for complex shape),

 \tilde B_a(e^{-A/N}z)−B_a(e^{-A/N}z)=overline a_N g_a(z) exp[−a C_a(z)].

Evaluate its pth coefficient at the actual moving a_p=k p/N. The multiplier lemma (4), followed by multiplication by the bounded recovery factor e^{A p/N}, gives

 Σ_{p/N∈[u0,u1]} |\tildeβ_p(a_p)−β_p(a_p)|² ≤ C ε_N².                  (7)

This is the actual native moving-diagonal improvement; relying only on uniform scalar coefficient error would cost √N on this band.

For real a in the same fixed positive interval, apply (6) on |z|=1 to the two unshifted radial probes e^{±a/N}z (inside and outside respectively). The same L difference bound holds, so |\tilde B_a(z)−B_a(z)|≤C ε_N|B_a(z)|=Cε_N since the actual finite B_a is inner. Ordinary Parseval yields

 Σ_{j≥0}|\tildeβ_j(a)−β_j(a)|²≤C ε_N²,
 Σ_{j≥0} ||\tildeβ_j(a)|²−|β_j(a)|²|≤C ε_N,                          (8)

uniformly in real a in this interval. The second follows by Cauchy–Schwarz and ||β(a)||₂=1, ||\tildeβ(a)||₂≤1+Cε_N. The primitive squared-coefficient measure need not have exact mass or mean one; only its TV closeness is used. In particular no unjustified primitive Blaschke inner-function claim is introduced.

## 3. Complete heated compact-band pair expression by strictly primitive zeta coefficients

The exact finite heat identity for actual U_N at normalized group time 4π²s/N is

 E|Tr(Brownian_{4π²s/N}U_N)^p|² = |β_p(a_p)|²/[4sinh²(a_p/N)]
                          + N Σ_{j≥0} min(p/N,j/N)|β_j(a_p)|²,
 a_p=2π²s p/N.

Let V_{N,w}^{heat}(s)=N^-2 Σ_p w(p/N) times this expression, for bounded signed w supported in [u0,u1]⊂(0,∞). Define the strictly primitive analytic proxy by exactly the same displayed formula with every β replaced by \tildeβ from the genuine primitive determinant. This is a scalar proxy, not the energy of an invented unitary or of a noisy classical primitive model. The actual univalent cap gives ∑_{p band}|β_p(a_p)|²≤C; (7) gives the same bounded ℓ² norm for the primitive proxy diagonal. Also 4N² sinh²(a_p/N)≥4a_p²≥c>0. Therefore Cauchy–Schwarz and (7) bound the total weighted first-term difference by C_w ε_N. The min factor in the second term is bounded by u1 on the active band; (8) bounds its difference per normalized p-term by C ε_N/N, summing O(N) terms gives C ε_N. Thus

 |V_{N,w}^{heat}(s) − N^-2 Σ_p w(p/N){ |\tildeβ_p(a_p)|²/[4sinh²(a_p/N)]
                       +N Σ_j min(p/N,j/N)|\tildeβ_j(a_p)|² }|
       ≤ C_{w,s0,s1} (1/log N+N^-κ).                                (9)

This is uniformly valid at every fixed positive microscopic time in the interval, without weak convergence or UI, and integrates over arbitrary mixture supported there. It is an actual direct native primitive analytic formula for the complete heated canonical energy (in particular the prescribed real squared tent in [5/4,7/4]), stronger than comparison via bounded weak laws or extracting and radial-projecting primitive zeros. Its evaluation is still precisely the unknown signed primitive interference: neither the moving first term nor the primitive survival term is claimed to equal the Haar reference. The theorem does not transfer unheated canonical J₂ or give a compact band near u=0 (denominator a_p² then vanishes).

## 4. Optional pre-heat native short-log deletion at linear clocks

The same multiplier lemma also justifies removing the literal early source trace logs *before* the heat-character pair weighting, not only after actual heat on the physical ratios. Delete m≤L=floor(c log N) from both determinant logarithms defining B_a, using their interior log power series on the shifted disk ζ± above. Multiply B_a by exp[Σ_{m≤L}(p_m(U)/m)(e^{am/N}−e^{-am/N}) z^m], an entire finite-log factor. This is the formal truncated source, not a new physical unitary. By native TRACE113 |p_m|≤C a_*^m, for bounded real or complex a the multiplier minus one has uniform sup≤ε'_N=C N^{-1+c log a_*} on |z|≤1 (choose c log a_*<1, small fixed margin) because the bracket is O(m/N). The shifted complex shape representation then gives the same moving ℓ² error O(ε'_N) by (4), and the real full coefficient TV bound by ordinary Parseval as before. Thus (9) holds with Cε'_N for this alternate truncated-source proxy. The low-log deletion is genuinely on the initial source inside the exact positive-time heated pair formula, and makes no claim that heat of a formal source is a stochastic matrix law. At fixed s canonical bands, actual native short traces are therefore not the missing contribution. The intermediate/linear-clock signed primitive source bands remain unevaluated.
