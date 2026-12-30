# Exact direct fractional-leaf seam telescope for actual corrected periodic trajectories, with cyclic alignment boundary and determinant scope

## Scope

Use the literal F=C_τ L, τ=10^-80 and the corrected prequantum orbit coefficients of TRACE765 (`physical_native_corrected_prequantum_bridge.md`, §A), in the source's physical ordinary phase convention. These coefficients are the actual corrected trace representation, **not** an identification of individual literal W6 raw coefficients. TRACE765 gives a complete unmarked spectral/energy comparison; using the identity below on a selected corrected pair family does not independently identify that same family in the raw W6 coefficient partition. We establish an exact relative weight formula for any GIVEN synchronization of close actual periodic trajectories, with no minimum link duration, no long-shadow approximation and no upper bound on the number of cuts. We also identify the exact signed alignment telescope and its maximal cyclic-invariant scope. No exhaustive synchronization classification for dense W6, no unmarked determinant cancellation, no J₂ value is asserted.

## 1. Actual scalar and line leaf transports

Let φ(x)=log λ_x^u be the real Hölder unstable expansion potential in the oriented normalized physical frame; exp(S_m φ(x))=Λ_m(x)>1 for a period-m point. The corrected scalar feedback has the exact Hölder imaginary base observable b_∞ of `native_growing_short_primitive_insertion_library_shore.md` §1: the contracting vertical graph section is the unique cyclic section at every periodic orbit, hence B_{m,x}=Σ_{t=0}^{m−1}b_∞(F^t x) EXACTLY. Use

 f_N(x)=−φ(x)/2+b_∞(x)/N,   c_N(x)=exp f_N(x).

Let L_N be the actual prequantum Hermitian line bundle at level N with connection of TRACE765 §B, and A_N(x):L_{N,x}→L_{N,Fx} its connection-preserving unitary lift (the calibrated scalar per step is retained). Put M_N(x)=c_N(x)A_N(x), a nonzero complex line map. The ordered period product M_N^{(m)}(x) acts on its one-dimensional fibre by scalar

 m_N(x)=a_{m,x}(N) exp(B_{m,x}/N) Λ_m(x)^(-1/2).

The corrected coefficient in TRACE765 is therefore

 P_{N,m}(x)=m_N(x)/(1−Λ_m(x)^(-1)).                                  (1)

Indeed area preservation and positive hyperbolic multipliers yield sqrt(|det(I−DF^m)|)=sqrt(Λ_m)(1−Λ_m^-1). The denominator in (1) is kept exactly throughout; no per-root error is multiplied by an exponential raw mass.

For x,y on the same local stable leaf define the scalar holonomy

 h_s(x,y)=exp Σ_{t≥0}(f_N(F^t x)−f_N(F^t y)),

and for them on the same local unstable leaf define

 h_u(x,y)=exp Σ_{t<0}(f_N(F^t y)−f_N(F^t x)).

These are absolutely convergent real/imaginary exponent sums because f_N is uniformly Hölder for the fixed positive N family and the corresponding leaf distances contract exponentially in the indicated time direction. The same definitions extend along finite global leaf arcs (the initial finitely many dates cost no convergence issue). Reindexing each convergent sum gives, for i=s,u,

 h_i(Fx,Fy)c_N(x)=c_N(y)h_i(x,y).                                     (2)

Let PT_i(x,y) denote exact prequantum parallel transport along the oriented stable or unstable arc. Since the lift A_N preserves the connection, F maps each leaf and its arc to the corresponding arc and

 PT_i(Fx,Fy) A_N(x)=A_N(y) PT_i(x,y).

These identities use actual line maps, not a phase gauge on two different fibres. Set H_i=h_i PT_i. Equation (2) then becomes H_i(Fx,Fy) M_N(x)=M_N(y)H_i(x,y). Same-leaf concatenation is exact for each factor. If x,y are sufficiently close, let b(x,y)=W^u_loc(x)∩W^s_loc(y), and define

 H(x,y)=H_s(b(x,y),y) H_u(x,b(x,y)):L_{N,x}→L_{N,y}.                 (3)

