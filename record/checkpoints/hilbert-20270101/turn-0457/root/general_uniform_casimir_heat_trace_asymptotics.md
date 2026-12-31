# A uniform edge-partition estimate for the complete class heat trace, with sharp crossover and derivative

Let
Z_N(a)=sum_{λ_1≥...≥λ_N, λ_i∈Z} exp[-a C_λ/N],
C_λ=sum_j [λ_j²+(N+1−2j)λ_j].
This is the actual full central unitary Brownian heat trace: at physical unitary Brownian time t with E B_t=e^(−t/2)I, the class heat operator eigenvalues are exp[−(t/2) C_λ/N]. Thus Z_N(t) is its squared Hilbert-Schmidt norm, not the group heat trace weighted by representation dimensions. The standard Weyl alternant/Casimir derivation is supplied in the companion global-TV theorem. No physical kicked-map spectrum is replaced by CUE here.

**Theorem.** There is an absolute C such that for every N≥2 and 0<a≤1 with aN≥1,
|log Z_N(a)−π²/(3a)| ≤ C[1+log(1/a)+1/(Na²)].                (1)
In particular if a_N→0 and N a_N→∞, then
log Z_N(a_N) ∼ π²/(3a_N),     −(d/da)log Z_N(a)|_{a_N} ∼ π²/(3a_N²).    (2)
For a_N→a∈(0,∞) one has the exact crossover
Z_N(a_N) → (sum_{m∈Z} e^(−a m²)) ∏_{j≥1}(1−e^(−a j))^(−2).          (3)
For a_N→∞ the heat trace tends uniformly to 1 (already in the global-TV companion). The same free-energy leading estimate (1) holds without summing the determinant shifts, by restricting to zero *middle weight* (not zero total charge); this is a mathematical subseries assertion, not a claim about a rotated ergodic law.

This derivation uses only edge differences of integer highest weights, without a local CLT or Poisson conditioning for the equality of particle/hole counts. For the ordinary class heat trace at spacing-one age s the parameter is a=2π²s/N, yielding log trace ∼N/(6s); for its squared Hilbert-Schmidt norm the parameter doubles to 4π²s/N, yielding N/(12s). This agrees with the separate fermionic partition proof, with its time convention. The quantitative joint-regime error and derivative are the new scoped calculation here. The fixed positive a formula (3) is already the torus case of Thibaut Lemoine, Large N behaviour of the two-dimensional Yang–Mills partition function, arXiv:1911.07010v2, Theorem 1.1(ii), printed p.3, DOI 10.1017/S0963548321000262, with area T=2a and q=e^(−a); §1.3 credits Douglas eq. (3.2) for earlier informal expression. Equation (3) is reproved here only for a unified self-contained edge estimate, not claimed novel.

## 1. Edge-difference factorization and uniform upper bound

Write k_i=λ_i−λ_{i+1}≥0, 1≤i<N, and m=λ_h with h=floor((N+1)/2). For any k the different m∈Z represent all determinant shifts exactly once. Set j_i=min(i,N−i), and b(k) to the mean of the unique weight of that difference profile with λ_h=0. The elementary discrete summation and Jensen give

C_λ/N = (1/N)sum λ_j² + sum_i i(N−i)k_i/N
       ≥ (m+b(k))² + sum_i j_i(1−j_i/N) k_i.              (4)

For any real b, sum_m exp(−a(m+b)²)≤2+sqrt(π/a) (choose nearest integer and compare both tails to the Gaussian integral). Summing each k_i geometrically therefore yields
Z_N(a)≤(2+sqrt(π/a))∏_{i=1}^{N−1}(1−exp(−a j_i(1−j_i/N)))^−1.    (5)

Let F(x)=−log(1−e^(−x)); F is positive decreasing and |F'|=(e^x−1)^−1. For 1≤j≤N/2,
0≤F(a j(1−j/N))−F(aj)≤(a j²/N)/(e^(a j/2)−1).
There are at most two indices with j_i=j. By splitting at j≈1/a and using elementary geometric tail sums or integral comparison,
sum_{j≥1} j²/(e^(a j/2)−1)≤C/a³ for 0<a≤1.
Consequently
log Z_N(a) ≤ 2 sum_{j≥1} F(aj) + C[1+log(1/a)+1/(Na²)].    (6)

## 2. Matching lower bound with canonical determinant shift fixed at zero

