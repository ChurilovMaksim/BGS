# Certified nonrail folds/cusps for the literal mixed kick phase

**BGS-TRACE-1032.**

On the literal fixed kick τ=10^-80, let S be the **mixed position/input-momentum** action in radians, Θ(q,p)=qp+S(q,p)/(2π), as in the actual native plane-wave construction. Use θ=2πq, φ=2πp−α_0, F=100 S/τ. The exact classification below is for the gradient map of F off its vertical rails. It does NOT claim a uniform half-density or operator estimate all the way to a removed rail. It does prove **exactly 28 nonrail cusps**, with all actual cusp image rectangles separated by >1/20 in ℓ∞ for ∇_(θ,φ)F, hence by >π τ/1000 for ∇_(q,p)S. This separation is a geometric input for a mixed nuclear chart argument, not itself a nuclear bound.

## 1. Normalization through the degenerate rails

Put v(θ)=sin4θ−sin3θ=2 cos(7θ/2)sin(θ/2). The vertical harmonic coefficient 100a=(1+cos7θ)(1−cosθ)=v² exactly. The scaled q-only part is
 V=10 cosθ−5 cos6θ+90 cos7θ−5 cos8θ+sinθ+sin2θ/2+sin5θ/4+sin6θ/2−sin8θ/2−sin9θ/4.
Write F=V+v² b, b=cosφ+E. The exact mixed graph leaves each rail v=0 vertical and restricts there to p↦p+τ g_q/(2π). Both g and g_q are constant in p on each rail; the mixed eikonal and graph derivatives give S=τg and S_q=τg_q there. The same identities extend analytically in p, so F−100g is divisible by v² holomorphically on the strip. All roots of v in this strip are real and simple (the cosine and sine factor zeros are disjoint).

The fixed analytic mixed graph estimate in [principal caustic packet proof](native_principal_caustic_packet_c4_reduction.md) gives ||S−τg||≤5·10³τ² on |Im q,p|≤.007. Thus ||F−100g||≤5·10⁵τ on |Im θ,φ|≤.02. On horizontal θ boundary Im θ=±.02, |v²| ≥ 4 sinh²(7·.02/2)sinh²(.02/2) ≥ (49/4)(.02)^4 =1.96·10^-6, independent of Re θ. At each complex φ in that strip, apply periodic maximum modulus in θ to the analytic quotient. Then ||E||≤3·10¹¹τ, and Cauchy on the real polydiscs of radius .01 gives ||E||_{C⁴}<10²¹τ=10^-59. Derivative order means total order, and all subsequent transfer is in these θ,φ coordinates.

Let H=F_θθ, u=2v' b_φ+v b_θφ, w=v b_φφ,
 j=b_φφ H−u², k=(w,-u), l=(-vu,H).
For v≠0 the determinant of Hess F is v²j. The physical adjugate kernel vectors are v k and l. At j=0, KJ=v³ k·∇j for K=v k and J=det Hess F; at j=k·∇j=0 the second kernel derivative is K²J=v⁴(k·∇)² j. The alternative fold test L J=v² l·∇j at j=0. Thus normalized tests are valid on the entire nonrail domain even arbitrarily close to rails. At a critical point a nonzero fold/cusp test forces rank one, since a zero Hessian gives both kernel vectors zero. For rank one, j=0 and either first kernel derivative nonzero is a fold. If both first derivatives vanish, ∇j≠0 and a nonzero second kernel derivative give a Whitney cusp. In coordinates (regular output, transverse input), this is exactly v_z=v_zz=0, v_zzz and v_{zy_1} nonzero for the second output v(y_1,z). No chart-scale estimate across physical v=0 is claimed.

All normalized tests move by <10^-38, with enough slack for the 10^-18 pads in the Newton replay. To verify directly: ||v||_{C⁴}<400, ||v²||_{C⁴}<3·10⁶, ||V||_{C⁴}<3·10⁵. The product norms give ||H||_{C²}<10⁸, ||u||_{C²}<10⁴, ||w||_{C²}<10⁴, ||j||_{C²}<2·10⁹. With D=||E||_{C⁴}, differences for these four quantities are bounded respectively by 5·10⁷ D, 5·10³ D, 2·10³ D, 2·10⁹ D (the last concerns j; bounds for u,w are separate). k has C¹ difference ≤5·10³D, l C⁰ difference ≤5·10⁷D. Differentiate the two-factor formulas: difference of k·∇j and its first derivatives ≤10¹⁵D, of (k·∇)²j ≤10¹⁹D, of l·∇j ≤10¹⁸D. Converting first derivatives to (t,c) near the candidate boxes costs ≤2 in each coordinate: dθ/dt=2/(1+t²), and |dφ/dc|=1/√(1−c²)<2. Gradient image differences are bounded by 10⁷D. These bounds follow by termwise product rule, e.g. (k·∇)²j is eight terms k_i k_l j_{il} or k_i(∂_i k_l)j_l. In particular any rounding pad 10^-18 is many orders larger than the needed phase perturbation.