Use a common fixed small product-chart radius with unique nearby bracket. There is a uniform smaller δ>0 so that for any x,y with d(x,y)<δ and d(Fx,Fy)<δ, the point F b(x,y) is the local bracket b(Fx,Fy). To justify this, local transversality and the fixed product-chart bounds give bracket leaf arc lengths tending uniformly to zero as d(x,y)→0. Their images under the fixed Lipschitz F still lie inside the endpoint plaque radii on choosing δ small. Thus F b lies in the unique local unstable/stable intersection at Fx,Fy. This applies also at chart overlaps; no smooth transverse differentiation is needed. By the exact two leaf covariances,

 H(Fx,Fy) M_N(x)=M_N(y) H(x,y).                                     (4)

If a pair of finite tracks stays within that δ at every date including both endpoints t=0,...,ℓ, iterate (4) to obtain the exact finite-link identity

 M_N^{(ℓ)}(y) H(x,y)=H(F^ℓ x,F^ℓ y) M_N^{(ℓ)}(x).                   (5)

For a length-one link it suffices to require the initial pair at distance <δ/Lip(F) (decrease this threshold if necessary); the endpoint condition is then automatic. In particular (5) does not rely on the middle of any long track or on a separate isolated source loop. The endpoints can be different actual points, not exact common Bloch-center lifts. Replacing the leaf transport by an ordinary flat rectangular Weyl would not give (5) for the actual nonlinear classical map.

## 2. Exact direct synchronization of actual orbits

Let X,Y be any two actual primitive m-periodic geometric orbits, each cut at k distinct dates, and choose a bijective labeling of their cut arrays x_i and y_i, i=1,...,k, such that the two chronological successor permutations are σ,τ (k-cycles). Suppose the positive integer link duration ℓ_i is the same on both shores with Σ_iℓ_i=m,

 F^{ℓ_i}x_i=x_{σ(i)},   F^{ℓ_i}y_i=y_{τ(i)},

and the two trajectories from x_i,y_i stay within δ for every t=0,...,ℓ_i. No assumption of equal durations across different i is made. Apply (5) to each i. In arbitrary chosen unit line gauges at the cut vertices, multiplication of its scalar identities telescopes along both actual full cycles, giving exactly

 m_N(Y)/m_N(X)=∏_i H(x_{σ(i)},y_{τ(i)}) / ∏_i H(x_i,y_i).              (6)

The right side in gauges denotes the product of those scalar transports. Intrinsically reindex by j=σ(i), π=τσ^-1: on each cycle of π compose H(x_j,y_{π(j)}) followed by H(x_{π(j)},y_{π(j)})^-1, forming a closed line endomorphism around the cycle. The product of its scalars over the cycles is exactly (6), and independent of all choices of endpoint gauges. Thus the original prequantum deck phase is never lost even when a closed seam polygon is noncontractible. The scalar c_N factors encode all exact feedback and unstable expansion differences.

By (1) the exact corrected paired coefficient is

 overline(P_{N,m}(X))P_{N,m}(Y)
 = |P_{N,m}(X)|² (1−Λ_m(X)^(-1))/(1−Λ_m(Y)^(-1)) · [right side of (6)]. (7)

This includes the actual primitive denominator. The identity also holds for a fixed-period root pair with repetitions if all labels/shores/durations are retained as given; it does not identify a primitive-counting quotient for a repeated representation. For k=m and ℓ_i=1, every given bijection of all actual positions within δ/Lip(F) satisfies the link assumptions. Thus the identity genuinely reaches arbitrarily dense near-bijections when they exist. Neither their existence for a significant portion of all orbit pairs, nor a once-counted canonical choice among multiple bijections, is established by (7).

## 3. Exact common-chart kernel and the missing normalization in dense sums

