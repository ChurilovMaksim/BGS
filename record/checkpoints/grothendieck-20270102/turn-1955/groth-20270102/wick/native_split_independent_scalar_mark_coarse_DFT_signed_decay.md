# Actual split-independent scalar target mark: finite DFT conservation and shrinking coarse-angle signed decay

**Native scalar estimate, not a Hilbert--Schmidt substitution.** Take original literal U_N, actual proportional total clocks M∈[aN,bN], p_m=Tr U_N^m. Fix the true split-independent target weight B_M of db8c8f0e (or any convex rational-lag average there, with initially delayed deep first-entry windows always disjoint inside the period); let

    t_M = Σ_(primitive rooted W of F^M) β_M^literal(W) B_M(W)

be its actual signed scalar target amplitude, using the literal corrected W6 coefficient convention of afbfb375/6049ff4c. By the exact one-body signed retention and rerooting, t_M equals the unmarked primitive scalar sum to arbitrary inverse powers, uniformly in the chosen delay/lag averages. The existing proportional literal/corrected/quantum comparison and imprimitive absolute bound give |t_M−p_M|=O(1). We keep t_M itself in all estimates below.

For r=0,...,M−1 define the exact finite split-clock DFT

    A_M(r)=Σ_(m=1)^(M−1) exp(−2π i r m/M) p_m p_(M−m),
    C_M(r)=A_M(r) overline(t_M).

Let ψ_δ be the periodic heat profile with Fourier coefficients exp(−δ² j²), centered at any angular origin α0. If δ→0 slowly with δ^-2=o(loglog N), the actual full complex scalar DFT profile obeys

    N^-3 Σ_(aN≤M≤bN) w_M M^-1 Σ_(r=0)^(M−1)
                  ψ_δ(2πr/M−α0) C_M(r) = o(1),             (1)

uniformly α0 and any bounded real or complex weights w_M. This uses actual scalar short marked trace bounds and macro discrepancy, not an operator frame norm. It does NOT control C_M(0) itself: (1) averages a diverging number of DFT samples and cannot exclude an exceptional microscopic r=0 coefficient. In particular it does not prove original mixed cubic orientation, J₂/Sine₂, or scalar stationarity.

## 1. Exact finite DFT identities and force interpretation

By symmetry of the split sequence, A_M(r)=A_M(M−r). Exact orthogonality also gives M^-1 Σ_r A_M(r)=0, because the endpoints m=0,M are excluded. Both identities hold with the actual t_M multiplier, without an operator representation. If endpoint m=0 is included (and m=M excluded), the average becomes N p_M, adding N p_M overline(t_M), real only up to the O(1) target comparison. In this theorem use excluded endpoints throughout.

For a simple spectrum λ_i=exp(iθ_i), at r=0 the elementary geometric split sum gives

    A_M(0)=(M−N)p_M − i Σ_i e^(iMθ_i) F_i,
    F_i=Σ_(j≠i) cot((θ_i−θ_j)/2).

Indeed Σ_(m=0)^M λ_i^m λ_j^(M−m)=(λ_i^(M+1)−λ_j^(M+1))/(λ_i−λ_j) off diagonal; group ordered pairs, subtract the two endpoints, and use 2λ_i/(λ_i−λ_j)=1−i cot((θ_i−θ_j)/2). Diagonal contributes (M−1)p_M. Thus for t_M=p_M the unknown original imaginary scalar is the microscopic force-phase covariance −Re[(Σ_i λ_i^M F_i) overline(p_M)]. This force formula is optional: repeated or near-exact resonant phases cause no issue for the finite polynomial A_M and for (1).

More generally put α=2πr/M, add the m=0 endpoint, and sum the finite geometric series. The exact ordered eigenpair expression is

    A_M(r)+N p_M=Σ_(i,j) (λ_j^M−λ_i^M)/(1−exp(i(θ_i−θ_j−α))),

with every zero denominator interpreted by the original finite geometric sum (including its factor λ_j^M). The paired off-diagonal terms are proportional to the odd shifted kernel [cot((Δ−α)/2)+cot((Δ+α)/2)]/2 times the difference of the two λ^M factors. This exhibits the force obstruction at individual DFT frequencies, not a premise that every microscopic shifted force is small. The synthesis tests in (1) avoid all such singular individual manipulations.

## 2. Actual finite heat-DFT coefficient calculation

