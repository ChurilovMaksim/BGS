# Literal phase-image rigidity and complete near-equal-directed branch-mismatch aggregation

**Actual physical raw pair scope.** All sufficiently large odd N, fixed literal τ=10^-80, exact plane-kernel four-image expansion and ordinary midpoint symbol. Sections 1–3 give the phase-image rigidity and a selected signed-sector estimate for an imposed graph topology with exact distinct position labels. Section 4 is the complete combinatorial aggregation over all equal and sufficiently near-equal directed arrays with same occupation vectors, including giant supports, on the true m~N canonical clocks. No restriction on maximum degree away from selected mismatch endpoints. This is not deletion of arbitrary giant topologies or automatic transfer to the triangular W6 matched residual, and not the full unmarked pair value or J2.

## 1. Analytic four-image rigidity at literal time

Use `fixed_power_plane_comb_flatness.md` and `four_branch_parametrix.md`: the exact plane phase F=F0+G(τ) has real Hamilton--Jacobi equation \(S_t=g(X,S_X)/(2\pi)\), \(S^0=-(3X^2-2XY+3Y^2)/8\). Set \(\theta=(Y-3X)/4\), and write \(g(X,\theta)=A(X)+B(X)\cos(2\pi\theta-\alpha)\), \(B=r(X+1/2)/100\). The largest positive X harmonic of B is n=8 with coefficient −1/400, hence \(g_{8,1}=c=-e^{-i\alpha}/800\ne0\). Here mode labels (n,b) mean e(nX+bθ), with e(z)=exp(2πiz).

The phase correction solves \(G_t=g(X,\theta+G_X)/(2\pi)\), G(0)=0, with \(G_X\) taken at fixed Y. Its Taylor coefficient of order d has Fourier support contained in d-fold sums of original modes. This follows by expanding the analytic exponential of each bG_X in the equation and induction on t-order. To reach the extreme mode (8d,d), every factor must be (8,1). Its coefficient is therefore computed exactly by the one-monomial HJ problem with score \(c z\), \(z=e((29X+Y)/4)\). Writing \(G=H(tz)\) and u=tz gives \(H'(u)=a\exp(-K uH'(u))\), where a=c/(2π), K=29π². Formal inversion of \(w e^w=Ka u\) by Lagrange gives

\[
 [u^d]H=\frac{(-d)^{d-1}K^{d-1}a^d}{d\,d!}\ne0.
 \tag{1}
\]

This applies to d=1,2,4. The endpoint Fourier frequency \(v_d=(29d/4,d/4)\) first occurs at order d; its reversed endpoint frequency has second harmonic label 29d, so is absent through order d.

For explicit literal-time control: the finite symbol bound Σ|c_{nb}|≤52, |n|+|b|≤10 (the slightly enlarged 10 bound also covers the extreme mode) on a complex strip of width .01 gives |g|<110, and the characteristic vector field (-g_p,g_x)/(2π) and its first derivative bounded by 10^5 and 10^7 respectively, by direct Fourier summation. Choose the endpoint strip |Im X|,|Im Y|≤.002; for initial a within radius 10^-5 of X, θ=(Y−3a)/4 has |Im θ|≤.002+3·10^-5/4<.003, safely inside the input .01 strip even after the indicated flow displacement. On the fixed complex time disk |t|≤T=10^-12, Picard contraction for the characteristic ODE on a ball of radius 10^-4 gives displacement ≤10^-7, derivative error O(10^-5); the first-coordinate implicit inverse is a contraction in that radius 10^-5 about X. These bounds are uniform in real endpoints and preserve analyticity. Thus |G_t|≤100 on this time disk by the HJ equation, |G|≤100T, and the phase correction is 4-periodic in each endpoint by the exact original gluing. Cauchy on the time disk yields remainder at t=τ after order d bounded by \(100T(\tau/T)^{d+1}/(1-\tau/T)\). Divided by τ^d this is <10^-29 for d≤4. Direct bounds 3<π<4 in (1) give each |[u^d]H|>10^-10 for d=1,2,4. Hence

\[
 |\widehat G(v_d)|>|\widehat G(v_d^{\rm swap})|\quad(d=1,2,4)
 \tag{2}
\]

