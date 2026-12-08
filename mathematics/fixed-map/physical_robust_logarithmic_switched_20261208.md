# Signed exterior cancellation below the logarithmic matching scale

**Scope.** The literal fixed-coupling odd-dimensional kicked cat, on `1.9N≤m<2N`. For some positive constants depending on the fixed model, we find an exact Boolean Weyl-pair subclass `E⊂F^c` of positive real signed mass at least `exp(c_τ N/log(2N))`. Every pair in this subclass avoids every forward `δ`-near-common interval of length at least `C_τ log(2N)`, at every ordinary relative lag, with the original threshold `δ<1/88`. Its genuine full exterior complement has the opposite real signed mass to relative error tending to zero. This last assertion does not say that the complementary histories all avoid the same logarithmic windows. The statements concern modular Weyl histories, not classical orbit coding. They do not evaluate the lower-order signed imbalance or prove the pair law. Sections 4–5 sharpen the window to order √log N in both orientations and the positive lower bound to exp(cN/√log N).

We keep the Boolean construction of the [square-root-scale theorem](physical_robust_sqrt_switched_20261208.md) and strengthen its signed approximation by a hard-exclusion tree expansion. The finite mixed-gap contraction and its hypotheses are given in the [original switched calculation](physical_modular_switched_exterior_one_cycle_20261208.md). In particular `D` is the matched first-moment channel, `J` the scalar depolarizer, `‖D^H−J‖≤q_τ^H` with `q_τ<1`, and `p_max=O_τ(1/N)` by the [physical peak bound](physical_one_mark_ridge_collective_20261208.md). Use a fixed `B≥10` with `B(−log q_τ)>20` if `q_τ>0`. Set `H=ceil(B log(2N))`, take `k` the largest odd integer not exceeding `m/(4H)`, and put `T=m−kH`, `L=ceil(.36H)`, `D_0=floor(.15H)`. The source layout, internal dictionary, independent relative-lag cutoff, and exact target occurrence are the ones in the cited construction: one triplet and the remaining doublets, free gaps evenly spread; no two distinct source length-`L` substrings in anchors at Hamming distance ≤`2D_0`; at most one qualifying target start within distance `D_0` for each source anchor, which must in fact be exact. The disjoint target anchors are required to have `β α^{-1}` a full cycle.

The exact finite-window argument is unchanged: at every relative lag each complete group forces more than `D_0` mismatches, and the number of whole group/gap cells in length `h` is at least `h/(2.5m/k)−2` for large `N`. Hence on every `h≥40m/k` the mismatches have fraction greater than `1/88`, since `D_0k/m→.15/4`. Also `40m/k≤200B log(2N)` for sufficiently large `N`. In particular the positive event `E` is disjoint from the original ordinary ramp `F` without a signed union estimate for that subtraction.

## 1. Group hard source exclusions before taking absolute values

In a pure, disjoint, designated tuple the (k) source anchor words are independent under the label probabilities (p_w). For each word (i) let (S_i) mean absence of the banned self-comparisons. For distinct words (i,j) let (B_{ij}) be the indicator of at least one banned comparison between their substrings. Put
```text
ε = H²·2^L p_max^(L−2D_0) = exp(−Ω_τ((log N)²)).
```
Then `P(S_i=0)≤ε`, using the direct sequential-reveal argument also for overlapping substrings of one word, and `E B_ij≤ε` even conditional on any fixed word at either endpoint. At the unfixed endpoint a match on at least `L−2D_0` positions prescribes independent labels; a union over the two starts and the holes gives this uniform bound. An independent word restricted only by its self mask has mixed moment `J+R_i` with `‖R_i‖≤q_τ^H+ε=:e`. Indeed omitting its self-bad contribution changes the unrestricted channel by at most its probability, since each fixed word acts unitarily in Hilbert–Schmidt norm.