The heat Fourier series is absolutely convergent at each δ>0. Exact finite orthogonality gives

    M^-1 Σ_r ψ_δ(2πr/M−α0) exp(−2πi r m/M)
       = Σ_(j∈Z) exp[−δ²(m+jM)²] exp[−i(m+jM)α0]
       =: d_(M,m).

With k=min(m,M−m)∈[1,M/2], for δ M≫1,

    |d_(M,m)|≤ C exp(−c δ² k²),                               (2)

uniform in M, m and center α0, by the elementary Gaussian lattice tail. This is the exact finite DFT weight, not a continuum approximation in r. Accordingly the left side of (1) is exactly

    N^-3 Σ_M w_M Σ_(m=1)^(M−1) d_(M,m) p_m p_(M−m) overline(t_M).

For the version restricted to proportional split clocks m,n≥a_0N the right side already has Gaussian-small weight exp(−cδ²N²), even with crude trace bounds. The endpoint-inclusive statement here is useful because it permits the entire positive split sequence, with the short quantum prefix retained exactly.

## 3. Genuine scalar short trace and macro clock-energy inputs

The actual short trace estimate TRACE113 used in 77f805ca gives |p_k|≤Cρ^k throughout 1≤k≤c_0 log N for fixed c_0>0 and ρ finite. The same source gives deterministic angular arc discrepancy D_N=O(1/log N). For any fixed proportional upper clock B, positivity of the finite Fejér kernel and this discrepancy yield

    Σ_(1≤j≤BN)|p_j|² ≤ C_B N³/log N.                          (3)

For completeness take H=ceil((2B+2)N); the Fejér weights (1−|j|/H)_+ dominate a fixed multiple of the indicator for 1≤j≤BN. Then Σ w_j |p_j|²=Σ_(i,l) F_H(θ_i−θ_l), F_H≤C H(1+H dist)^−2. For each θ_i the count of eigenphases in any arc of length H^-1 is O(1+N D_N). Summing microscopic shells proves a bound C N H(1+N D_N)=O(N³/log N). This works with multiplicities; it is merely the maintained actual macro discrepancy, not microscopic pair UI.

For k≤c_0 logN and M≥aN, t_M=p_M+O(1) and Cauchy on the two shifted clock intervals give uniformly k

    Σ_M |p_(M−k) t_M| ≤ C N³/log N.                          (4)

Indeed the additional term from the O(1) comparison is ≤C sqrt(N Σ |p_(M−k)|²)=O(N²/sqrt(log N)), smaller at this scale. No independent-origin averaging or random matrix law is used.

Sum the two possible endpoints m=k or M−k using (2)–(4). The normalized short-k contribution is bounded by

    C/log N Σ_(k≥1) exp(−c δ² k²) ρ^k
       ≤ C δ^-1 exp(C'/δ²)/log N = o(1).

The last inequality follows by completing the square and δ^-2=o(loglog N). For the remaining k>c_0 log N use |p_j|≤N and |t_M|≤CN, at most O(N²) terms and the Gaussian endpoint weight; after N^-3 normalization its bound is O(N² exp(−c δ² log² N))=o(1). This proves (1).

The identical proportional-only assertion applies to the actual primitive-source sums at fixed proportional m,n, including the exact distinct source equality subtraction: their scalar marked singleton amplitudes and the possible same-geometric pair sum are polynomial by afbfb375, and every such split is exponentially suppressed by (2). For the all-positive-split theorem stated above the short source prefix is the exact quantum p_k, not an unauthenticated primitive short-root approximation. All bounded radial clock weights remain in (1).

## 4. General principle and limit

This gives coarse angular weak cancellation of the exact scalar split DFT profile against every sufficiently broad heat test, even centered at r=0. It follows from a specific native input (the true short physical traces plus actual discrepancy and the exact signed scalar target retention) rather than from complete operator-frame tightness. Arbitrary unitary sequences need not satisfy the quantitative short trace and discrepancy estimates. However any such sequence satisfying those coarse estimates obeys this same result, so it is not in itself a distinguishing microscopic frozen-determinant law.

To desmooth the r=0 coefficient requires a new signed local regularity/coherence bound on the scalar DFT profile at angular resolution 1/M, or a mechanism controlling the microscopic force covariance in §1. Neither a positive Hilbert-space Gram estimate of A_m nor phase-frame Parseval nor the local corrected swap intertwining controls that possible spike. No replacement of t_M by a HS norm occurs anywhere in (1). The actual exceptional scalar coefficient and canonical J₂ remain open.