at literal τ, indeed with strict lower margin a fixed multiple of τ^d. This uses complex-time characteristic analyticity only on the stated tiny disk, not a time-asymptotic inference. The exact action is the same HJ phase by uniqueness, not an approximation to the exact kernel.

Let signed image multiplicities on an unordered pair of distinct vertices be c_{ij,r}, c_{ji,r}∈Z, r=0,1,2,3 (positive occurrences minus conjugate occurrences). The phase images satisfy exactly G_r(X,Y)=G_0(X,Y+r). Thus for residue d mod 4 put C_{ij,d}=Σ_r c_{ij,r}i^{dr}, and similarly reverse. The two mixed Fourier coefficients of the net phase at v_d and v_d^swap are obtained by multiplying (C_{ij,d},C_{ji,d}) by the 2×2 matrix with diagonal \(\widehat G(v_d)\) and off-diagonal \(\widehat G(v_d^{swap})\), because 29d≡d mod 4. The matrix is invertible by (2). The bare quadratic has only constant mixed derivative, so cannot cancel a nonzero-frequency mixed coefficient of G. Residues 1 (and conjugate 3 for real integer counts), 2 and 0 (d=4) recover the entire finite Fourier transform on four images. Therefore **any** nonzero signed branch imbalance on this unordered pair makes its two-variable mixed derivative nonidentically zero. This statement remains true at arbitrary multiplicities, with no dominance of first-order terms times global count: the exact residue-wise spectral coefficients are used first. Edges to frozen vertices and loops on either variable are one-variable functions and cannot cancel this mixed witness.

For loops alone, G_r(X,X) has input harmonic b with diagonal frequency n−b/2. Parity separates b even and odd. At order one, frequency 9 is the p-independent n=9,b=0 score (nonzero from r sin term); frequency 17/2 is uniquely n=8,b=−1, nonzero. At order two, the b=−2 extreme n=16 gives frequency 17 with the same one-monomial calculation at b=−1,n=8: a=−e^{iα}/(800·2π), K=−35π², so its order-two coefficient −Ka²/2 is nonzero; b=0 terms at order two cannot reach 17 because g_p in the second HJ derivative requires at least one p-mode and b=0 then requires both b=±1, n≤8 each. Thus in the even-residue real 2-vector (C_0,C_2), frequencies 9 and 17 give a triangular leading matrix with nonzero τ and τ² diagonal witnesses; in the odd-residue complex vector (C_1,bar C_1), 17/2 gives an invertible real-linear leading map. Higher-order errors are dominated by the same uniform time Cauchy bounds (for even matrix rescale the first and second rows by τ and τ²). Consequently no nonzero signed four-image loop count gives a loop G combination affine in X. This loop statement is **alone**; other one-variable factors can cancel it and there is no general loop-only deletion claim.

## 2. Uniform two-variable signed summation for bounded-degree mismatch pairs

Fix a positive edge-incidence bound B. For an unordered active pair with at most B incident occurrences per vertex, the possible signed integer branch vectors are a finite set. Every nonzero mismatch phase H(X,Y) on the pair has nonidentically-zero analytic mixed derivative by §1. On a fixed real endpoint box, compactness of this finite family and the local analytic sublevel bound give common constants C_B,β_B>0 for area{|H_XY|≤ε}≤C_B ε^β_B. For self-contained justification, at each point some derivative of H_XY has finite nonzero order by analyticity; choose a coordinate direction with nonzero corresponding directional derivative, cover the compact box by finitely many neighborhoods retaining the margin, and apply the one-dimensional derivative sublevel inequality on parallel line slices. Degree bounds ensure uniform analytic derivatives of each H. This argument also applies if a nonzero constant bare term is present.

