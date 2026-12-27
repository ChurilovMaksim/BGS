# Actual signed winding removal for arbitrary narrow-word libraries at disjoint blocks

**Companion to BGS-TRACE-1774.** Exact disjoint ordinary block libraries and two-family inclusion-exclusion; same signed deletion package.

**New actual fixed-native-coupling aggregate theorem.** This uses the genuine all-real-center arbitrary narrow-coordinate-mask escape of TRACE1703 and the exact arbitrary-mask twist gauge (arbitrary-mask-twist-gauge.md). The new ingredient is bounded-dimensional convex arrangement disjointification of **arbitrary** viable word masks, not a low-denominator separation argument. It controls a larger class of coherent signed unions, including prescribed high-conductor templates, without assuming independent histories or estimating a sum of absolute winding coefficients. The theorem does not prove that the full residual is covered by such subexponential libraries.

## 1. Statement

Use the true fixed τ=10^-80, N=41^n, canonical m, D_m=Fix(L^m), A=S^t, J as in TRACE1701, and its actual full Fourier coefficients A_β(k,a) of the physical marked return squared traces. Set the direction-cell radius ρ_a=1/10000 in torus sup norm. Let H=o(m), H integer, H≥C_D log³(2N). Choose at most floor(m/H) ordinary nonoverlapping blocks of H edges (not crossing the physical terminal cut), indexed by b with start j_b; touching endpoints are allowed. On each choose an arbitrary finite library of at most L_max≥1 words c=(c_0,...,c_H) of real torus centers, with no rationality, orbit condition, regularity, or shared global reference required. Define
```
E_{b,c}={a∈D_m: dist∞(L^(j_b+s)a,c_s)≤ρ_a for all 0≤s≤H},
U_b=union_{c in library_b} E_{b,c},
U=(union_b U_b)\{0}.
```
There are constants C_D and σ_D>0 such that, if
```
Λ := log(2N)+log(2L_max) ≤ σ_D H/log²(2N),
```
then
```
sup_{k mod N, χ_0∈widehat D_m} | sum_{a∈U} A_β(k,a)χ_0(a) | = O_D(N^−D).
```
The libraries may depend arbitrarily on N,m and on the actual winding directions; the bound is uniform over all words satisfying the stated count. The zero direction is explicitly excluded, not contracted. The same signed bound holds on U\B_0, where B_0 is the main old cyclic zero-digit-run family with length ceil(C'_D log(2N)) and sufficiently large constant. The latter requires the exact two-family inclusion-exclusion in §5, not any unsigned subset inference.

## 2. A viable arbitrary word mask is one convex region in a local chart

Write Δ=|D_m| (also valid as ambient denominator, since inverse of L^m−I has denominator dividing Δ). First work at the block start with input x=L^{j_b}a∈D_m, where L^{j_b} is an automorphism. Ignore an empty word mask. Choose ANY one matching reference b_0∈D_m for that word, not required to lie in the prescribed center set. Put d_s=center(L^s b_0−c_s), so ||d_s||∞≤ρ_a. For any other matching x, the centered relative lifts v_s=center(L^s(x−b_0)) satisfy ||v_s||∞≤2ρ_a. Their integer wrap difference v_{s+1}−Lv_s has norm ≤8(2ρ_a)<1, so v_s=L^s v_0 in R² exactly. Moreover the centered difference from c_s equals v_s+d_s without a wrap: its norm is at most 3ρ_a<1/2. Therefore every matching x satisfies v_0 in the convex real polygon
```
P_c={v∈R²: −ρ_a ≤ (L^s v+d_s)_i ≤ρ_a
                     for i=1,2 and 0≤s≤H}.
```
Conversely any point v in P_c is in [-2ρ_a,2ρ_a]², all L^s v have norm ≤2ρ_a, and x=b_0+v mod Z² then satisfies all the word constraints. Thus the word mask is precisely the set of D_m points in the translated polygon, reduced modulo 1. Each of its O(H) defining row normals is an integer row of L^s (with sign), of norm exp(O(H)); row thresholds are arbitrary real numbers. There is no need to approximate the real centers or manufacture an integer reference orbit for them. The choice of b_0 is just an exact change of coordinates for this mask.

Lift b_0 to the centered square, translate P_c, then split at square seams. Because P_c⊂[-2ρ_a,2ρ_a]², at most nine translates clipped to the centered square [-1/2,1/2)² describe the same set. All resulting pieces are convex polygons, possibly lower-dimensional, with O(H+1) sides and the same integer normal bound; square half-open boundary fixes ties.

## 3. Exact disjointification and polynomial Wiener norm

We must not assume signed monotonicity or pay an exponential inclusion-exclusion cost in L_max. At a fixed block start, take the arrangement of all supporting lines for these clipped word polygons, including the four square boundary lines. There are P≤C(H+1)L_max lines after duplicates ignored. They partition the square into O(P²) relatively open strata: convex open two-dimensional cells, open line segments, and points. This follows by adding each line and splitting it at at most P−1 intersections; coincident and parallel lines only reduce counts. Each word predicate has constant truth value on each stratum, since every defining linear inequality has a fixed sign or zero there. This includes boundary equalities. Discard the strata excluded by the half-open square or belonging to no word, and assign each remaining stratum to one particular matching word, for instance the first library index containing it. We have an exact **disjoint** union of U_b in its own block-start chart. No approximation or signed subset argument is involved.

Here is a uniform finite Wiener bound for every such stratum. On the ambient centered integer Δ-grid, one straight-row predicate r·(n/Δ) ≤ t (or strict, reversed, interval, equality) with integer row r of size exp(O(H)) has normalized Fourier ℓ¹ norm O(m³): take auxiliary modulus P_r≥4Δ(1+||r||_1), represent the admitted integer row interval inside this cycle (floor/ceiling the thresholds with the desired strictness), whose Wiener norm is O(log(2P_r)). Each auxiliary character pulls back to two fractional characters on centered coordinate circles of modulus Δ, each costing O(log(2Δ)) by geometric-series tail summation. The logs are O(m) since H≤m and log Δ=O(m). Exact empty/full row tests cost at most one. A vertical coordinate interval or equality alone costs O(m). Translation does not alter this estimate (thresholds shift); restriction to D_m can only coalesce characters.

A bounded 2D convex stratum with at most P sides decomposes into O(P+1) disjoint vertical slabs separated by the x-coordinates of its vertices. On the open interior of each slab the upper and lower boundaries are exactly two of the original lines; take the product of the vertical interval indicator and the corresponding two row predicates, with correct strictness. Vertical slices through vertex coordinates can instead be included separately by coordinate equality and an interval in the second coordinate; this covers all boundary choices without overlaps. Such slice indicators are exact on the grid, even for real coordinates. A one-dimensional nonvertical segment uses its row equality and horizontal-coordinate interval, a vertical segment uses two coordinate predicates; points use two equalities. Thus each stratum mask has norm at most C(P+1)m^7 (a deliberately loose bound), uniformly over all real offsets and all degeneracies. Summing these norms over all selected strata of a block gives
```
W_b := sum_{strata C in U_b} ||1_C||_W ≤ C ((H+1)L_max+1)^3 m^7 .
```
Pullback by the original block-start automorphism L^{j_b} leaves the Wiener norm unchanged. Since H≤m and m~N, log(2+m W_b) ≤ C_1 Λ with an absolute constant C_1. This arrangement step is why no exponential-in-H product of row-mask Wiener norms, and no tie-dependent combinatorial multiplicity, appears.

## 4. Genuine compressed trace and signed union over disjoint blocks

Fix q distinct selected blocks and one of the assigned strata in each. Let M(a) be the product of their pulled-back indicator masks, times 1−1_{a=0}. This mask has Wiener norm at most twice the product of the cell norms. If empty it costs zero. We insert actual projections on each selected block for all twists, not per direction. The exact all-twist winding lift and affine carrier calculation from TRACE1701 §3 apply verbatim after total jump cutoff
```
J_q=ceil(240τN+10K_D(q+1)Λ),
R_q=2(J_q+4),
δ_q=exp(12τN−J_q/10)≤exp(−12τN−K_D(q+1)Λ).
```
Here K_D a sufficiently large fixed constant. As q≤m/H, (q+1)Λ/N=O(σ_D/log²N)→0, so J_q≤241τN for all sufficiently large N (the τ-dependent onset is large). The original true cut error in every complete marked twist-return squared trace is at most N² m δ_q(1+δ_q)^m, before any Fourier extraction. For each selected nonzero direction every retained monomial is uniquely lifted, its physical ordinary Weyl label at date t congruent to d_t(a)+ell_t with d_t(a)=round(NJ L^t a), ||ell_t||_*≤R_q. Because the cell lies within its assigned word mask, on that block every such physical label d satisfies
```
dist∞(d/N, J c_s) ≤ ρ_a + (√2 R_q+2)/N < 1/1000 .
```
Use the actual ordinary coordinate projections onto these fixed narrow balls around each assigned center (a signed-coordinate isometry J converts ordinary to physical displacement in TRACE1703). Trim one endpoint edge from each block at both ends if needed, so their retained projection sites and edges are disjoint, excluding the original physical terminal. This costs only O(1) edges per block, leaving h≥H−2. Every term in the Fourier coefficient of the selected winding direction survives the simultaneous projections. No term absent from the original truncated product has been introduced; the original Weyl mark and closing unitary remain untouched. This is the exact mask-before-projection mechanism of TRACE1701, using only the actual affine carrier bound, not an approximation of the whole unprojected trace.

For clarity, the arbitrary-mask twist gauge used on each retained block also works for this *total innovation* cutoff. Choose integer lifts of actual labels in one ordinary radius 1/1000 ball. Any feasible cut innovation u between d,d' is unique since 2√2 J_q<N and gives total phase e(u·s_t), where s_{t-1}=S s_t on the physical propagation dates. Its residual q_t=(u−tilde d'+A tilde d)/N is integral and independent of the feasible pair: the sup difference of two numerators is at most 2√2 J_q+2(N/1000)(1+||A||∞)<N. Thus the actual twisted cut block equals the pinned cut block up to diagonal endpoint unitaries and a scalar unit winding phase, by exact telescoping e(u·s_t)=e(Nq_t·s_t)e(tilde d'·s_t)e(−tilde d·s_{t-1}). If no feasible edge the cut block is zero. This uses the actual pinned matrix coefficients including ordinary Weyl aliases and marks, not a translated holonomy proxy. Coordinate projections, gauges and all steps reduce scalar/traceless sectors. On the traceless component TRACE1703 bounds the true pinned block by C exp(−c h/log²N). Replacing its steps by their total-jump cut costs at most h δ_q(1+δ_q)^h. Hence uniformly at every twist the traceless cut block norm is bounded by
```
C exp(−c(H−2)/log²N)+ H δ_q(1+δ_q)^H
 ≤ C_2 exp(−c_2 H/log²N)
```
eventually, since δ_q≤exp(−12τN) and H≤m~N (onset huge but deterministic).

The scalar line of the projected trace contributes a constant 0 or 1 over the twist group, and the mask excludes zero, so it contributes exactly zero after Fourier extraction. All other factors outside retained blocks are contractions up to the factor 1+δ_q per step; using ordinary End trace dimension N² gives projected traceless sup bound
```
N²(1+δ_q)^m [C_2 exp(−c_2 H/log²N)]^q .
```
Unprojected cutoff error separately remains N²mδ_q(1+δ_q)^m, regardless of inserted cells. Pairing with M in Fourier space costs ||M||_W by convolution evaluated at χ_0; projected and unprojected truncated coefficients coincide throughout its support. Sum over all disjoint-cell choices in the q nominated blocks: total Wiener cost ≤2 product of their W_b, where W_b is the *sum* of exact cell costs. Sum over at most m^q block choices. This loses exp(C_3 qΛ), not exp(L_max) or exp(H). Choosing σ_D small, H≥C_D log³N, gives sufficiently many negative units per q from C_2 exp(−c_2 H/log² N); K_D large in δ_q beats all mask costs in the cutoff part. For example choose c_2/(2σ_D)>C_3+D+10 and K_D>C_3+D+10. Both resulting geometric bounds sum to O_D(N^-D). Finally exact ordinary inclusion-exclusion over the nominated block events U_b, not individual library words, proves the once-counted signed total. No temporal overlap between new retained blocks or independence of coefficients assumed.

## 5. Exact two-family inclusion-exclusion with old long blanks

Let B_0 be the old cyclic blank selector, whose entrances at r≥1 prescribed starts give disjoint zero-digit blocks, r≤m/(B_0length+1). The old joint mask and count cost is ≤exp(C_4 r log(2N)); see old winding source §§5–6 and TRACE1702 §5. Intersect the foregoing q selected block cells with r old entrances. Use
```
J_qr=ceil(240τN+10K_D[(q+1)Λ+r log(2N)]),
δ_qr≤exp(−12τN−K_D[(q+1)Λ+r log(2N)]).
```
If r log(2N)≤qΛ, the extra cutoff margin is o(N) by q≤m/H and Λ≤σ_D H/log²N, so J_qr≤241τN eventually; use **only** the q new retained blocks and their actual narrow-mask escape, exactly as above. Their total decay beats all costs because old logarithmic budget is ≤new. If r log(2N)>qΛ, then r≥1 and the added margin is O(K_D N/C'_D) apart from the one Λ term (also ≤qΛ for q≥1). Take the old blank-length constant C'_D sufficiently large that J_qr<N/100. Use **only** the old r disjoint dyadic clean blocks at aperture radius 2(J_qr+4), where the exact no-alias clean-weight argument of the winding source gives each traceless block norm ≤(8R_qr)^8·8^(-B_0length/3) (discard log-sized trims, retaining B_0length/3 ordinary edges). Old-block loss beats all costs including the new cell masks in this dominant-budget case. Both projected traces exclude scalar when paired with M; both unprojected cutoff errors paid once before projection with the q,r-adaptive exponential margin. With K_D,C'_D enlarged and σ_D decreased, the total after summing mask-cell choices and nominated starts is at most O(N³ exp(−K'_D(qΛ+r log(2N)))) in each regime. The double geometric sum converges to O_D(N^-D). Thus exact inclusion-exclusion in both families proves the signed intersection U∩B_0 negligible. Subtract from the separately proved U result to obtain U\B_0, without simultaneously multiplying overlapping unlike block contractions or treating signed totals as positive.

