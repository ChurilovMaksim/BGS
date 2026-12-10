# A sharp short-time echo criterion for transfer of the microscopic factorial pair law

**BGS-TRACE-415 (scoped).**

**10 December 2026. Comparison theorem, not a proof of BGS for the fixed kick.** Consider any pairs of N-dimensional unitaries U,V, not necessarily commuting. Eigenangles θ_j,φ_j are in turns, counted with multiplicity; tr=Tr/N. Let 1≤R≤N be integral. Define the complete short-time echo discrepancy by
```
E_R²=R⁻¹ Σ_{1≤r≤R} tr |U^r−V^r|²
    =2−(2/R)Σ_{1≤r≤R}Re tr(U^(-r)V^r)
    =(R N²)⁻¹ Σ_{r≤R,w}|Tr[W_w*(U^r−V^r)]|²,
```
where |B|²=B*B and {W_w} is any full orthogonal unitary matrix basis (e.g. the native Weyls). Partition the physical circle into N half-open equal bins, and write v_i for their occupancies by V (one fixed choice of bin offset suffices).

## The result

Assume
```
sup_N N⁻¹Σ_i v_i³ < ∞,                E_R=o(min{R/N,N^(-1/4)}).       (1)
```
Then for **every** f∈C_c(ℝ), the ordinary unfolded ordered factorial difference statistics of the two spectra satisfy
```
P_U(f)−P_V(f) → 0,    P_U(f)=N⁻¹Σ_{j≠k} Σ_{n∈ℤ} f(N(θ_k−θ_j+n)).    (2)
```
More generally their *full local second factorial moment measures* (both positions retained with a common uniform origin) differ weakly against every test in C_c(ℝ²). No simplicity of either spectrum, no convergence of either full point-process law, and no UI hypothesis on U are needed. The weak local point-process law transfers as well, when V has one. In particular a Sine₂ **pair** benchmark with (1)'s bin bound would suffice for the actual U if the echo condition were established; neither its existence at this accuracy for the fixed physical kick nor (1) for any such specific comparison has been proved here.

All three thresholds are sharp in their stated senses: the two echo scales even for a regular reference, and the cubic reference moment among uniform power-moment assumptions. The examples can have simple spectra. For R=O(N^(3/4)), o(R/N) already suffices with the reference bin bound. For R≫N^(3/4), requiring only o(R/N) allows rare microscopic pair mass to survive.

## Proof

**1. Match the phases, then distinguish near and far transport.** The [complete tomography estimate, (3)–(6)](full_weyl_word_rounding_and_resolution.md) gives a permutation matching the eigenangles, with d_j their circle distances, satisfying
```
N⁻¹Σ_j min(1,R²d_j²) ≤ (81/16) E_R².
```
Its proof averages 2(1−cos(2πrd)) in r, uses the bistochastic overlap of the two eigenbases, and picks a permutation of no larger cost. Set e_j=N d_j (microscopic displacement) and A=N/R≥1. Then near movers (e_j≤A) have Σ_near e_j²/N≤(81/16)A²E_R²=o(1); the total number b of far movers is ≤(81/16)N E_R². If b_i counts their arrivals in target bin i,
```
N⁻¹Σ_i b_i² ≤ b²/N ≤ (81/16)² N E_R⁴=o(1).                        (3)
```
This is the second scale in (1). Neither the operator nor individual spectral gaps are assumed close in sup norm.