In one common physical product chart Ψ(u,s) with horizontal unstable and vertical stable coordinate, area q(u,s)du∧ds, put

 Q(u,s)=∫_0^u∫_0^s q(v,t)dt dv.

The physical normalized frame has coefficients A(u,s), B(u,s)>0 with q=AB, as in TRACE1486 §2. For every Hölder f let

 U_f(u,s)=Σ_{t<0}[f(F^tΨ(u,s))−f(F^tΨ(0,s))],
 S_f(u,s)=Σ_{t≥0}[f(F^tΨ(u,s))−f(F^tΨ(u,0))],   T_f=U_f+S_f.

For x=(u_x,s_x), y=(u_y,s_y) the bracket b=(u_y,s_x) shows by direct subtraction of the convergent sums that log(h_s(b,y)h_u(x,b)) is exactly

 T_{f_N}(u_y,s_x)−U_{f_N}(u_x,s_x)−S_{f_N}(u_y,s_y).                 (8)

In the line gauge with connection form 2π iN(∫_0^u q(v,s)dv) ds, the prequantum holonomy from x to y along the bracket path is exp[−2π iN(Q(u_y,s_y)−Q(u_y,s_x))]. This uses the TRACE765 curvature 2π iN dq∧dp and parallel transport with negative connection sign. The difference from the original local connection is an exact gauge differential on the simply connected chart; endpoint phases cancel in (6). Stokes with continuous curvature and piecewise C¹ paths is sufficient. If the opposite consistent convention is chosen all connector phases conjugate together.

Because (6) compares two bijections of the SAME x/y endpoint multisets, the pure x/y terms of (8) and the prequantum Q(u_y,s_y) terms cancel exactly. TRACE1486 §2 equation (1), e^{T_φ}=A(u,0)B(0,s)/q(u,s), gives the real amplitude reduction; the pure u and s factors likewise cancel. Consequently whenever all endpoint/connector paths of each seam cycle lie in one common product chart with chosen anchor, the exact seam ratio for that cycle uses the very same local kernel

 K_N(u,s)=sqrt(q(u,s)) exp[T_{b∞}(u,s)/N] exp[+2π iN Q(u,s)],

with sign fixed above. For the entire matching difference in one chart the right side of (6) is exactly

 ∏_j K_N(u_{y_{π(j)}},s_{x_j}) / K_N(u_{y_j},s_{x_j})
 =∏_j K_N(u_{y_{π(j)}},s_{x_j}) overline(K_N(u_{y_j},s_{x_j}))/q(u_{y_j},s_{x_j}).  (9)

Here |K_N|²=q since b∞ is imaginary. For cycles in different charts apply (9) on each chart-local cycle; for a nonlocal cycle retain the exact transports (6). Formula (9) is a direct synchronized ACTUAL-pair formula, not an approximation by independent periodic sources with long flights. It exhibits the exact missing amplitude normalization in using the previously audited oscillatory kernel estimates of TRACE1486 for these dense actual paired arrays: those estimates integrate a PRODUCT physical-area density, which cancels the denominators q in the independent-source construction. In (7),(9), x and y are dependent periodic points, with actual weight |P_X|² and a matching constraint; no independent source coordinate measure cancelling each q is supplied. Therefore an operator norm bound on K_N alone cannot be inserted as a bound for the full dependent pair sum.

## 4. Maximal exact cyclic synchronization families and their signed boundary

For k=m let c=(1 2 ... m) denote simultaneous time successors on the full ordered arrays. For a fixed actual primitive pair, take any set P of bijections σ of source dates to target dates for which every matching edge is within the fixed small threshold δ (choose an even smaller threshold if needed in (4)). In unit line gauges set W(σ)=∏_i H(x_i,y_{σ(i)}). Define successor shift Sσ=c σ c^-1. If σ and Sσ both belong to P, (4) at each matched pair gives exactly

 W(Sσ)=(m_N(Y)/m_N(X)) W(σ).                                       (10)