## 2. Exact interval cover, Newton existence/uniqueness, images

At E=0 use c=cosφ. Then
 j=−c V″+(2v′²−2v v″)c²−4v′²,
 k·∇=−v c ∂θ−2v′(1−c²)∂c,
 l·∇j=sinφ [2v v′ j_θ−H j_c].
The two charts θ=2 atan(t) and θ=π+2 atan(t), each |t|≤1, cover the torus. The trig coordinates at the midpoint are rational (sinθ,cosθ from t, with common negation in chart π), then higher harmonics by complex multiplication. If I=[t_-,t_+], angular distance to its midpoint θ is ≤t_+−t_−=r. For a trig polynomial f, enclosure of f^(k) uses its exact midpoint value plus symmetric radius |f^(k+1)(mid)| r + (r²/2) ∑_n (|a_n|+|b_n|) n^(k+2). All intervals in the Python replay below are **exact fractions**, so no floating roundoff is relied on (floats are only used in printed diagnostics). Algebraic interval bounds extend these 1D f enclosures across c cells.

The first cover uses four tests with threshold 10^-8: j excludes zero; k·∇j excludes zero; alternative fold bracket excludes zero and 1−c²>threshold; or (k·∇)²j excludes zero and either |j_θ|>threshold or both |j_c| and 1−c²>threshold. When using the factors sinφ the physical normalized margin is at least 10^-12. Both charts close with respective box counts 125/71/35/65 at max split depth 20, and 115/77/19/47 at max depth 13. Therefore perturbation to actual normalized F retains at least one valid test everywhere in the closed charts.

A second cover isolates the joint zeros j=k·∇j=l·∇j=0 by excluding boxes with either of the first two magnitudes >10^-18, or the alternative bracket magnitude and 1−c² each >10^-18 (physical alternative margin >10^-27). The absolute perturbation from §1 is below either threshold. Subdivide until both t,c widths are ≤2^-24; the 53 and 26 surviving boxes in the two charts are grouped into 8 and 6 rectangular containers. The grouping only enlarges boxes, never deletes candidates. Enlarge each container coordinate-wise by taking its midpoint and radius max(4 original widths, 2^-23 in t or 2^-21 in c). These rectangles lie strictly inside charts and |c|<.3.

On each of the 14 enlarged rectangles take the exact rational inverse B^-1 of the unperturbed derivative of (j,k·∇j) at its center in (t,c). The two lift branches φ=±arccos c both use that same unperturbed matrix, with the actual errors padded by ±10^-18. The box-weighted ∞ norm of I−B^-1 Jacobian is <.001271 and the relative center displacement <.05484 (script asserts <1/4 and <1/2 by exact rational arithmetic). Thus for either sign the actual map X↦X−B^-1(j,k·∇j) maps the closed box strictly into itself and is a contraction. This proves one and only one actual zero per sign per box. All boxes lie off the rails, certified by |F_φ|>.025 there. The exact c-box assertion 1/100<|c|<1/3 and tiny E imply b_{φφ}≠0, so k≠0 there. At each such zero both first kernel derivatives vanish by rank-one collinearity, and the first cover supplies the cusp test. No others are permitted by exhaustive exclusion. To enclose images use F_θ=V′+2vv′c, F_φ=∓v²√(1−c²) with ±10^-18 perturbation. Square roots are enclosed by integer sqrt after scaling by 2^70. All 28 image rectangles pass exact pairwise ℓ∞ lower gap >1/20 (diagnostic minimum .05017396469).

## 3. Combined standalone exact replay

Run as Python 3, no dependencies beyond standard library. The repository and physical input files are not changed by this replay.

The exact replay is [`native_mixed_fold_cusp_interval_exact.py`](../../computations/verification/native_mixed_fold_cusp_interval_exact.py). It uses only rational arithmetic for all interval tests and Newton bounds; diagnostic decimals are not used in assertions.
