# Actual microscopic log-determinant covariance: diagonal and a disjoint signed protected sector

4 December 2026. Preserve literal U_N, τ=10^-80, odd N, and h=(2πN)^−1. For fixed s,t>0 put σ=s+t and use the analytic centered branch
  Z_{N,s}(α)=log det(I−e^(−s/N+iα) U_N),  α uniform on [0,2π].
Its actual complex covariance is
  E Z_{N,s} conjugate(Z_{N,t}) = Σ_{m≥1} e^(−σm/N)|Tr U_N^m|²/m².
The corresponding real log-modulus covariance is half of this because positive Fourier frequencies give E Z_{N,s}Z_{N,t}=0. We evaluate two DISJOINT physical contributions to this full covariance, not the whole signed remainder. The proof is analytic and not Lean-certified.

## 1. Exact input and which orbit diagonal is being counted

Use the exact odd sector identity in [odd trace and algebraic rigidity](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), §§6–8, and the analytic contour product in [Gaussian cocycle and modulus](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md), equations (4.8),(5.11). These supply, for all sufficiently large odd N and all m≥1 with one threshold,
  Tr U_N^m = Σ_{x∈Fix Ψ^m} β_{N,m}(x),
  β_{N,m}(x) = ζ_N^m ω_{m,N}(x) λ^(−m/2) (Γ_h(x,m)+R_h(x,m)).
Here |ω|=1, Γ_h=∏_{j<m} γ_h(Ψ^j x) and R_h=Tr ∏_{j<m} B_h(Ψ^j x) with B_h the trace-class complementary cocycle of (5.7)–(5.11). All these closed-sector values are unchanged under cyclic re-marking. This is the FULL exact sector, not only the dominant Γ_h term. The maintained source [classical trace and pair diagonal](../spectral_research/proofs/research_continuation_2026_10_20/classical_trace_and_pair_diagonal.md), §§3–4 establishes the unweighted classical trace sum and the exact same-orbit counting for the dominant term; the exact full-sector re-marking adds R_h without changing the multiplicity argument. For x of least period d(x)|m, there are d(x) choices of y on the same closed orbit, so the exact full-sector same-geometric-orbit subtotal is
  D^{full}_{m,N}=Σ_{x∈Fix Ψ^m} d(x)|β_{N,m}(x)|².
It includes repetitions of primitive orbits; it does not count distinct primitive orbits with equal action as diagonal.

At h=0, (9.3)–(9.5) give
  W_m(x)=|det(I−DΨ^m(x))|^−1=Λ_m(x)^−1/(1−Λ_m(x)^−1)²,
  λ^−m |Γ_0+R_0|²=W_m(x).
Write D_m^cl=Σ_x d(x) W_m(x). Then classical_trace_and_pair_diagonal.md (2),(4),(6) proves Λ_m≥5^m, |Fix Ψ^m|=λ^m+λ^−m−2, and Q_m:=Σ_x W_m(x)=1+O(ϑ^m), ϑ=1−1/8000. Short orbit roots number O(λ^(m/2)): sum |Fix Ψ^d| over d≤m/2, a geometric series. Consequently D_m^cl=m+O(mϑ^m+m(√λ/5)^m). A weaker m² prefactor would also suffice.

## 2. Uniform all-time transfer for the full sector modulus and its covariance

Rename q=√h in the source Taylor parity to avoid a conflict with the radial height s. Uniformly in physical base point, B_{q²}=B_0+q B_1+O(q²) in trace norm, and B_{q²} has operator norm <b=0.174 for small h, as in gaussian_cocycle_and_modulus.md §§5,7–8. The first linear cyclic trace insertion vanishes: reflection fixes every B_0 and reverses the sign of B_1, so it reverses the sign of the trace of the product with one B_1 factor. Telescope products, separating at least two differences, to get
  |R_h−R_0| ≤ C h m² b^(m−2),   |R_h|+|R_0| ≤ C b^(m−1).
For the quadratic telescoping bound, each remainder has two B_{q²}−B_0 factors, at least one taken trace class; all other factors are actual B_{q²} or B_0, so no binomial growth. The single difference beyond q B_1 has trace norm O(q²). The m=1 case is directly the trace Taylor estimate, with the displayed negative exponent harmless.

Evenness of γ and its source Taylor expansion give |Γ_h−Γ_0|≤C m h (1.001)^m and |Γ_h|+|Γ_0|≤C(1.001)^m. Comparing the cross products with the transverse residual therefore costs ≤C h m² (0.18)^m per unscaled product, absorbing constant factors b^−2. Restore λ^−m, sum over fewer than λ^m points, and use d(x)≤m. The ground squared modulus difference is separately bounded by C m h² exp(Cm h²) Λ_m^−1 from source (9.6); after summing and using Σ_x d Λ_m^−1≤m Q_m, the result is
  |D^{full}_{m,N}−D_m^cl| ≤ C m² h² exp(C m h²) + C h m³ (0.18)^m.    (A)