Let the pair kernel be \(T(X,Y)=N^{-1}a_N(X,Y)e(NH(X,Y))\) on the true grid, with a_N product of exact strip-bounded positive or conjugate plane amplitudes on internal edges. Its derivatives through fixed order are uniformly bounded for B fixed. Then \(\|T\|_{op}\le C_B N^{-\nu_B}\) for some ν_B>0. To check aliases: take ε=N^-1/16 and partition the endpoint square into rectangles of side c_B ε. The rectangles meeting {|H_XY|≤ε} lie within {|H_XY|≤C_Bε}; their total grid area ≤C_B ε^β_B by Lipschitz comparison to area (N^-1≪ε). Their Hilbert--Schmidt norm contribution ≤C_B ε^{β_B/2}. On each other rectangle, H_XY has fixed sign and |H_XY|≥ε up to a fixed constant. Short row-coordinate width bounds row phase differences' y-derivative <1/2 (no integer alias). The standard discrete TT* summation-by-parts bound of `four_branch_parametrix.md` §6, with denominator reciprocal variation O(ε^-2/|X−X'|), gives per-rectangle operator norm at most C_B ε^-1√(log N/N). Summing O(ε^-2) rectangles gives C_B ε^-3√(log N/N). Thus the asserted positive power follows. Arbitrary one-variable external factors and diagonal label masks are admissible by multiplication on the left/right of this kernel; no derivatives of them are taken.

## 3. Exact whole selected sector for a specified topology, including global distinctness

Take a fixed signed physical graph topology with M edge occurrences on k incident vertices, each vertex assigned a distinct position label. Fix canonical sampled representatives X=x/N∈[0,1) on every vertex, then expand the exact 4^M edge images. Selection refers to these image labels in that exact convention, not a separately gauge-independent classification. Retain all branch assignments having at least r disjoint mismatch pairs between bounded-degree vertices, forming an induced matching in the **full underlying edge graph** (not just the difference graph). The pairs may depend on the branch assignment, chosen by a deterministic tie rule. If the subgraph of mismatches whose endpoints have total incidence ≤B has ≥ηM edges, greedy induced matching gives r≥c_{B,η}M: deleting the endpoints and full neighbors of a chosen pair deletes only O(B²) eligible mismatch edges. Loops do not contribute to eligible pairs.

For one branch assignment freeze all k−2r other labels. The external incident edges are one-variable row/column factors with scaled modulus bounded by C^M, and no edges connect separate active pairs. All scaled pair kernels thus form a tensor product from right endpoints to left endpoints. Exact distinctness from the frozen labels and within each side is enforced by diagonal projections. For the cross-side distinctness use an auxiliary iid binary coloring σ of the N physical labels: on individually distinct x=(x_1,...,x_r), y=(y_1,...,y_r),

\[
 1_{\{x\}\cap\{y\}=\varnothing}=4^r\mathbb E_\sigma\left[\prod_j1_{\sigma(x_j)=+}\prod_j1_{\sigma(y_j)=-}\right].
\]

This is an exact auxiliary identity, not a randomization of the physical matrix. If disjoint the event has probability 2^-2r; otherwise impossible. For each coloring the remaining masks are simply row/column diagonal projections and cannot increase the operator norm. The external amplitude vectors have norms ≤C^M N^{r/2}; insert the tensor product of pair operators in §2 and restore its N^r normalization. Summing frozen labels absolutely then yields C^M N^{k-M/2-ν_B r}, after including all edge prefactors N^-M/2 and all 4^M branches (each internal factor bounded uniformly; 4^r included in C^M). Thus for an actual specified topology with k≤M/2 and r≥η' M, its complete selected branch-mismatch sum is at most