The sign of σ is unchanged by conjugation by c. On the finite directed alignment graph with edge σ→Sσ whenever both are in P, each vertex has in/out degree at most one. Every component is a directed path (including isolated vertices) or cycle. Thus the EXACT augmented signed slide sum on each component is

 Σ_{internal edges σ→Sσ} sgn(σ) [W(Sσ)−W(σ)]
 = sgn(σ_start)[W(σ_end)−W(σ_start)] on a path, and zero on cycles.    (11)

For close pairs the scalar holonomy modulus is exp(O(δ^α)) per edge by the convergence estimates of §1, and unit line transport has modulus one. Hence each path's absolute boundary is at most 2 exp(Cmδ^α), with α a fixed positive Hölder exponent. For a path of L internal slides, the normalized average of its signed differences is bounded by the same quantity divided by L. This is an exact controlled signed COboundary in the augmented alignment calculus; it is NOT the original unmarked pair energy or a deletion of all alignments.

Moreover a cyclic component in P forces the two geometric orbits to be the same: its length divides m because S^m=Id; hence S^jσ belongs to P for every integer j. For any i, the matched points x_i,y_{σ(i)} then remain within δ at every signed date. Choose δ below expansivity for the actual F. This forces equality of these points, so the two primitive geometric orbits agree. Conversely the chronological equality matching of the same orbit gives such an invariant singleton. Thus for genuinely different primitive orbits EVERY exact close-alignment slide component has a boundary, and a nonempty S-invariant family of close matchings is impossible. This classifies the scope of exact cyclic cancellation, not its approximate near-orbit analogues.

## 5. Determinant scope and a once-counted obstruction at fixed actual endpoint arrays

In fixed gauges for the two actual orbits, let m_{ij} be any fixed complex mask supported on pairs for which the one-step H covariance is valid. Write R_{ij}=H(x_{i+1},y_{j+1})/H(x_i,y_j) there. Equation (4) says R_{ij}=A_j^Y/A_i^X with A_j^Y,A_i^X the corresponding nonzero scalar one-step factors M_N in those gauges. Consequently

 det(m_{ij}R_{ij})=(m_N(Y)/m_N(X))det(m_{ij}),
 perm(m_{ij}R_{ij})=(m_N(Y)/m_N(X))perm(m_{ij}).                      (12)

This is exact for every mask, including zero entries, by row/column scaling or the permutation expansion. Thus an alternating sum over alignments of one ACTUAL pair merely multiplies its relative weight by det(m), whereas positive matching sum multiplies it by perm(m). No unmarked count-once factor arises. For example a 2×2 all-ones admissibility block has two allowed bijections, determinant zero and permanent two. Dividing by the signed normalizer would fail on that block, while positive normalization removes the alternating signs. This finite algebra example is only a counterexample to a proposed general normalization rule, not a new native spectral counterexample.

A different proposed determinant over all chronological target successor choices at FIXED distinct actual target endpoints and all positive link lengths summing m also has no nontrivial permutations: on one primitive period-m orbit, once the k distinct cut times are fixed, a k-cycle of positive links satisfying F^{ℓ_i} y_i=y_{τ(i)} and Σℓ_i=m must visit those times in their chronological order. Indeed starting at a fixed cut, the cumulative link times strictly increase from 0 to m; the intermediate values are exactly the distinct cyclic time offsets of the other cuts. This uniquely determines τ and every duration gap (up to cyclic rooting). The same holds for the source. Thus a genuine family of distinct target cyclic orders must vary the actual endpoint arrays or use approximation/shadowing or additional repeated coverings. It is not a determinant of one fixed actual local kernel matrix. This is the precise primitive counting limitation of applying the exact direct seam identity to a blanket permutation merge.

The identities (7),(9),(11),(12) are compatible with the complete Eulerian graph determinant resummations already in the project; they do not supply a new once-counted sum over different true primitive calendars. The missing global input is an exhaustive synchronization/partition of the genuinely dense unmatched pair contribution with controlled weights and with a genuine signed inter-configuration kernel estimate, rather than alternating over different alignments of the same pair. No physical cancellation limit is inferred.

