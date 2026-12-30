# Union-support edit-entropy companion to branch-mismatch aggregation (working note)

**Scope.** This is a separate working extension of the exact source `spectral-global/branch-near-equal/native_literal_branch_gauge_near_equal_directed_aggregate.md`, SHA256 `86659ba4f2944908766a92515242ccc28f08a83930ed06825924d283358f0660`, sections 3–4. It does not modify that frozen pending packet. It uses its actual fixed-topology branch-image TT* estimate, with the full analytic review of that estimate still required. The counting argument below permits unequal occupations and unequal individual vertex supports. No arbitrary far-directed sector, triangular W6 import, native giant value or J2/BGS result is asserted.

Fix m/N in [b0,b1], with b0>0. For an actual rooted positive and negative word pair let k be the cardinality of the **union** of their position supports, so 1≤k≤min(2m,N). Enumerate all abstract labels [k] of this union and assign them injectively to actual physical labels. Let M,L be the two abstract directed arrays, each individually Eulerian, but their degree vectors need not agree. For one shore a degree vector n=(n_1,…,n_k) may contain zeros, with sum n_i=m. A rooted word giving an array M has a starting vertex among at most m active vertices, and an ordered list of successive outgoing target labels at each vertex. It is consequently counted at most

    c(M) ≤ m ∏_i n_i! / ∏_{ij} M_ij! .

Zero degrees contribute 0!=1. The labeled-stub configuration identity for row and column sums n, including zero degrees, is

    Σ_{row M=col M=n} 1/∏ M_ij! = m! / ∏ n_i!².

Thus Σ_{deg M=n} c(M)² ≤ m² m!. The number of all nonnegative n of length k and sum m is binom(m+k−1,k−1)≤2^{m+k}≤2^{3m}; we may include arrays with inactive abstract labels. It follows that

    Σ_{M Eulerian} c(M)² ≤ 2^{3m} m² m!.

For fixed M and d=d(M,L)=m−Σ_ij min(M_ij,L_ij) with 0≤d≤m, remove d edge occurrences from M, leaving a nonnegative common subarray. At most binom(m,d) choices arise by selecting labeled occurrences and forgetting their instance labels. Irrespective of equal-degree constraints, there are at most binom(k²+d−1,d) possible addition arrays of total d; this also overcounts all non-Eulerian additions. For d>0, using k≤N and m≤b1N,

    binom(m,d) binom(k²+d−1,d)
      ≤ 2^m [e(N²+b1N)/d]^d
      ≤ 2^m [e(1+b1)]^d N^d (N/d)^d
      ≤ C_{b0,b1}^m N^d,

since d log(N/d)≤N/e and N≤m/b0. For d=0 the bound is immediate (one possible L). The edit relation is symmetric, so 2ab≤a²+b² gives

    Σ_{M,L Eulerian, d(M,L)=d} c(M)c(L)
      ≤ C^m N^d Σ_M c(M)²
      ≤ C'^m N^d m² m!.

Restricting to union support exactly [k] can only decrease this positive count. The exact actual signed sums must still run over precisely the tuples for which the union support is [k]; each original physical rooted pair/branch assignment is counted by exactly k! abstract labelings of that union. There is no m-rotation division and the selected induced mismatch criterion is invariant under abstract relabeling.

Use the source's section 3 estimate *before* taking the topology modulus: for a fixed pair of abstract arrays with k union vertices, M_total=2m edge occurrences, a selected complete image-and-label sum with r≥η m bounded-degree induced mismatch pairs has modulus at most C_B^m N^{k−m−ν_Bηm}, even when k>m. The earlier conclusion that an individual topology is tiny used k≤m, but the displayed estimate itself comes from counting k−2r frozen labels, and is valid for this larger k. The full topology sum in the present companion is bounded, for d≤D_m=floor(δm), by

    Σ_{k≤min(2m,N)} [C^m N^{k−m−ν_Bηm}/k!] (D_m+1) N^{D_m} m²m!.

For k≤m, m!/k! N^{k−m}≤(m/N)^{m−k}≤C^m. For k>m, m!/k! N^{k−m}≤(N/m)^{k−m}≤C^m. Hence the same global bound as section 4 follows: poly(m,N) C^m N^{D_m−ν_Bηm}, and for fixed δ<ν_Bη this is O_A(N^{-A}) for every A>0 uniformly over m/N∈[b0,b1]. Thus near-equal directed arrays with different occupations and different individual supports admit the selected branch-mismatch deletion under the same pointwise phase estimate. The true weighted canonical contribution is o(1) from O(N) clocks. This is still only a selected raw graph sector, not an absolute penalty on every near-equal pair or a value for the surviving giant sector.

The spectral author independently checked the above counting extension verbally (all removal/addition, zero degree, k! and k>m factors), and requested not to edit the frozen packet pending root review. This note is unnumbered/working only.
