# Entropy forces directional, nonlacunary fractional Fourier mass of the actual structural displacement

**Scope.** This is an all-small-scale classical theorem for the literal fixed BGS Anosov map, exploiting the strict metric-entropy deficit already established for this map. It does not assume a uniform lower bound on individual Fourier coefficients. It strengthens the non-`H^1` obstruction and proves a power lower bound in an arbitrarily narrow *exponent* annulus, simultaneously excluding two arbitrarily chosen directional strips. It does not by itself prove a finite-dimensional collective Weyl graph gap, or the native Half, J₂, or BGS limit.

## 1. Statement

Let `F` be the literal area-preserving analytic BGS map, `L` its linear hyperbolic toral automorphism, `hF=Lh` the structural conjugacy near identity, and `H=log λ` the topological entropy. Let the nonzero real linear functional `ℓ` annihilate the stable direction of L, and put the periodic scalar displacement `u=ℓ(h-Id)` in a fixed lift. The companion rail/entropy proofs give the actual strict entropy deficit `χ_vol<H`, and the actual true stable tangent field is not constant (indeed every stable plaque is nonstraight).

Set `μ*=h^{-1}_*(Leb)`, the measure of maximal entropy, and let `χ_*` be its positive Lyapunov exponent. Then

```math
d=H/χ_*<1,\qquad δ=1-d>0.
```

For every fixed sufficiently small `κ>0` and every fixed `ε>0` with `ε<min(d/4,κδ/4)`, there are constants `c,C>0` (depending on the actual map and these exponents, not on the scale or directions) such that, for all sufficiently small `r>0` and every pair of unit directions `v,w∈S^1`,

```math
\sum_{\substack{k\in\mathbb Z^2,\ |k|\le C/r\\
 |k\cdot v|\ge r^{-1+κ},\ |k\cdot w|\ge r^{-1+κ}}}
 |\widehat u(k)|^2\ \ge c r^{1+d+3ε}.\tag{1}
```

One may therefore choose `κ,ε` arbitrarily small. In particular set `ρ=r^{1-κ}`. With normalized independent uniform `a,b∈[-ρ,ρ]`,

```math
\mathbb E_{a,b}\|\Delta_{av}\Delta_{bw}u\|_{L^2}^2
 \ge c' ρ^{α},\qquad
α=(1+d+3ε)/(1-κ)<2\tag{2}
```

once `κ,ε` are chosen sufficiently small. In fact (2) holds if the two interval radii are any numbers ≥ρ, without an upper bound, since this corollary is purely Fourier-theoretic. This is a genuine roughness gain over the smooth-H¹ scale; none of (1)–(2) is a uniform pointwise lower bound for individual simultaneous increments.

## 2. Positive directional derivative, maximal-entropy exponent, and uniform good plaques