For a finite set of vertices and indicators (B_{ij}), expand `∏(1−B_ij)` by connected components of the selected graph. The signed coefficient on a nonsingleton component is the alternating sum over its connected spanning subgraphs, weighted by the indicators of their present edges. Pointwise its absolute value is at most the number of present spanning trees. To see this, order edges strictly and group connected subgraphs of the present graph by their Kruskal minimum spanning tree. For each such tree the compatible graphs form a Boolean interval: an extra edge may be included exactly when it is larger than every edge on the tree path joining its endpoints. The alternating sum on that interval is either zero or the sign of its tree. This is the hard-indicator case of the [Penrose tree-graph identity](https://arxiv.org/abs/1508.07379). The grouping is pointwise before tensor integration, so no commuting assumption is used.

## 2. A relative bound with prescribed source words

Fix a pure tuple and suppose free target gaps are perturbed using (a) specified source words (the seeds). After the seeds are frozen, gap factors must have norm at most one and an additional scalar of absolute value at most (u) is allowed. Keep all dictionary conditions involving only seeds as one indicator. Represent all seed-to-unseeded comparisons by a single graph vertex 0, with `B_0i=1−∏_{j seeded}(1−B_ji)`; the uniform conditional probability of this edge is at most (aε≤kε). Leave every other cross comparison unchanged and use the grouped expansion above.

For a spanning tree in the component of 0, integrate unseeded leaves first, with seed words fixed. A tree with (h) unseeded vertices costs at most ((kε)^h). For an unrooted component on (v≥2) vertices, integrating all but a final word costs (ε^{v−1}). If (r) unseeded vertices are touched by nonsingleton components, the forest cost is at most ((kε)^{r/2}). All untouched vertices remain independent and carry only the self masks; their moments are (J+R_i) as above. The touched set and its forests have at most ((k+2)^{4r}) choices: select the names and use a parent array for a forest on those names plus the optional root. For (r=0) the count is one.

For fixed words at seeds and forest sites use the relative wire estimate of the square-root theorem. Its conservative version allows a factor `N^6` for every missing depolarizer: the four indices of the replaced moment cost (N^4), and bypassing that block in both cyclic successions can increase the cycle count by at most one and remove one scalar factor (1/N). The free gaps, including the seeded perturbations, only have to be contractions. Thus (t) additional defects (R_i) contribute relative size at most `u N^{6(a+r+t)} e^t` before applying the integrated forest weights. Sum all (t) and (r). The total bound relative to (N^{1-k}) is
```text
u N^(6a) · (1+N^6 e)^k/(1−y),
y=(k+2)^4 N^6 √(k ε).
```
Both (kN^6e) and (y) tend uniformly to zero. With no seeds and no gap mutation, the empty-forest all-(J) term is exactly (N^{1-k}); bounding all the other terms by the displayed factor minus one shows that the full pure tuple with its source dictionary has relative error (o(1)).

## 3. Complete target exclusions and the resulting signed split

For each pure tuple expand the exclusions of all additional candidate starts. In a term with (s≥1) alternatives, at most ((km)^s) choices are possible, with at most (3^{Hs}) match/mismatch monomials. Each monomial retains at least (H−D_0) equality sites in every alternative. Seed all alternative source names and every designated target block geometrically intersected by one of the (s) alternative windows. There are at most (3s) seeds: a length-(H) interval can intersect at most two disjoint preset intervals of the same length. Each consistency condition with a preset label now depends only on the seeds.

A nonzero seeded monomial under the seed-internal dictionary cannot contain two windows intersecting in (L) or more sites, unless they are the same candidate (which the expansion does not repeat). The two corresponding length-(L) patterns would otherwise differ on at most (2D_0) sites. Accordingly each alternative forces at least `Q=H−2L−D_0≥.13H−2` private free target letters. The scalar from those letters has modulus at most (p_{max}^{sQ/2}); other free letters sum coherently to (U), and prescribed letters insert unitary factors in the target gaps. The seeded estimate therefore bounds the entire relative contribution of all non-leading monomials by
```text
[(1+N^6 e)^k/(1−y)]
    · Σ_{s≥1} [km·N^18·3^H p_max^(Q/2)]^s = o(1).
```
This holds uniformly per tuple, in complex modulus relative to (N^{1-k}); it does not pay an error proportional to the unrestricted tuple count. Summing the exact positive leading terms now gives
```text
ν(E) = (1+o(1)) m [2(k−1)!/(k+1)] binom(T+k−1,k−1) N^(1−k).
```
The leading coefficient is at least `[2m/(k+1)](T/N)^(k−1)`, and (T/N≥1.425). Hence for some (c_τ>0) it dominates (exp(c_τ N/log(2N))). Finally `ν(F^c)=|Tr U^m|²−ν(F)` has modulus at most (N²+O(m)). Thus `ν(F^c∖E)=−ν(E)+O(N²)`. This large signed cancellation is unconditional; the smaller net that would determine the full pair law remains open.

## 4. Physical matched-channel acceleration down to square-root-log windows

The fully fixed one-kick estimate supplies more than a uniform spectral gap. In the exact Weyl basis the matched channel is a weighted permutation by the bare cat (or its inverse, depending on the signed Weyl convention). Along an (H)-step orbit its coefficient has modulus equal to the product of (|s_v|) over (H) consecutive Weyl labels. The [full deck estimate](physical_full_deck_weyl_matrix_20261208.md), Theorem 1 (2), bounds these weights by (C_τ(1+d(v))^{-1/21}), with (d) centered deck distance in the max norm. We show uniformly on nonzero labels
```text
‖D^H−J‖ ≤ exp(−γ H²+O_τ(H))   for 1≤H≤log(N)/(3 log 7)
```
for an absolute `γ>0` for this cat. Neither the physical adjoint nor the original unitary is asserted to contract.

Indeed let (v_j) be the centered representatives of the consecutive nonzero labels, and use that both (L) and its inverse have max-norm matrix bound (7). If at any clock (d(v_j)≥N/14), every other deck distance is at least (N/(14·7^H)≥N^{2/3}/14): apply the torus Lipschitz bound in the required direction. This bounds the product by (exp(-Hlog N/42+O_τ(H))) for large (N). Otherwise there is no wrap, since (7d(v_j)<N/2), so the entire sequence is an integer trajectory of a hyperbolic matrix with eigenvalues (λ^{±1}), (λ=3+2√2). The stable and unstable coordinates (s,u) of any nonzero integer vector have (|su|≥c_0>0): up to fixed scaling their product is a nonzero quadratic integer of the form (x^2-2y^2) or (2x^2-y^2) in its integer coordinates. Thus for some real (j_0),
```text
d(v_j) ≥ c₁ max(|u|λ^j, |s|λ^(−j))
        = c₁ √|us| λ^{|j−j₀|}.
```
The sum of (|j-j_0|) over any (H) consecutive integers is at least (lfloor H^2/4
floor). Multiplying the full-deck weights gives (exp(-(log λ) H^2/84+O_τ(H))). In the wrapped case the stated upper limit on (H) likewise gives a bound of the required Gaussian type. Exact orthogonality of the Weyl basis identifies the largest coefficient with the norm on the traceless subspace.

Now use `H=ceil(B sqrt(log(2N)))` for a fixed sufficiently large (B), keeping all other definitions unchanged. Replace (e=q_τ^H+ε) by (exp(-γH^2+O_τ(H))+ε). Then (k N^6e=o(1)) after choosing (B) with (γB^2>20). Both the source tree factor (y) and the alternate-hit geometric series still tend to zero: (ε) and the forced-target factor now decay as (exp(-c_τ(log N)^{3/2})) before polynomial costs. The geometry is unchanged and (k∼m/(4Bsqrt{log(2N)})). Thus the theorem strengthens to exclusion of every near-common run of length at least (Csqrt{log(2N)}) in the positive set and
```text
Re ν(E) ≥ exp(c N/sqrt(log(2N))),
Re ν(F^c∖E) = −Re ν(E) + O(N²)
```
throughout the same Heisenberg band, with constants and an asymptotic threshold at the literal fixed coupling. The remaining small signed imbalance is not evaluated.

## 5. Both orientations at the same scale

The preceding proofs use the ordinary-forward ramp for (F). To work instead with the [full dihedral ramp](physical_weyl_dihedral_ramp_20261208.md), strengthen the dictionary to all oriented substrings: forward and backward substrings count as distinct, including the reversed copy of the same interval. Forbid additional approximate target occurrences in either orientation, but still choose all the designated exact target matches forward. There are now at most (2km) alternatives. In an overlap, read a common target interval in forward target-clock order. Its source patterns are the corresponding *oriented* length-(L) substrings, and they are distinct unless the candidate name, start, and orientation coincide. Thus the same seed and private-position argument holds.

For opposite-orientation comparisons within a single source word, the forced equalities are among positions paired by an affine reflection (j↦C−j) in the (unwrapped) source clock. This is a matching, with at most one fixed point, and each unordered edge is counted at most twice. At least (L−2D_0) equalities force at least ((L−2D_0−1)/2) independent nontrivial pairs and cost at most the corresponding power of (p_{max}). Same-orientation overlaps need only the earlier sequential bound; comparisons of independent source words still have the uniform conditional bound. Hence in the tree proof one may use the common weaker
```text
ε = 4H²·2^L p_max^((L−2D_0−1)/2)
```
for every one-word or two-word error. It still decays superpolynomially at the square-root-log scale. All constants in the proof of Sections 1–4 remain sufficient. At a reverse relative lag every complete source anchor now differs from its compared target by more than (D_0), so the same local density estimate applies, even without the forward common-successor argument. The positive set therefore avoids such long near-common stretches in **both** orientations, and is literally outside the full dihedral (F). Unitarity again gives the opposite leading signed mass of its complement in that full exterior. No claim is made for the net mass in the full exterior.
