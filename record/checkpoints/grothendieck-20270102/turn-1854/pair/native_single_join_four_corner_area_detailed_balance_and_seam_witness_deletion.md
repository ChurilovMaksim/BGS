# Actual single-switch split/join four-corner area detailed balance and direct seam-witness deletion

**Native scope.** Keep true oriented physical Anosov map F, odd zero-twist literal W6 rooted coefficient β_{N,m}, corrected ordinary root convention and exact scalar identification fdcc6316/e237bacb. Take primitive source clocks AN≤m,n≤BN with fixed A>0,B<∞, and M=m+n. Use one fixed small lifted product chart (unstable u,stable s) of TRACE599. For x=(u_1,s_1), y=(u_2,s_2) in this chart define the two true bracket corners R=(u_2,s_1), S=(u_1,s_2), and the ordered pair involution T(x,y)=(R,S). Choose a fixed-shape real nonnegative smooth physical bump w_N≤1 supported inside the chart in a ball of radius δ_N≤D_0 sufficiently small, with fixed Hölder norms polynomial in N (a fixed radius or admitted slowly shrinking δ_N works). Put the **natural symmetric four-corner aperture**

    W_N(x,y)=w_N(x)w_N(y)w_N(R)w_N(S).

Given independently rooted primitive x of period m and y of period n with W_N≠0, form the single forward two-port swap pseudo-orbit (one full x loop followed by one full y loop), and its unique actual periodic shadow z_* of period M (a primitive period M except on the negligible exceptional family proved below). For each source rooted pair admit all M root choices z on this joined orbit. Define the actual selected rooted triple sum

    T_{m,n}(W_N)=Σ_{x,y primitive distinct, joined orbit primitive}
          Σ_{z on joined orbit} W_N(x,y) β_m(x) β_n(y) overline{β_M(z)}.

Every indicated pair of source roots fixes exactly one joined geometric orbit; the M root choices are genuine. This is a subset of the full rooted cubic library with the stated symmetric weight, not a division by unknown geometric encounter multiplicities. We prove

    |Im T_{m,n}(W_N)| ≤ C δ_N² + O_D(N^-D)                 (1)

uniformly proportional clocks, for any fixed D. In particular this contribution to the usual N^-3 normalized fixed proportionally clocked radial imaginary cubic is negligible. The main new ingredient is an **exact continuous signed involution** with half-density Jacobian balance; it does not rely on an antiunitary symmetry of the literal F. No full triple coverage or arbitrary history-weight cancellation is claimed.

For the actual all-distinct sparse contact localization of Cross0603e09d, the even narrower subset in which the matched common witness is exactly a direct single-switch seam, with the third root one of its two seam-root positions, is absolutely negligible after the same canonical N^-3 cubic normalization. This holds even with the literal earlier no-contact chronological product in that theorem and no symmetry of that product. This latter statement helps identify which direct contact terms cannot carry the full leading signed cubic; it does not claim that generic contact triples satisfy a direct join relation.

## 1. Exact local four-corner change of variables, phase and Jacobian

Let ρ(u,s)>0 be the genuine physical area density in the fixed product chart (C^α for α>0, uniformly bounded above/below). The map T interchanges the unstable labels of the two points, fixes the two stable labels, is an involution, and preserves the chart-pair domain. The absolute Jacobian with respect to the product **physical area** is exactly

    J_T(x,y)=ρ(R)ρ(S)/(ρ(x)ρ(y)).                             (2)

There is no sign choice involved in this positive Jacobian. W_N is invariant under T exactly. The ordinary four-corner unstable recurrence of TRACE599 Eq.(7) gives exp D_φ(x,y)=ρ(x)ρ(y)/[ρ(R)ρ(S)], with D_f defined as the absolutely convergent two-sided difference of f at the corner trajectories versus the original trajectories. That formula is written in a chart normalized at one corner; the cross-ratio of densities is unchanged under arbitrary separated reparametrization of u and s, since all four derivative factors cancel. It therefore applies in this one fixed product chart used for integrating the pair. In particular exp(−D_φ)=J_T.

Let j(x,y) be the true oriented physical area of the leaf rectangle, in the same orientation as TRACE599 Eq.(6), positive/negative depending on both relative sides. The boundary x→R→y→S→x reverses orientation under changing the original pair to (R,S). Thus j(T(x,y))=−j(x,y). For any fixed Hölder f, the exact difference sum satisfies D_f(T(x,y))=−D_f(x,y), because the opposite corners of R,S are x,y (possibly reordered, which does not affect the sums).

As in the actual ladder proof Half800f7fd5 §3, the genuine corrected vertical feedback is the sum of a fixed Hölder base potential b_* along the actual periodic orbit, purely imaginary on the real slice, using its attracting invariant section and uniform .2 vertical contraction. Define the actual isolated switch ratio

    r_N(x,y)=exp(−2π i N j(x,y)−D_φ(x,y)/2+D_{b_*}(x,y)/N).