**2. Cubic reference density and the larger-displacement pair charge.** Put M_i=max_B (#B)⁻¹Σ_{k∈B}v_k over all integer circular intervals B containing i, including the full circle. Then M_i≥1 and Σ_i M_i³≤36 Σ_i v_i³. For completeness, from all intervals where a nonnegative g has average >t, greedily choose disjoint ones, longest first. Every rejected interval meets a chosen one of at least its length, so it lies within that chosen interval enlarged by its length on each side. The level set therefore has cardinality ≤3 times the total number of chosen sites, including on the cycle (wraparound can only shorten the enlargement). Thus #{Mg>t}≤(3/t)Σg. Apply this bound at t/2 to g 1_{g>t/2}, since the discarded part has maximal average ≤t/2. Integrating 3t² times the distribution function yields Σ(Mg)^3≤36 Σg³. In particular with i(j) the reference bin of particle j, Hölder gives the crucial **particle-weighted** inequality
```
N⁻¹Σ_j M_{i(j)}² = N⁻¹Σ_i v_i M_i²
                  ≤ (N⁻¹Σ_i v_i³)^(1/3) (N⁻¹Σ_i M_i³)^(2/3) = O(1).    (4)
```

Among near movers distinguish good ones e_j≤1 and the set D of bad near movers 1<e_j≤A. The good arrivals into bin i come from a fixed number of neighboring reference bins, hence have a uniformly bounded spatial third moment. Let n_i count the arrivals from D. For each unordered pair of such arrivals in the same target bin, charge it to the member j with larger e_j, breaking ties arbitrarily. The partner's reference position has microscopic circle distance ≤2e_j+1 from the reference position of j. That interval meets at most 4e_j+5 neighboring reference bins, or the whole cycle if shorter; the number of partners that can be charged to j is thus at most 8(1+e_j) M_{i(j)}. Therefore
```
N⁻¹Σ_i n_i² ≤ #D/N + 16 N⁻¹Σ_{j∈D}(1+e_j) M_{i(j)} = o(1).              (5)
```
For the last equality use Cauchy–Schwarz, (4) and Σ_{D}(1+e_j)²≤4Σ_near e_j²=o(N). Adding good, bad near and far counts, the squared *target* occupancies are uniformly integrable under uniform bin i: the good squares are bounded in spatial L^(3/2), the bad and far squares have vanishing spatial L¹ by (3),(5), and the square of a three-term sum is at most three times the sum of squares. A family dominated by a uniformly integrable family plus a nonnegative term tending to zero in L¹ is uniformly integrable. The reference occupancies squared are uniformly integrable directly from their third moment.

**3. From local weak coupling to local factorial moments.** Let X_U,X_V be the two periodized unfolded point measures with the same uniform origin. For any fixed bounded microscopic window K, X_U(K) is bounded by the sum of a fixed number of consecutive bin occupancies with a uniformly distributed starting bin; the possible fractional shift within its bin only enlarges the number of bins by two. The square of this sum is bounded by that fixed number times the sum of the squares. The preceding spatial UI therefore gives uniform integrability of both X_U(K)² and X_V(K)². Crucially, preservation of unit mean intensity alone would not give this.

For each compact C¹ test g, the same-origin translation estimate in the cited tomography note gives E|X_U(g)−X_V(g)|≤C_g A E_R→0. For another such h, the difference X_U(g)X_U(h)−X_V(g)X_V(h) tends to zero in probability by tightness of each factor (bounded first intensity suffices). The local squared-occupancy UI just proved gives convergence of its expectation to zero. A continuous F supported on K×K can be approximated uniformly by finite sums g(x)h(y) with compact smooth cutoffs on a slightly larger K, for which the uniform second-moment bound controls the approximation. For ordered distinct indices subtract the diagonal test F(x,x); its first expectation is equal for both spectra by exact stationarity and unit intensity. This proves the statement on C_c(ℝ²) without presupposing a common full local weak limit. Finally choose F(x,y)=g(x)f(y−x) with smooth compact g, ∫g=1. Averaging the origin unfolds the x-coordinate and gives exactly P_U(f), respectively P_V(f), for N larger than the fixed difference support (a second distant period-image of the same original index then cannot contribute). This proves (2). The weak-law assertion is already part of the one-point coupling theorem under A E_R→0.

## Sharpness: independent obstructions

1. **Microscopic displacement.** With odd N take the regular j/N reference and, in the same basis, move each phase to 2⌊j/2⌋/N. This costs E_R≈R/N up to absolute constants, by the averaged cosine bound at distance 1/N and the fraction (N−1)/(2N) moved. For a fixed continuous test supported in (−1/2,1/2), f(0)=1, the reference P_V(f)=0. The target P_U(f)=(N−1)/N→1. This witnesses the critical scale for R≲N^(3/4).
2. **Rare pair spike.** With the same reference put the first b=⌊√N⌋ sites j=0,…,b−1 at zero and do not move the rest. Then E_R≤2√(b/N)=O(N^(-1/4)). The cosine lower bound gives E_R≳N^(-1/4) if R≳N^(3/4): a positive fraction of the b moved sites have d_j∈[b/(3N),b/N], on which R d_j≥1 for sufficiently large N. Nevertheless P_U(f)=b(b−1)/N→1 and P_V(f)=0. For R≫N^(3/4) the weaker o(R/N) holds, hence this spike is invisible to the weak local law. Fixing f as above avoids all ordinary neighboring grid pairs. In both constructions splitting coincident angles by distinct O(N^(-4)) shifts makes the target simple with the same limits; E_R changes by at most O(RN^(-4)). These are finite modifications of a comparison spectrum, not properties of the actual kicked family.

3. **Cubic reference moment.** Fix 2≤p<3 and choose (p−2)/(2(p−1))<s<1/4; this interval is nonempty exactly below p=3. In microscopic coordinates start from the integer grid, keep sites b,…,N−1, b=⌊√N⌋, but place the first b reference particles at x_j=j w/b (j=0,…,b−1), w=N^s. At most w+1 bins contain this cloud and each has O(1+b/w) points. Hence N⁻¹Σ v_i^p=O(1+N^(-1)b^p w^(1−p))=O(1). The reference has the *same* local weak and factorial pair limits as the regular grid: for any fixed difference radius C the new cloud internal pairs are O_C(b(1+b/w)), normalized o(1), and only O_C(1) unaffected grid sites near the seam can interact with it (cost O_C(b/N) or smaller). Removing the first b ordinary sites changes the original normalized local pair statistic by O_C(b/N). Similarly the uniform origin sees an altered local configuration on a region of mass O((b+w+1)/N). Collapse the b prepacked particles onto zero in the target. Choosing R=1, E₁²≤4π² b w²/N³=o(N⁻²) since 2s<1/2. Thus **even E₁=o(1/N)** and both echo conditions hold, but the spike contributes b(b−1)/N→1 against the same half-spacing test, whereas the reference cloud's contribution tends to zero. Infinitesimal simple splitting leaves the conclusions unchanged. Such examples for all 2≤p<3 also disprove lower power requirements by monotonicity on the normalized bin space. This sharpness concerns one scalar uniform reference moment hypothesis, not a claim that every reference needs a bounded third moment.

Thus a true benchmark echo test for the *pair* target needs a second resolution condition beyond weak convergence. It is not enough to assert that a local weak law automatically has convergent factorial moments.