## 6. Genuine absolute deletion of the dense bounded-total-slip near-synchronization sector

Here the exact near-synchronization representation does identify a new once-counted family of actual corrected pairs whose contribution can be deleted. No alternating determinant normalization is used. Fix positive α, η≤1, C<∞, and a proportional clock band 0<c₀≤m/N≤c₁<∞. Set δ_N≤N^-α. Work with actual rooted periodic points x,y of period m (they may be required primitive and geometrically distinct; dropping either restriction only increases the upper bound). Write x_i=F^i x, y_j=F^j y, indices in Z/m. Select a rooted pair if there EXISTS a bijection π:Z/m→Z/m with

 d(x_i,y_{π(i)})≤δ_N for every i.

For this bijection define the signed local time-slip Δ_i as an integer centered representative of π(i+1)−π(i)−1 modulo m (either fixed convention at an even half-period tie). Require simultaneously

 Σ_i |Δ_i|≤C m,   #{i:Δ_i≠0}≥η m.                                   (13)

There is NO bound on the global offsets π(i)−i, and no bound on an individual slip other than the total variation (13). Their placement may be completely arbitrary. The family is defined by existence, and every actual rooted pair is counted once, not once per admissible alignment. We prove that for some c>0 depending on the fixed parameters, all sufficiently large N satisfy

 Σ_{selected (x,y)} |P_{N,m}(x)P_{N,m}(y)| ≤ e^{-c m}                  (14)

uniformly on the proportional clock band. The full selected weighted corrected canonical pair subtotal is thus exponentially small (even its absolute mass). The complete corrected energy comparison transfers its deletion to an additive o(1) change in the approximation to the actual unmarked V_N. This does not claim that individual literal raw W6 sectors equal these corrected sectors, or that all dense unmatched pairs obey (13).

**Rare short returns on at least one shore.** Choose fixed integer R≥max(1,2C/η) (increase it by one if needed). From (13) at least η m/2 indices have 1≤|Δ_i|≤R. As F is Lipschitz with fixed bound L_F, for each such i

 d(y_{π(i)+1}, y_{π(i+1)})≤(L_F+1)δ_N.

These are a nonzero short return at the date j=π(i)+1, since y_{π(i+1)}=F^{Δ_i} y_j. The dates j are DISTINCT because π is a bijection. A negative Δ can be turned into a positive return by applying F^{|Δ|}, changing the threshold by at most L_F^R, a fixed constant. Each Fix(F^r), 1≤r≤R, is finite for the actual Anosov map (equivalently by its conjugacy to the linear hyperbolic toral map). Choose a fixed neighborhood O of the finite union of these sets, and a fixed smooth nonnegative bump χ≥1 on O, with ∫χ darea<η/4; this is possible by shrinking neighborhoods of finitely many points. For a fixed 1≤r≤R, compactness of the complement of O gives a positive minimum of d(F^r z,z) there, so all of the above short-return dates lie in O for large N. Hence S_mχ(y)≥ηm/2.

Use the established pressure-zero potential −φ for the actual area Gibbs measure and analytic pressure derivative, as in `weighted_periodic_equidistribution.md` §§2–3 (uniform periodic partition bound for fixed nearby potentials, with geometric boundary transfer) and the explicitly applied positive periodic Chernoff estimate in `native_odd_primitive_one_step_repeat_insertion_sector.md`. Precisely P(−φ)=0 and d/dt P(−φ+tχ)|_{t=0}=∫χ darea<η/4. Choose fixed sufficiently small t>0 so P(−φ+tχ)≤3tη/8. The maintained real perturbed periodic partition upper bound gives Σ_{F^m y=y}exp(S_m(−φ+tχ)(y))≤C_t exp(mP(−φ+tχ)); this is the pressure-zero partition estimate after subtracting that constant pressure, transferring the positive geometric weights as in the maintained source. Thus

 Σ_{F^m y=y, S_mχ(y)≥ηm/2} Λ_m(y)^(-1) ≤ C_t e^{-tηm/8}.            (15)