The linear Lebesgue measure is ergodic of entropy H for L; measure conjugacy gives the same properties for μ*. Ruelle's inequality gives χ_*≥H. Equality would imply unstable absolute continuity by Ledrappier–Young's entropy-formula characterization (original paper, Annals of Mathematics 122 (1985), 509–539, https://annals.math.princeton.edu/1985/122-3/p02). In this area-preserving transitive Anosov case the following elementary uniqueness argument is enough: a generic set for μ* then has positive unstable length on a local unstable plaque; its local stable saturation has positive area by bounded-Jacobian absolute continuity. Every point on that saturation is still Birkhoff-generic for μ*. Area is ergodic, so μ*=area, contradicting H>χ_vol. Thus d<1. The classical stable absolute continuity with bounded Jacobians is used in its transverse version; see Todd Fisher and Boris Hasselblatt, *Hyperbolic Flows*, EMS 2019, Definition 8.1.18, Theorem 12.7.5 (printed pp.612–613; author's posted source https://www.ms.u-tokyo.ac.jp/publication/docs/lecturenotes16-hasselblatt.pdf#page=619). The cited theorem covers C^{1+α} partially hyperbolic diffeomorphisms and records the Abdenur–Viana argument. Only local, uniformly transverse, one-dimensional holonomies are used.

Here is a direct proof of the required conditional dimension, so no additional dimension theorem is needed. In a true product box the conjugacy sends unstable and stable plaques to linear plaques. Hence conditional μ* on a true unstable plaque, in its h-coordinate, is normalized Lebesgue in the linear unstable scalar coordinate. At μ*-typical x, consider an unstable interval of physical radius b about x, and iterate each half forward until its length first exits a fixed sufficiently small annulus. Bounded distortion on unstable leaves gives n log-scale relation `log b=-nχ_*+o(n)`; this uses the Lyapunov limit at x and uniform distortion up to first exit. The exit h-coordinate increment is bounded above and separated from zero by continuity and injectivity on compact plaques. The conjugacy scales that increment by λ^n. Therefore the conditional mass of the initial interval has logarithm `-nH+O(1)`. The two sides have the same limiting logarithmic ratio, so conditional μ* is exact-dimensional of exponent d at conditional-almost every point. Choose such a reference true unstable plaque in any prescribed smaller true product box (μ* has full support).

Fix once a global constant unit transverse direction v₀ in the near-linear unstable cone, with ℓ(v₀)>0. In local affine coordinates (x,y) with x-axis v₀, true stable leaves are uniformly Lipschitz graphs x=x(t,y), labeled by t=ℓ h. Along increasing x, t is increasing, with fixed orientation: a transverse segment crosses ordered, nonintersecting stable plaques and h preserves the near-linear orientation. Patch these local facts. The distributional periodic directional derivative measure

```math
ν=ℓ(v_0)\,dz+\partial_{v_0}u
```

is a finite **positive** measure. In such a graph box it is exactly the image of `dt dy` under `(t,y)↦(x(t,y),y)`, by one-dimensional Stieltjes change of variables along every horizontal line and Fubini. No differentiability of h transverse to leaves is asserted.

By bounded-Jacobian stable holonomy between reference true unstable plaque and horizontal transversals, the inverse maps taking a physical transverse coordinate on the reference plaque to any horizontal slice are uniformly bi-Lipschitz. Smooth transverse changes of coordinate do not change d. Choose a compact good subset E of positive transverse t-mass on the reference plaque, away from chart boundaries, such that for every center x∈E and every sufficiently small b,

```math
c b^{d+ε} \le μ^u(B_{W^u}(x,b))\le C b^{d-ε}.\tag{3}
```

This follows from the pointwise exact-dimensional limit by taking a positive-measure level set where both inequalities hold uniformly at all sufficiently small scales, then taking an inner compact subset. The masses in (3) are that of the full conditional measure μ^u, not of its restriction to E.

Let ν_g≤ν be its restriction to stable plaques from E over a fixed interior y-interval. Its mass is positive. For z∈suppν_g and b small, the above product form and Lipschitz holonomy imply

```math
ν(B(z,b))≤C b^{1+d-ε}.\tag{4}
```

Also suppν_g is coverable by O(b^{-1-d-ε}) Euclidean balls of radius b. Indeed choose a separated net in E on the reference plaque, with separations a sufficiently small fixed multiple of b. By the lower bound in (3) the corresponding disjoint balls have mass ≥c b^{d+ε}, so there are at most C b^{-d-ε} of them. Their b-neighborhoods cover E; each stable-saturated strip has width O(b) on every horizontal slice by stable holonomy, and length O(1), so it is coverable by O(b^-1) balls of radius Cb using the uniform stable graph slopes. Adjust the starting net radius by a fixed constant for balls of radius b itself.

For later use the same local box admits a stronger tube estimate. If a direction v is uniformly transverse to all stable tangents in the box, each stable plaque intersects the a-thickening of a straight segment of direction v in y-length ≤Ca. This follows by the strictly monotone signed normal projection of the stable graph onto the line perpendicular to v, whose derivative is uniformly separated from zero. If the segment and its tube lie within distance O(B) of a good point z, its transverse reference coordinates are in an interval of radius CB about E's center (use bounded stable holonomy and Lipschitz stable graphs). Consequently the ν-mass of such a tube is at most `C a B^{d-ε}`. The estimates are uniform on the chosen smaller box and fixed interior supports.

Finally, choose three fixed good boxes with stable tangent directions separated modulo π by a positive constant. They exist since the actual continuous stable tangent field is nonconstant, by the nonstraight plaque result. Shrink them so their tangent variation is small. Given any pair v,w at most one box is excluded by near tangency to v and at most one by near tangency to w. Thus at least one of the three boxes has both directions uniformly transverse, with constants independent of v,w. Use the fixed good measure ν_g from that box.

## 3. Positive smoothing and exclusion of low directional frequencies

Choose a real Schwartz function Φ≥0 on R² of integral one, strictly positive near zero, such that its Fourier transform is also nonnegative and compactly supported. For example take Φ proportional to |ψ|² with ψ the inverse Fourier transform of a nonzero even smooth nonnegative compactly supported function. Periodize at scale r: Φ_r(z)=Σ_{m∈Z²}r^{-2} Φ((z+m)/r). Its Fourier coefficients are `\widehat Φ(rk)∈[0,1]`, vanishing for |k|>C/r.

Because ν≥ν_g, positivity and the cover estimate imply

```math
B_r=\langle ν,Φ_r*ν_g\rangle
 \ge\langle ν_g,Φ_r*ν_g\rangle\ge c r^{-δ+ε},\qquad
\langleν_g,Φ_r*ν_g\rangle\le C r^{-δ-ε}.\tag{5}
```

For the lower bound, take the cover by O(r^{-1-d-ε}) balls of sufficiently small constant times r and form a disjoint measurable partition of suppν_g from this cover. The sum of squared masses of the pieces is at least c r^{1+d+ε} by Cauchy–Schwarz. Within each piece Φ_r(z−z')≥c r^-2. For the upper bound integrate convolution against z∈suppν_g, use (4) and the rapidly decaying kernel. Large-distance tails are negligible. Both lower/upper are all-small-scale estimates.

Put s=r^{1-κ}>r. Choose an even real smooth cutoff χ: R→[0,1], equal to one on [-1,1], compactly supported, and write its inverse Fourier transform as the real even Schwartz function κ₀. For a direction v, let K_{s,v} be the signed line measure of kernel s^-1 κ₀(t/s)dt on tv modulo the torus. Its Fourier multiplier is χ(s k·v).

At any z∈suppν_g with v uniformly transverse in its good box,

```math
 |(Φ_r*K_{s,v}*ν)(z)|≤C s^{-δ-ε},
 \quad
 |(Φ_r*K_{s,v}*K_{s,w}*ν)(z)|≤C s^{-δ-ε}.\tag{6}
```

The second bound holds uniformly also when v,w are parallel. Here is the full tube estimate underlying (6). Dominate the absolute kernels on R² and R by weighted dyadic ball/interval kernels: for any M, use coefficients C_M 2^{-Mj} and scales a=2^j r, b=2^l s, c=2^m s. The ball kernel a^-2 1_{|x|≤a} convolved with the v-line b^-1 1_{|t|≤b} is bounded by C/(ab) on its a-thick b-long tube if a≤b. Conditioning on the remaining w-line shift, whose magnitude is at most c, the tube is within O(a+b+c) of the original good center. Its ν-mass is at most C a (a+b+c)^{d-ε} by §2. Hence its integrated kernel is at most C (a+b+c)^{d-ε}/b. If a>b use instead the ball envelope C a^-2 in radius Ca, with ν-mass at most C a (a+b+c)^{d-ε}; the bound is C (a+b+c)^{d-ε}/a. In either case max(a,b)≥s, and a+b+c≤C s 2^{j+l+m}. Summing the dyadic weights proves C s^{d-1-ε}; in the single-line case omit c,m. These arguments apply when the relevant scales stay inside the fixed margin of the box. Otherwise at least one dyadic scale factor is ≥c₁/s, so its arbitrarily high Schwartz decay controls even the crude global convolution bound C r^-2 times the finite mass of ν and the fixed line-kernel L¹ norms. This is negligible for large fixed M since r=s^{1/(1-κ)}. Periodization does not change the local estimates and its nonlocal tails fall under the same argument. This proves (6).

In real Fourier pairing notation (sums are finite because of Φ_r), define

```math
B_{r;v,w}=
 \sum_k \widehat ν(k)\overline{\widehatν_g(k)}\,
 \widehatΦ(rk)[1-χ(s k\cdot v)][1-χ(s k\cdot w)].
```

The expression is real by conjugate symmetry. Expand the two brackets. Equations (5)–(6), integrating (6) against ν_g, give

```math
 B_{r;v,w}≥c r^{-δ+ε}-C s^{-δ-ε}
 \ge c' r^{-δ+ε},\tag{7}
```

since `s^{-δ-ε}/r^{-δ+ε}=r^{κδ-(2-κ)ε}→0`. The real nonnegative multiplier in this pairing is bounded by one and vanishes unless both directional inequalities |k·v|, |k·w|≥1/s hold. It also vanishes for |k|>C/r. Weighted Cauchy–Schwarz and the upper bound in (5) therefore show that the region D defined by those three inequalities satisfies

```math
 \sum_{k∈D}|\widehatν(k)|²
 \ge \frac{|B_{r;v,w}|²}{\langleν_g,Φ_r*ν_g\rangle}
 \ge c r^{-δ+3ε}.\tag{8}
```

For k≠0 the derivative identity is `\widehatν(k)=2π i(k·v₀)\widehat u(k)`. Thus |ν̂(k)|²≤C r^-2|û(k)|² on D. Combining with (8) proves (1).

For (2), normalized uniform averaging of |e^{2π i a k·v}−1|² over |a|≤ρ equals `2−2 sinc(2πρ k·v)` and is bounded below by an absolute positive constant for |ρ k·v|≥1. The same holds for w. Parseval and independence of a,b give (2) directly from (1). The uniform bound also holds when either radius is increased, by the same sinc estimate.

## 4. Exact limits of the result

- This excludes purely lacunary **scale and directional** mass concentration of the actual displacement: at every scale one gets genuine polynomial mass in an annulus [r^{-1+κ}, C/r] avoiding any two chosen directional low-frequency strips. The gain δ>0 can be tiny, since the kick is fixed and tiny; no uniformity as τ→0 is claimed.
- The result is compatible with anisotropic or arithmetically concentrated supports *inside* the annulus. In particular it does not imply the crucial square-graph hypothesis \sqrt N ||p||₂=o(1) from the exact finite additive Weyl rank criterion, or a full near-uniform residue probability. Directional Fourier mass and actual commutator observability must be kept separate.
- Taking ρ=N^-β with 1/2<β<1/α yields the classical averaged mixed energy ≳N^{-βα}≫N^-1 (balanced super-Planck label range in the finite graph). This is only a scale comparison, not a transfer of averaged classical energy into a positive quantum operator gap. Such transfer also needs actual additive extraction from the routed holonomies, and short-frequency aliases/quantum uncertainty must be controlled.
- The proof is a general entropy-to-fractional-annular-energy argument for surface Anosov conjugacies with the stated transverse geometry and nonconstant stable direction. It does not depend on a perturbative expansion in τ or an unverified Fourier lower asymptotic. The strictly positive derivative measure and good-conditioned dual testing are essential; an arbitrary non-H¹ function need not satisfy this annular estimate.