\[
 C_{B}^M N^{-\nu_B\eta' M},
\]

superexponentially small. A union of topology families is admitted only if its actual logarithmic cardinality is below the available exponent, e.g. ≤exp(o(M log N)). This proves deletion for that specified signed sector, not just individual phase terms. The full graph partition entropy at m~N is much larger and balanced image histograms/loop-only mismatches and arbitrary graph topology unions remain uncovered. No total J2 conclusion is made.

## 4. Complete aggregation over equal and near-equal directed arrays on the actual canonical clocks

Let \(m/N\in[b_0,b_1]\), with fixed \(0<b_0<b_1<\infty\) (in particular the full original squared-tent band). In the actual raw expansion

\[
 |\operatorname{Tr}U^m|^2=\sum_{x,y\in(\mathbb Z/N)^m}\prod_{a=0}^{m-1}U_{x_a x_{a+1}}\overline{U_{y_a y_{a+1}}},\qquad x_m=x_0,\ y_m=y_0,
\]

write M,L for the positive and negative directed edge count arrays. Restrict first to identical vertex occupations n_i on both shores; in particular each array has the same positive row and column sums n_i on its common support of k vertices, Σn_i=m, k≤min(m,N). Their edit distance is

\[
 d(M,L)=m-\sum_{ij}\min(M_{ij},L_{ij})=\tfrac12\sum_{ij}|M_{ij}-L_{ij}|.
\]

Fix B≥1 and η>0. Within the exact four-image expansion, retain all branch assignments having an induced matching of at least ηm unordered distinct-vertex pairs in the **full underlying edge union** such that each pair has nonzero signed branch imbalance and both endpoints have total directed incidence at most B. The canonical sampled representatives are used as in §3. The condition is invariant under relabeling of abstract vertices and root rotations. No restriction on degrees away from these selected endpoints is made. For example, a linear number of mismatched unordered edges whose endpoints have degree bound B suffices with the matching loss depending only on B, as proved in §3.

There is a ν_B>0 from §2. Choose any fixed \(\delta\ge0\) with \(\delta<\nu_B\eta\), and retain directed arrays with \(d(M,L)\le D_m=\lfloor\delta m\rfloor\) (δ=0 is the equal-directed case). We prove that the *entire* so-selected raw signed branch sector satisfies, uniformly on the stated m/N band,

\[
 |T_{N,m}^{\mathrm{sel}}|\le \operatorname{poly}(m,N) C_{B,b_1}^{m}N^{D_m-\nu_B\eta m}=O_A(N^{-A})\qquad\text{for every fixed }A>0.
 \tag{4}
\]

No growing k cutoff occurs in (4). In particular the normalized canonical squared-tent contribution of this genuine physical branch sector is o(1), in fact arbitrary inverse polynomial. Here T^{sel} is defined in the exact original finite entry-product expansion, not in the lifted periodic-root or triangular determinant representation.

### 4.1 Rooted word count and degree-configuration identity

For an abstract labeled connected Eulerian count matrix M on [k] with degrees n=(n_1,…,n_k), let c(M) be the number of rooted cyclic coordinate words giving this M, including periodic words. Give each vertex its ordered list of successive outgoing target labels in one traversal. A rooted word is uniquely recovered by this list system and its starting vertex: successively use the next unused list entry at the current vertex. This is an upper counting map even if some list systems fail to make a complete Euler tour. Consequently

\[
 c(M)\le k\prod_i\frac{n_i!}{\prod_j M_{ij}!}\le m\prod_i\frac{n_i!}{\prod_j M_{ij}!}.
 \tag{5}
\]

No division by m rotations is made; repetitions are included. Equivalently this follows from the rooted BEST formula of TRACE088 via its last-exit arborescence upper bound. Disconnected matrices can be included with c=0. Both rooted factors are counted independently in the trace square.

There is an exact positive configuration enumeration, with n fixed:

\[
 \sum_{\substack{M\ge0\text{ integral}\\ \operatorname{row}M=\operatorname{col}M=n}}
          \frac1{\prod_{ij}M_{ij}!}=\frac{m!}{\prod_i(n_i!)^2}.
 \tag{6}
\]

For proof, give vertex i n_i distinct outgoing and n_i distinct incoming stubs. There are exactly m! bijections from all outgoing to all incoming stubs. The number realizing M is \(\prod_i(n_i!)^2/\prod_{ij}M_{ij}!\): first choose at each vertex which outgoing stubs are assigned to each destination (row multinomial), then order the assigned stubs against the distinct incoming stubs at each destination. This allows loops and all parallel edges. Divide by the common factorial numerator. From (5),(6), since every entry factorial is ≥1,

\[
 \sum_{\deg M=n} c(M)^2
 \le m^2\prod_i(n_i!)^2\sum_{\deg M=n}\frac1{\prod_{ij}(M_{ij}!)^2}
 \le m^2 m!.
 \tag{7}
\]

This is the topology-entropy compensation that is lost if the positive and negative topology families are counted independently. In particular no asymptotic Stirling approximation and no bound on the maximum n_i is required.

### 4.2 Near-equal edit relation with the same occupations

Fix M with degrees n and an integer d≥0. Any M' at edit distance exactly d is obtained by removing d directed edge occurrences from M, and adding d edge occurrences with precisely the removed outgoing/incoming degree deficits. The number of possible removal subarrays is at most \(\binom md\) (choose labeled occurrences, forget instance labels); for fixed deficits there are at most d! distinct addition arrays, by the same labeled-stub matching interpretation of (6), now with possibly unequal outgoing and incoming counts of total d. These are upper counts, allowing even choices whose actual edit distance is less than d, which does not harm the bound. Therefore the exact-distance relation on the set of matrices with degrees n has maximum degree ≤\(\binom md d!\le m^d\). It is symmetric. Apply 2ab≤a²+b² on that finite relation:

\[
 \sum_{\substack{\deg M=\deg L=n\\d(M,L)=d}}c(M)c(L)
 \le m^d\sum_{\deg M=n}c(M)^2\le m^{d+2}m!.
 \tag{8}
\]

This includes d=0 (M=L) exactly, not a random partner model. Summing d=0..D_m costs at most \((D_m+1)m^{D_m}\). The edit bound uses equality of both degrees; no unrestricted unequal-occupation enumeration is claimed.

### 4.3 Return to the exact physical label sum before modulus

For each abstract pair of arrays on support size k, and each actual assignment of k distinct position labels, the two rooted word multiplicities are precisely c(M)c(L). The product of actual matrix entries is commutative in the edge occurrences on each shore. One can expand the branch images using a fixed indexing of the M_{ij},L_{ij} occurrences per edge; their multiplicities for each branch count are independent of the chosen rooted tour order. The selected mismatch condition depends only on these branch counts and graph topology. Thus the product of rooted multiplicities factors out of the signed label-and-image sum. Each original physical rooted pair with an image assignment is counted exactly k! times by all abstract labelings [k] of its common support, regardless of automorphisms or proper periodicity. Dividing by k! is valid also for the specified branch subset (its matching-existence criterion is relabel invariant). No additional m² or m^{-1} rotation factor is introduced.

Apply §3 to the fixed abstract graph pair with M_total=2m and r≥ηm. Its selected **whole** image-and-label sum has modulus ≤C_B^m N^{k-m-ν_Bηm}, where the 4^{2m} branches and all coloring/projection costs are absorbed into C_B^m; if no assignment qualifies the sum is zero. This applies before summing graph topologies, not after taking absolute values of individual label paths. Sum (8) over degrees (there are \(\binom{m-1}{k-1}\le2^m\) positive degree compositions), over d≤D_m, and divide by k!:

\[
 |T_{N,m}^{\mathrm{sel}}|
 \le \sum_{1\le k\le\min(m,N)}
  \frac{C_B^m N^{k-m-\nu_B\eta m}}{k!}\;2^m\,(D_m+1)m^{D_m+2}m!.
\]

Since \(m!/k!\le m^{m-k}\le (b_1 N)^{m-k}\), factorial topology entropy is canceled by the physical label normalization N^{k-m}. Also \(m^{D_m}\le\max(1,b_1)^m N^{D_m}\), and ≤N possible k. The displayed estimate gives (4), uniformly in m~N; the strict gap \(\nu_B\eta-\delta>0\) absorbs fixed exponential constants and the polynomial m²(D_m+1)N. Since the canonical band is only O(N) clocks and its weights bounded, its physical normalized signed sub-sum vanishes to arbitrary inverse power.

This does not assert that the selected sector contains most of the raw signed mass. It says all its equal/near-equal directed topologies, every admissible global degree histogram and common physical label assignment, and many image mismatches can be summed together with no assumed randomization. Perfectly matched image counts and unmatched arrays with larger edit distance remain, as do unequal vertex occupations and mismatch families with few independent active pairs. Per TRACE088 the complete equal-directed raw graph sector is positive and can be exponentially large; the present theorem deletes a **signed image sub-sector** of it rather than contradicting that fact. Raw position graph images are not the triangular projected primitive W6 strata; a transfer of the deleted mask into that different representation is not assumed. No full BGS or J2 conclusion is made.