All constants are independent of m and N. Multiplying by e^(−σm/N)/m² and summing gives O_σ(N^-1). Here the first error has exponential e^(Cmh²), dominated by half the fixed radial damping for large N, and its sum costs O(h² N). The second error is summable with bound O(h).

Thus the exact full-sector same-orbit contribution to the actual complex covariance is
  Σ_{m≥1} e^(−σm/N) D^{full}_{m,N}/m²
   = log N−log σ+C_Ψ+O_σ(N^-1),                                    (B)
where C_Ψ=Σ_{m≥1} (D_m^cl−m)/m². To see the rate for replacing the damping in this constant, use the exponential bound on D_m^cl−m and |1−exp(−σm/N)|≤σm/N. The main sum is −log(1−exp(−σ/N))=log N−log σ+O_σ(1/N). This unrenormalized covariance is a scalar physical observable, different from N^-2 Abel energy; (B) gives only its diagonal contribution.

## 3. Exact bare number and the fixed-τ diagonal constant enclosure

Rewrite C_Ψ using Q_m and primitive P of length d_P, multiplier Λ_P:
  C_Ψ=Σ_m (Q_m−1)/m − Σ_P Σ_{k≥2} (k−1)/k² · Λ_P^(−k)/(1−Λ_P^(−k))²
     = −log det(I−R_⊥) − Σ_P Σ_{k≥2} (k−1)/k² · Λ_P^(−k)/(1−Λ_P^(−k))².
Indeed m−d_P=(k−1)d_P is the deficit per root, there are d_P roots, and m²=k²d_P². R_⊥ is the explicit Fourier-weighted classical transfer restricted to the orthogonal complement of the constant mode, with trace formula and ||R_⊥||≤ϑ<1 from §3 of the cited classical source. Its determinant logarithm means the trace-norm convergent canonical power series at z=1. The source also gives ||R−R_bare||_1<10^-56, both ⊥ norms ≤ϑ. Telescoping powers bounds the difference of the first series by Σ_m ϑ^(m−1) 10^-56=8·10^-53. For the linear bare map Q_m≡1 (all weights 1/F_m with F_m=λ^m+λ^−m−2), so its first series vanishes.

Linear and perturbed periodic orbits match by the sector conjugacy; the same termwise counts also follow from F_m and Möbius inversion. The actual cone bound in §1 of the classical source is derivative deviation <10^-70 in L-eigencoordinates and slope at most 1/10. On the unstable line each first-coordinate growth ratio is λ+a+b slope, hence differs from λ by ≤1.1·10^-70 at each step. Telescoping the log yields |log Λ_m−m log λ|≤10^-68 m, a conservative bound. Since w(u)=e^-u/(1−e^-u)^2 has |w'(u)|≤3e^-u for u≥log 5, weights satisfy |W_m^Ψ−W_m^bare|≤3·10^-68 m 5^-m. Multiply by proper-orbit count O(λ^(m/2)) and (m−d)/m²≤1/m, sum geometrically. Together |C_Ψ−C_cat|<10^-51 conservatively.

Exact evaluation at τ=0: F_m=t_m−2 with t_0=2,t_1=6,t_{m+1}=6t_m−t_{m−1}. The number P_d of primitive-period rooted points obeys P_m=F_m−Σ_{d|m,d<m}P_d. Thus
  C_cat=−Σ_m (Σ_{d|m,d<m}(m−d)P_d)/(m² F_m)
       = −0.0401389336874806021224941879688157260468673975928522413…
The companion runs through 220 periods with BigInt floor and geometric tail. For the tail use F_m≥λ^m/2, Σ_{d≤m/2}F_d≤(λ/(λ−1))λ^(m/2)<1.25 λ^(m/2), and λ^−1/2<1/2. All quantities are classical bare arithmetic; actual covariance precision is the separately proved 10^-51 comparison, not the displayed bare digits.

## 4. A genuinely signed, negative distinct-primitive-orbit contribution (disjoint from (B))

Use the exact protected-action table from [protected actions and the one-step trace](../spectral_research/proofs/research_round13_2026_10_21/orbit_correlations/protected_actions_and_one_step_trace.md), §§2–3. These four fixed and six period-two primitive cycles are exact orbits of the literal Φ even at fixed τ. Between two distinct such cycles retain the unordered pair if and only if their mean kick actions C/d agree, then include both ordered orientations in the covariance. These three equal-mean groups, each pair included only once, are:
- two q=0 fixed points with B=0,1/2, and one pure q=0 two-cycle with B=1/4; mean kick 9/10;
- two q=1/2 fixed points with B=3/4,3/4, and one pure q=1/2 two-cycle with B=3/4; mean kick −11/10;
- four alternating-q two-cycles, two with B=13/16, two with B=5/16; mean kick −1/10.