No growing observable or rate of periodic equidistribution at Planck resolution is invoked; χ,t,R are all fixed before N.

**Subexponential count of compatible x per FIXED rooted y.** Let ε_exp>0 be an expansivity threshold for the actual F. Take integer block scale L=⌊α log N/(2 log max(2,L_F))⌋ and sample dates t_b=bL<m, b=0,...,q, q=⌊(m−1)/L⌋. Each chosen x has at least one π satisfying (13); attach any one sequence of its sampled target indices π(t_b), e.g. the lexicographically least valid sampled sequence, since the finite set of valid bijections is nonempty. If two x attach the same sampled sequence for this y, they are within 2δ_N at every sample date. Interpolating forward through each block (including the final remainder) by the Lipschitz bound gives distance ≤2L_F^L δ_N≤2 N^{-α/2}<ε_exp at every date of the common period; periodic extension gives this for all signed times. Expansivity forces equality of the rooted x points. Thus counting the possible sampled sequences counts all compatible x ONCE with no extra alignment multiplicity.

The first target index has at most m choices. Between successive sample dates, the discrepancy from advancing the target index by L is the integer block slip sum e_b=Σ_{i=t_b}^{t_{b+1}−1}Δ_i, reduced modulo m when recovering the index. Across the q disjoint sampled blocks Σ_b |e_b|≤Cm. There are at most

 2^q binom(⌊Cm⌋+q,q)

such signed integer q-tuples, by assigning signs and using stars-and-bars on their absolute values with one slack coordinate. A tuple and the first index determine the sampled sequence, so this is a valid overcount of the latter even if distinct tuples project to the same sequence. If q=0 use bound m; for linear m and large N, q=O(m/log N). The binomial estimate binom(K,q)≤(eK/q)^q yields number of compatible x at most

 m·2^q binom(⌊Cm⌋+q,q)=exp[O(m log log N/log N)+O(log N)]=exp(o(m)).    (16)

Constants are uniform on the proportional band. In particular no restriction on the magnitude of an individual offset π(i)−i or on cumulative drift of π is needed. This improves the trivial bound counting all near matchings, which would be much larger and would overcount every rooted pair.

**Exact corrected weight comparison.** The chosen close bijection, not chronological independence, gives

 |logΛ_m(x)−logΛ_m(y)| ≤ Σ_i |φ(x_i)−φ(y_{π(i)})| ≤ C_φ m δ_N^β=o(m)

for the actual fixed Hölder unstable log expansion potential with β>0. All prequantum and feedback factors in (1) are unit phases, and hyperbolicity gives denominator 1−Λ_m^-1 bounded away from zero uniformly (expanding multipliers ≥cλ_0^m, λ_0>1). Thus

 |P_{N,m}(x)P_{N,m}(y)| ≤ C exp(C_φ m δ_N^β/2) Λ_m(y)^(-1).           (17)

Sum first over compatible x for each actual rooted y using (16),(17), then over the exceptional y using (15). The two exp(o(m)) losses are dominated by the fixed exponential Chernoff saving, proving (14). The argument is uniform at linear clocks, counts actual rooted pairs rather than schedules, and requires no semiclassical approximation of an individual W6 coefficient. In particular it covers a genuinely dense number of temporal relinkings with LINEAR TOTAL SLIP VARIATION, even though no local oscillatory phase cancellation was needed for this subfamily.

This deletes a selected dense sector because the combination of bounded total slip variation and many nonzero slips forces actual trajectories to spend macroscopic time near a finite set of short periodic points. It does not cover superlinear-total-variation near matchings, alignments with very few slips, or pairs not admitting a near bijection. The exact leaf telescope above remains valid whenever its track hypotheses hold, but no claim is made that the dominant dense unmatched complement has this short-return mechanism. Hence the literal all-odd Sine₂ and signed J₂ questions remain open.