The underlying prequantum sign is that of the maintained ordinary root convention; its global conjugation would simply conjugate every displayed phase. Equations (2) and the exact four-corner sign relations give

    |r_N|²=J_T,   r_N∘T=r_N^-1,
    J_T (r_N∘T)=overline{r_N}.                             (3)

Hence for every nonnegative integrable real T-invariant W on the chart-pair domain,

    ∫ W r_N dm_0(x)dm_0(y)
       =∫ (W∘T)(r_N∘T) J_T dm_0(x)dm_0(y)
       = overline{∫ W r_N dm_0(x)dm_0(y)}.                 (4)

This is exact at every N, even if the area phase is highly oscillatory. It uses both the action reversal and the **square-root Jacobian amplitude**; retaining only phase reversal with an arbitrary weight would not prove it. In particular the imaginary integral is identically zero, not merely stationary-phase-small. The zero-side sets are harmless by continuous extension.

## 2. Genuine single-switch joins, positive exceptional mass estimate

For close x,y in the chart, concatenate their entire true cycles in the indicated order, changing the two terminal connections in opposite directions. The maintained near-bare Green fixed-point argument (TRACE599 §5, TRACE916, and the geometric part of Half800f7fd5 §3) applies to these two directed source segments of lengths m,n: there is a unique actual period-M orbit within O(dist(x,y)) at all dates of this pseudo-orbit. For sufficiently small fixed D_0 this uniqueness holds for the whole matching chronology with the specified coherent deck lifts, not just a starting-point neighborhood (strict contraction of the cyclic Green inverse against the literal nonlinear remainder). It can be rooted at either of the two seam positions; all M roots of its geometric orbit are admitted in the definition of T_{m,n} when it is primitive.