Restrict to λ_h=0 (no determinant-shift sum) and independent edges with j_i≤J=floor((N−1)/2), excluding the single central difference for even N. This is precisely two separate nonnegative difference lists of length J, one on the left and one on the right, with zeros elsewhere. For each profile the weight lies above the product geometric weights exp(−a∑j_i k_i) times exp[−a(1/N)∑λ_j²], because i(N−i)/N≤j_i. Thus
Z_N(a) ≥ exp(2 sum_{j≤J}F(aj)) E exp[−a Q],
Q=(1/N)sum_j λ_j²,                                               (7)
where the two edge lists are independent with geometric k_j of mass (1−e^(−aj))e^(−aj k_j) for k_j≥0. On either edge, the nonzero absolute λ profiles are cumulative sums ∑_{j≥i}k_j (with sign − on right). This statement is exact for odd N; for even N the excluded center leaves two zero middle entries, which is harmless.

To estimate E Q, extend the independent list to infinitely many j (not increasing the accuracy of the claim, just a positive upper bound). Let μ_j=1/(e^(aj)−1). The variance of k_j is μ_j+μ_j². The expected squared mass on a single edge satisfies
sum_{i≥1} E (sum_{j≥i}k_j)²
= sum_i (sum_{j≥i} μ_j)² + sum_j j(μ_j+μ_j²).                    (8)
For 0<a≤1, the first sum is ≤C/a³: monotonic integral comparison gives
sum_{j≥i} μ_j ≤ μ_i + (1/a)F(ai).
Here ∑ μ_i²≤a^−2∑ i^−2, and ∑ F(ai)²≤C/a because the positive decreasing function F(x)² is integrable on (0,∞), having only log²(x) near zero and exponential tails. The second sum is ≤C/a³: for j≤1/a use μ_j≤1/(aj), giving O(a^−2(1+log(1/a))); for larger j use μ_j≤C e^(−aj) to get O(a^−2). Therefore E Q≤C/(N a³), and convex Jensen in (7) gives log E exp(−aQ)≥−C/(Na²).

Since J≥N/2−1, the missing product log tail ∑_{j>J}F(aj)≤C e^(−aN/2)/a when aN≥2; on 1≤aN≤2 a split at x≈1 suffices with O(1/a). Both bounds are O(1/(Na²)) for aN≥1 (use boundedness of x e^(−x/2)). It follows that
log Z_N(a) ≥ 2 sum_{j≥1}F(aj) − C/(Na²).                         (9)
The same estimate holds for the restricted zero-middle-weight subseries, since (7) was restricted to it; (6) still bounds that subseries from above.

Finally F decreases, ∫₀∞ F(x)dx=∑_{l≥1}1/l²=π²/6 by the positive exponential expansion. The discrepancy between a∑_{j≥1}F(aj) and this integral is at most ∫₀^a F(x)dx=O(a[1+log(1/a)]), by the upper and lower rectangles. Combining (6)–(9) proves (1).

## 3. Derivative and exact fixed-age crossover

The function log Z_N is convex and differentiable at every a>0, by finite-N absolute convergence of Gaussian sums. For any fixed δ in (0,1), convex difference quotients at (1−δ)a_N,a_N,(1+δ)a_N bound its derivative. Under the scaling in (2), (1) implies that each quotient divided by a_N^−2 tends to the corresponding quotient of b/a with b=π²/3. Taking δ↓0 proves the derivative asymptotic without differentiating an uncontrolled error. This is an averaged Casimir statement for the Gibbs heat trace, not individual-source Fisher saturation.

For a_N→a>0, retain a finite edge range j_i≤J, with N>2J. For any fixed profile k on these finite edges and fixed middle shift m, C_λ/N→m²+sum_i j_i k_i. Indeed all but O(J) entries equal m, the exceptional values are bounded for the chosen profile, and i(N−i)/N→j_i. The Gaussian m-sum can be taken to the limit uniformly after fixing k, or by absolute convergence using (4) and the bounded shifted means. Since j_i(1−j_i/N)≥j_i/2, summation over k on the finite edge range is dominated by fixed geometric weights, times a uniformly bounded shifted m-sum. For profiles with a nonzero k_i at j_i>J, sum the same (4): their total contribution is at most a fixed Gaussian bound times the all-edge geometric product for j≤J times [prod_{j>J}(1−e^(−a j/4))^−2−1], uniformly in N and sufficiently large N along the sequence. This vanishes as J→∞. Thus the limit is the sum over independent finite-support left/right profiles and m, i.e. (3). The explicit clock upper and matching TV rates at physical u→∞ follow from the earlier companion, and are not claims about bounded microscopic true BGS convergence.