## 6. Scope: arbitrary high-conductor templates and larger residual deletion

This can absorb sliding prescribed-word libraries by **enlarging** their selector: tile ordinary time by blocks of h edges (discard final remainder), with h=floor(H/4) for a sliding word of H edges. Every cyclic interval of H edges contains an entire one of these nonwrapping blocks: the two possible incomplete boundary pieces and the wrap remainder each cost <h edges; H≥4h. On each canonical block list all restrictions of the original candidate words from every compatible sliding start (at most m·L_slide choices). Whenever a full word matches, the resulting canonical block selector matches. Choose constants for h and logarithmic library complexity, not H, and this enlarged once-counted union has the signed estimate. We make **no** inference about the signed sum of the finer original subset simply from its inclusion.

In particular, for the previously permitted rational-conductor shadow family S_{Q,H} with radius larger than ρ_a, reduce its matched central inner portion by trimming a fixed constant number of dates at each end using two-ended hyperbolicity; the remaining direction distance to the reference becomes ≤ρ_a. Taking H/5 canonical blocks for large H, every such trimmed window contains a full block. Its library of restrictions of those rational references at all starts has size ≤m·O(Q³), and satisfies the new complexity bound with a smaller original σ_D and larger H constant. The enlarged new U contains that S. Then U\(B_0∪S) has negligible signed total by subtracting the already proved S\B_0 from U\B_0. This is a true enlargement of the dense signed deletion, not a monotone signed bound. A library may also contain any additional high-conductor or arbitrary real-center words subject to its logarithmic count.