At m divisible by both cycle lengths d_i,d_j the exact holonomy quotient has common τN kick phase canceled, leaving exp(2π i N m (B_i/d_i−B_j/d_j)). All N-odd real cosines are explicitly N-independent: odd m gives −1 for the first fixed-point pair and +1 for the second; even m=2k gives +1 for both fixed pairs, cos(πk/2) for the four fixed/two-cycle pairings within the first two groups, +1 within either matching B pair of alternating cycles, and (−1)^k across their split. This uses the exact rational bare phases and stationary protected kick holonomies, not a first-order kick approximation.

For each eligible pair at m, the limit of its exact ordered covariance contribution is
  [2 d_i d_j/m²] cos(2π N m(B_i/d_i−B_j/d_j)) c_{i,m} c_{j,m},
  c_{i,m}=Λ_i^(−m/(2d_i))/(1−Λ_i^(−m/d_i)),
where Λ_i is the actual primitive unstable multiplier. This follows by the h→0 critical Gaussian formula (9.3); the possibly oscillating common ζ_N and the cancelled kick phases do not enter. More quantitatively, §2 gives |Γ_h+R_h−Γ_0−R_0|≤C m² h (1.001)^m and size ≤C(1.001)^m for each sector before the λ^−m/2 scaling. There are finitely many protected pairs, so the true complex covariance subtotal at fixed σ agrees with this absolutely convergent limiting series with error O_σ(1/N) after also removing e^(-σm/N). It is disjoint from (B) because i≠j, and excludes all unequal-mean protected pairs and all nonprotected orbits. This is a fixed mask, not a decomposition covering all distinct primitive orbits.

As before the derivative of e^-u/2/(1−e^-u) has size at most e^-u/2 for u≥log 5; therefore replacing physical multipliers by bare changes this series by <10^-65, summing O(10^-68 m 5^-m) product errors times the finite number of at most 45 pairs and bounded root multiplicities. Bare every c_{i,m}c_{j,m}=1/F_m. Odd m cancels because the two fixed-point contributions have opposite signs. At even m=2k, the exact ordered coefficient including all root choices is 20+32(−1)^k+16cos(πk/2). Hence the bare negative constant of this mask is
  Σ_{k≥1} [20+32(−1)^k+16cos(πk/2)]/[(2k)²F_(2k)]
  = −0.0918045830471026277743748910182207788018213852578543437…
The first m=2 term is −3/32 and m=4 is 1/512; the BigInt replay checks the 220-period sum and rigorous geometric tail. Thus the original fixed-τ true covariance has a negative signed distinct-orbit contribution from this mask at every fixed s,t>0, same constant up to the stated 10^-65 bare comparison. It is not a negative Heisenberg-band asymptotic: after N^-2 Abel pair normalization this bounded-period contribution vanishes. No conclusion about the sum of all the still-uncontrolled distinct trajectories follows.

## 5. The same disjoint protected mask at a fixed true Abel height
Remove the factor m^-2 from §4 and insert the pair-law normalization N^-2 and damping e^(-2s m/N). The same proof, with its exponentially convergent sector bounds, gives the actual fixed-s signed subtotal C_Ψ^Abel/N²+O_s(N^-3). Its bare coefficient is the same even-k numerator divided by F_(2k) alone and zero on odd times, giving C_bare^Abel=−0.3440053023812567386657973892687877496045483938060192356… by the exact companion, with the same conservative <10^-65 quantitative physical perturbation bound (weight errors are still summable with m factors). Thus this specific true distinct-orbit contribution is strictly negative already at a fixed resolvent height (e.g. s=1) for all sufficiently large odd N. Its leading scale is exactly N^-2 and therefore it cannot produce the nonzero O(1) limiting compensation required by the pair law. This is the same mask/test at another weighting, not a second disjoint contribution to add to §4.

## Finite exact replay and limitations

Run `node computations/verification/physical_micro_logdet_covariance_bare_replay_20261204.js` ([source](../../computations/verification/physical_micro_logdet_covariance_bare_replay_20261204.js)). The code uses integer periodic counts and rational enclosures through 220 periods, with rigorous geometric tails. It checks the bare numerical series only. The physical comparison uses the analytic bounds above. The full log-determinant covariance also contains the signed sum over all remaining distinct geometric orbits. Neither this remainder nor the full local pair law is evaluated. In particular, the singular weight \(m^{-2}\) of the unbalanced logarithm requires shorter-time control that a microscopic pair law alone need not supply.