The isolated seam comparison is the same actual two-port switch proof as Half800f7fd5 §3, geometrically valid also for just one paired seam. The two surrounding reference loops have length at least AN, so the two-sided shadow tracking makes the seam corners agree exponentially with R,S on disjoint collars of length L≍min(m,n); the complement is exponentially close to the old source tracks. Transporting true stable/unstable connectors under the connection, nonswitch contributions cancel exactly, leaving the true paired rectangle with error O(N exp(−cN)) in scaled phase (the fixed step scalar and deck circulation cancel because total length M is unchanged). The scalar sums of φ and b_* have errors O(M exp(−cN)) by fixed Hölder continuation and geometric tails, and finite 1−Λ^-1 factors are exponentially negligible. Thus the corrected ordinary coefficients satisfy

    c_M(z_*)=c_m(x)c_n(y) r_N(x,y)(1+O(e^{-c'N}))

uniformly on the chart. This is the k=1 geometric case of the actual relative product comparison, **not** the k≥2 ladder edge algebra (which is unnecessary here). The literal W6/c ratio e237 is uniformly 1+O(N^-1) on all three proportional clocks (M may be up to 2BN, still fixed band; the same m/N² bound applies). Hence

    β_M(z_*)=β_m(x)β_n(y) r_N(x,y)(1+O(N^-1)).              (5)

The corrected phase orientation follows from TRACE599's true prequantum action and the identified same common scalar, not a square-root modulus comparison. The magnitude ratio is bounded above/below uniformly, since J_T and its inverse are bounded and b_* imaginary. In particular all these relative comparisons can be summed against positive squared source weights rather than exponential unsigned half-density mass.

It remains to exclude nonprimitive sources, equal primitive orbits, and an imprimitive joined shadow. Nonprimitive source squared mass at proportional clock m is exponentially small: repeats of period d≤m/2 have |β_m|² at most C |β_d|² × exp(−c(m−d)) by unstable multiplier and the uniform stability comparison; sum over divisors and the corresponding positive fixed-period mass, retaining short periods with their fixed comparables. Similarly, if m=n the equal geometric primitive source product mass is exponentially small by max squared amplitude and at most m cyclic copies; unequal primitive clocks cannot share the same orbit.

For imprimitive join z_* of proper period p≤M/2, choose a multiple t of p in [M/4,M/2] (take p itself if p≥M/4, else ceil(M/(4p))p). Its true positions at dates i,i+t are equal. The reference pseudo-orbit partitions the cyclic M-clock into consecutive x and y blocks of lengths m,n. Their cross-overlap under this shift has cardinality min(t,M−t,m,n)≥c_{A,B}N, and is a union of at most two intervals. On a consecutive subinterval of length c' N the reference positions belong to different sources and are within O(D_0) of each other by the shadow bound. Choose D_0 small enough to put twice this error inside one fixed small Bowen radius. Hence x,y have a common forward track of length L_B=ceil(C_B logN), at some independent dates on the two true source cycles.

The positive independent source squared measure of pairs with any such track is O_D(N^-D). Indeed for each fixed source point x and fixed date pair (cyclically reroot both sources in the positive measure), the area of y following x within that small Bowen radius for L dates is ≤C exp(−cL), by the uniform local stable/unstable volume bound: the unstable width must be O(λ_*^-L) by expansion on the true local product chart (equivalently the fixed Gibbs Bowen upper bound for area), and the stable width is bounded. A smooth product of L physical bump cutoffs equal to one on the smaller Bowen track, supported within a slightly larger small Bowen radius, has Hölder norm ≤C L e^{C L}, uniformly x. Ordinary norm-uniform positive periodic equidistribution for the y source at n∼N then gives the same exp(−cL) bound plus exp(−c'n+CL) error. Integrate the bounded positive source x measure and union over at most mn date pairs; choose C_B sufficiently large for the asserted prescribed polynomial accuracy. This estimate uses no independence of actual visits along a cycle. Therefore imprimitive joins have arbitrarily small positive cut-pair mass. Distinct from the source cycles is automatic for a joined primitive orbit of length M>m,n. These removals are estimates in the positive squared source weights, not a claim that arbitrary signed cubic coincidences can be dropped absolutely.

## 3. Actual signed single-join sum via positive periodic equidistribution

Apply (5) with exact cyclic invariance at all M z rootings:

    T_{m,n}(W_N)= M Σ_{x,y admitted} W_N(x,y)|β_m(x)|² |β_n(y)|² overline{r_N(x,y)}
                   +O(M/N · Σ_{x,y admitted}W_N |β_m(x)|²|β_n(y)|²).

The W6 squared weights on proportional clocks equal the positive ordinary stability weights with relative O(N^-1), and the latter have exponentially accurate norm-uniform periodic equidistribution to normalized physical area. The product test W_N r_N has a polynomial Hölder bound: local chart and bracket Hölder regularity, phase j Hölder and coefficient N only polynomial; D_f sums for fixed Hölder f have fixed Hölder regularity by splitting the series at O(log(1/distance)), estimating earlier terms by physical Lipschitz growth and later terms by geometric tracking. The cutoff's prescribed fixed-profile derivatives at radius δ_N are polynomial, and support stays in the chart interior. Sequential use of the positive periodic transfer on x and y therefore gives the corresponding area×area integral with exponential error on proportional clocks. The removed exceptional pair mass above contributes O_D(N^-D) after multiplying M, decreasing the chosen exponent in the positive estimate as needed.

The support lies in a fixed small relative tube of width O(δ_N) (indeed both roots in a common δ_N ball), so its positive product area is O(δ_N²); the same estimate holds in positive periodic weights using a smooth majorant. This deliberately loose form suffices. Thus the O(N^-1) relative literal coefficient and weight errors cost O(δ_N²) after multiplying M. Taking imaginary parts and applying the exact area identity (4) proves (1). In particular all fixed (m,n) proportional radial factors e^-2sM/N are constant on the term, and N^-3 summed imaginary contribution over O(N²) such clocks is O(δ_N²/N)+o(1). This is a genuine signed cancellation before any phase randomization; the real part is not evaluated here.

## 4. Direct seam-rooted subfamily in the complete Cross sparse-witness formula

Cross0603e09d's full distinct primitive localization reroots each matched common witness at the three labeled shores' date zero. In each witness term the remaining prior no-contact weights lie in [0,1]. Define the direct seam-rooted **subset of that term** by requiring that the joined primitive third orbit is precisely the single forward join shadow of the two rooted source cuts at their witness locations, and that its third witness root is one of the two seam-root positions of that join. This is an actual checkable rooted triple property, not merely closeness of the three base points. Given the first two rooted cuts, at most two third root labels qualify by the unique true shadow. Imprimitive joins, if any, are excluded by the original condition. Its magnitude is bounded by the bounded ratio in (5) times |β_m(x)|² |β_n(y)|² and the bounded literal weights. The exact common contact witness forces relative source distance O(δ_N) (the admitted tiny hard-tail deletion occurs after the analytic reduction in Cross0603), whose positive squared pair mass is O(δ_N²) via positive periodic equidist and smooth relative envelope. Thus this selected seam-rooted subset costs O(δ_N²) absolutely **per witness term per (m,n)**. Uniform relative-date averages preserve the bound even though the no-contact factors may depend on the complete three chronologies; no attempt is made to reroot an arbitrary signed weight again. There are k=polylog N witnesses, O(N²) clock pairs, and N^-3 cubic normalization. Therefore the selected total is O(k δ_N²/N)=o(1), with the original literal signs and bounded common-origin/radial factors.

This last conclusion must not be extended to a third orbit which happens to be a direct join at **some other** pair of cut dates, or allows arbitrary witnesses on that orbit: those counts can be macroscopic. Likewise (1) does not transfer to the earlier no-contact products in general, because they need not be invariant under T on the switched cycles. The complete sparse localization controls only a common contact, not common long tracks. The leading cubic orientation, the generic distinct triples and the native scalar J2 remain open; the present work identifies and controls an exact rooted-cut sector and an exact local area detailed-balance mechanism useful for subsequent switch-invariant decompositions.