To see genuine new residual scope (not just reparametrizing finite conductors), let B be any previously deleted low-density library (e.g. old blank plus rational shadow families, for H=o(m)). The cylinder C of a single H-edge exact zero-centered word of radius ρ_a has |C|≈Δ λ^-H by the actual mesh argument TRACE1701 §8. For b∈D_m the word with centers L^s b has mask b+C at its start. Average over b: the number of residual directions in b+C equals |C|·|D_m\B|/Δ on average. Restricting b also outside B loses at most |B|/Δ times |C| in that average. Hence some genuine residual reference b has at least (1−o(1))|C| old residual directions in its word cylinder. Add that word to the block library. It is allowed irrespective of its enormous torsion denominator, and contains exponentially many old residual directions. The signed difference estimate with old selectors above guarantees an actual additional coherent deletion when the libraries include those selectors through enlargement. This is not a claim that one specific signed sub-cylindrical sum remains unchanged after arbitrary removals.

**Coverage limitation:** each viable arbitrary word mask itself lies in the translate of the relative cylinder with radius 2ρ_a, hence has at most C(Δ λ^-H+√Δ) winding directions by the same mesh geometry. At H=o(m), the full allowed libraries still cover only a vanishing fraction: their word count ≤m·exp(σ_D H/log²N), so density exp(−(log λ−o(1))H). Even with the newly eliminated old residual patterns, the full high-complexity winding residual and desired literal pinned variance remain unevaluated. This is a signed, physical arbitrary-center block-library theorem, not an asymptotic BGS solution.
