# Sine bulk law for mesoscopic circular Gibbs resampling against the exact exterior of the pinned quantum map

**Registry:** BGS-TRACE-1586.


**Status.** The reference conditional law below, built from the *unchanged* physical eigenphases, has an unconditional Sine-2 bulk limit, uniformly over its center. This does **not** establish that the unresampled spectrum has that limit or that it has deterministic unit mesoscopic density. The residual that would transfer the result concerns a growing, submacroscopic replacement window, not any one fixed interval. The analytic input is the published comparison-weight universality theorem of Kuijlaars and Miña-Díaz (KMD); we prove the finite-circle triangular-array comparison required here. No historical priority claim. Local checkout base `b2a327b7`, using the actual short-clock TRACE-651 input on base main `91d25a6b39052faefd2650cfec09c28cf475b730`. This is a separate theorem from TRACE-1576/1577: no stationary limit DLR classification or prelimit density condition (D) is used for the reference law.

## 1. Statement; relevance to the true density question

Let a deterministic config of N labels, counted with multiplicity, be unfolded onto the circle of circumference N. Write

    Δ_N = sup_{circular intervals J} |#J − Leb(J)|.

Conventions for endpoints can either be included in the sup, or stipulated consistently and adjusted by the maximum endpoint multiplicity. On the literal spectrum all eigenvalues are simple. Let R=R_N satisfy

    R→∞,    R/N→0,    (1+Δ_N)/R→0.                         (1)

For **each** center s, retain the exact exterior labels of the arc s+[-R,R] and its actual inside count n. Resample those n labels with circular β=2 joint density relative to uniform Lebesgue measure on the arc: squared Vandermonde in inside circle coordinates times the product of squared chord distances from every inside to every exterior label. Periodically extend if local observations use line coordinates. Call its law viewed from center s, Q_{N,s}; an interior/outside endpoint assigned consistently does not alter the proof. Its inside correlation kernel with respect to unfolded Lebesgue measure can be chosen real in the Cayley coordinates below.

**Theorem A (growing-window conditional comparison).** For every fixed compact E⊂R, uniformly in s and x,y∈E, the interior kernels of Q_{N,s} converge to

    K_sin(x,y) = sin(π(x−y))/(π(x−y)),   K_sin(x,x)=1.           (2)

In particular every fixed local Laplace test and every fixed bounded local count test with null interval boundaries converges under Q_{N,s}, uniformly in s, to its Sine-2 value. Compactly supported fixed-order correlations converge locally uniformly. The exterior labels may be arbitrarily malformed on scales much smaller than R, with no minimum spacing assumption. The assertion is at the observation center; no edge universality is claimed.

**Actual application.** For the zero-character U_N=exp(iN 10^{-80} A_N) M_N on N=41^j, the established estimate |tr_N U_N^k|≤C N^{-b}, 1≤k≤q_N≍log N (TRACE-651, eq. L1) implies Δ_N=O(N/log N), as proved in §2. Thus e.g. R_N=N/sqrt(log N) is admitted. Formula (2) is unconditional for that specific true exterior, at **every** center. Write P_N for the true uniform-origin law, and average the reference Q_{N,s} with respect to the same uniform s. On this deterministic choice of radius, weak Sine-2 convergence of P_N follows from the one bounded residual family

    P_N(F_φ) − E_s Q_{N,s}(F_φ) → 0                               (3)

for each local Laplace test F_φ, φ≥0 continuous and compactly supported. Conversely weak Sine-2 implies (3). No separate hypothesis (D), microscopic Abel bound or discriminant input is needed for this **growing-window** criterion. This does not claim (3) follows from the older fixed-window Gibbs residuals; (3) is not established by a short trace bound. For the weaker density goal it suffices to compare only the bounded one-sided deficit functions

    B_L(ξ)=(1−ξ([0,L])/L)_+.

Specifically (D) holds iff lim_{L→∞} limsup_N [P_N(B_L)−E_s Q_{N,s}(B_L)]_+=0. Indeed E_{P_N} ξ([0,L])=L, so that its absolute relative deviation equals 2P_N(B_L). For each fixed L the reference converges to Sine-2 by (2), and Sine-2 has B_L→0 in expectation. For example its projection-kernel count variance is at most its count mean L; Cauchy–Schwarz gives E B_L≤1/sqrt(L). The conditional theorem resolves the reference term only. In particular (3) is equivalent to, not a purported proof of, weak native universality.

## 2. Short true traces imply the required coarse discrepancy

In this section use the turn circle of length 1 and empirical phase probability μ. Set H=floor(q_N/2). The Fejér kernel F_H=H^{-1}|sum_{0≤k<H} exp(2πikx)|² has mass one; its nonnegative Fourier coefficients have modulus ≤1. The native input gives sup_s |F_H*μ(s)−1|≤2CH N^{-b}. On |x|≤1/(2H) the kernel is ≥4H/π². Therefore μ(J)≤C(|J|+1/H) for every arc by covering by length-1/H arcs. To get discrepancy, use the probability kernel J_H=F_H²/int F_H², whose degree is <2H. The bounds F_H(x)≤C min(H,1/(H dist(x,0)²)) and int F_H²≍H (the lower bound follows on |x|≤1/(2H)) give

    int dist(x,0) J_H(x) dx ≤ C/H.

The Fourier coefficients of J_H have modulus ≤1, so J_H*μ has density 1+O(H N^{-b}) uniformly. Moving an interval J by x changes membership only in two boundary arcs of length at most dist(x,0), each of μ-mass at most C(dist(x,0)+1/H). Integrating against J_H gives |μ(J)−(J_H*μ)(J)|≤C/H. Hence sup_J |μ(J)−|J||=O(1/H+HN^{-b})=O(1/log N), as claimed. This is a coarse absolute estimate only.

## 3. Exact Cayley OPE and its limiting potential

Choose oriented representatives u∈[-N/2,N/2) relative to s, take δ=tan(πR/N)>0, and let t=T_N(x)=tan(πx/N)/δ. This maps the inside arc onto [-1,1]. For an exterior label set h_N(u)=δ cot(πu/N), with h=0 at the antipode. Then |h|≤1. Direct chord algebra gives

    |z(x)−z(u)|²/|1−z(u)|² = (1−t h_N(u))²/(1+δ²t²),
    z(x)=exp(2πix/N)=(1+iδt)/(1−iδt).

An inside chord has squared length 4δ²(t−t')²/[(1+δ²t²)(1+δ²t'²)]. The Jacobian of dx has factor (1+δ²t²)^{-1}. Thus, after dropping constants, the *exact* finite inside law is a real-line n-particle orthogonal polynomial ensemble on [-1,1] with squared Vandermonde and weight

    w_N(t)=(1+δ²t²)^{-N} prod_{u exterior}(1−t h_N(u))²,   w_N(0)=1.  (4)

In particular the exponent −N is the sum of n−1, N−n and 1, not −n. The exterior points are not compared, moved or reweighted here. The determinant kernel for (4) is the degree <n polynomial reproducing kernel multiplied by sqrt(w_N(t)w_N(v)). We use it only in the bulk. We have n=2R+O(1+Δ_N) uniformly over s.

Let g(v)=log(1−v)+v for −1≤v<1 (allow −∞ at 1), and put

    ε_N=(2/n) sum_ext h_N(u),    V(t)=(1+t)log(1+t)+(1−t)log(1−t).

The number ε_N can depend on s; it tends to zero uniformly. In fact a monotone test on either exterior half-arc has sum-minus-Lebesgue-integral bounded by C(1+Δ_N) times its sup norm plus total variation, by integration by parts of the bounded interval counting error (or level-cake for one-sign monotone tests). The integrals of the odd h_N cancel, and its endpoint magnitude and variation on each half are ≤1. Hence |ε_N|≤C(1+Δ_N)/n. For each fixed β<1,

    log w_N(t) + n ε_N t = −n V(t) + o(n)t²,     |t|≤β,           (5)

where the error divided by n t² tends to zero uniformly including by continuity at t=0, and uniformly in s. Indeed g(th_N) on each exterior half is monotone toward zero when moving away from its near boundary; its absolute value and variation are ≤C_β t². Thus replacing the sum of g by its Lebesgue integral costs O_β((1+Δ_N)t²). Pair the two half integrals, using g(v)+g(−v)=log(1−v²), to get

    int_ext g(th_N(u))du = int_R^{N/2} log(1−t² h_N(u)²) du.

For y=u/R≥1, h_N(Ry)→1/y and 0≤h_N(Ry)≤C/y on [1,N/(2R)] (outside extend by zero). Dominated convergence, uniformly in |t|≤β after dividing by t², gives the integral as −R V(t)+o(R)t². Uniformity follows also by |log(1−t²x²)−log(1−t²z²)|/t²≤|x²−z²|/(1−β²) for x,z∈[0,1], and dominated convergence of the squared profiles in L¹. The continuum formula int_1^∞ log(1−t²/y²)dy=−V(t) follows by differentiating then evaluating at 0. Finally N log(1+δ²t²)≤Nδ²t²=O(R²/N)t²=o(R)t², and V(t)=O_β(t²). Insert these facts into (4) to get (5). In particular the symmetry constraint at the center is implemented by the **actual tilt**, not an assumption that the exterior is symmetric.

## 4. Global upper and inner lower weight comparisons

For every fixed α>1, put β=α^{-2}. For all sufficiently large N, uniformly in s,

    w_N(t) ≤ exp{−n[V(t/α)+ε_N t]},                       |t|≤1,
    w_N(t) ≥ exp{−n[V(αt)+ε_N t]},                        |t|≤β.   (6)

For the upper comparison fix 1<α₀<α. The residual logarithm log w_N(t)+nε_Nt equals 2 sum_ext g(th_N)−N log(1+δ²t²); both terms are nonincreasing under radial enlargement of t from zero. Even if one of the boundary logarithms is −∞, the comparison holds. Replace t by t/α₀ in that residual and apply (5) on |t|≤1/α₀. Since V(t)≥t² and its even Taylor coefficients are positive (V(t)=sum_{k≥1} t^{2k}/[k(2k−1)]), V(t/α₀)−V(t/α)≥(α₀^{-2}−α^{-2})t², absorbing the error. For the lower comparison use (5) directly on |t|≤β; V(αt)−V(t)≥(α²−1)t². This gives (6) with no unsupported uniform estimate on the actual weight near its endpoints.

Define comparison weights W_n^+(t)=(1−t²)^{-1/2} exp{−n[V(t/α)+ε_N t]} on [-1,1] and W_n^−(t)=(1−t²/β²)^{1/2} exp{−n[V(αt)+ε_N t]} on (−β,β), zero off it. Then W_n^−≤w_N≤W_n^+ a.e. All three weights evaluated at v/n converge to 1 uniformly for v in compact sets, since ε_N→0 and n→∞. This holds for all choices of centers.

## 5. Precise use of KMD and transformation back to physical coordinates

Primary source: A. B. J. Kuijlaars and E. Miña-Díaz, *Universality for conditional measures of the sine point process*, J. Approx. Theory 243 (2019), 1–24, [arXiv:1703.02349v2](https://arxiv.org/pdf/1703.02349), DOI [10.1016/j.jat.2019.03.002](https://doi.org/10.1016/j.jat.2019.03.002). We do **not** apply Theorem 1.3 to a changing infinite point configuration. The external inputs are Proposition 3.2 and §3.3/Proposition 1.6(b) for the *explicit* weights W_n^±, and the elementary kernel comparison of their §4. Proposition 3.2 explicitly includes uniformity in the linear tilt on compact subsets of its admissible range; consequently the calculation of §3.3 applies to any ε_N→0, uniformly with this compact margin. At fixed α the limits, on the 1/n scale, are kernels sin(π c_α^±(v−z))/(π(v−z)), with c_α^±→1/2 as α↓1. The preprint Proposition 1.6(b), (1.29)–(1.30), supplies these formulas. Their Proposition 1.5 for the exterior of a *fixed infinite line* configuration is not used; (4)–(6) establish its required circular, triangular replacement.

For completeness, write S_w for the unweighted polynomial reproducing kernel on [-1,1]. For w≤W, the extremal formula 1/S_w(t,t)=min_{P(t)=1, deg P<n} int |P|² w gives S_w(t,t)≥S_W(t,t). Taking the squared w-norm of S_w(t,·)−S_W(t,·), applying reproduction at t for the mixed term, and bounding int S_W(t,v)² w(v)dv≤S_W(t,t), one obtains

    |S_w(t,z)−S_W(t,z)|² ≤ S_w(z,z)[S_w(t,t)−S_W(t,t)].          (7)

On v/n, z/n compactly scaled, use the diagonal order S_{W^-}≥S_{w_N}≥S_{W^+}, and w_N,W^±→1 there. The model limits give diagonal squeezing by c_α^±; (7) relative to W^+ controls the off-diagonal difference divided by n by sqrt of the diagonal gap times a bounded factor. Let α↓1. Both model kernels then give sin(π(v−z)/2)/(π(v−z)) at the 1/n scale, uniformly on compacts. This proves the same limit for n^{-1}K_n(v/n,z/n;w_N). If uniformity over centers failed, take any countersequence of centers; (1),(5),(6) and ε_N→0 hold along that sequence, giving a contradiction.

The unfolded kernel is sqrt(T_N'(x)T_N'(y)) K_n(T_N(x),T_N(y);w_N). Uniformly for bounded x, n T_N(x)→2x and n T_N'(x)→2 by (1). Thus its limit is (2), normalized to unit density. On any compact the diagonal is bounded uniformly; the positive Gram determinants in the Fredholm expansion are bounded by products of the diagonals. Dominated convergence of the exponential series for the Laplace tests is therefore uniform in s. The same holds for any fixed factorial correlation; probability tests of interval counts follow from local weak convergence and zero endpoint intensity of the limiting sine law. This finishes the proof.

## 6. Stress tests, scope and continuation

* On clustered N labels placed in groups of N/d_N at d_N evenly spaced teeth (take d_N|N, d_N→∞, N/d_N→∞), Δ_N≤C N/d_N. For R_N≫N/d_N with R_N≪N the conditional theorem applies, while the actual local law is vacuum: only O(L d_N/N) origins are within any fixed L of a tooth. For each fixed replacement interval and fixed test support, seeing an actual label in either set has vanishing probability, hence its literal bounded circular Gibbs residual is zero asymptotically. The fixed-window residual therefore need not imply (3) even with the short-q trace bound (take d_N≫log N so those traces vanish exactly). Actual weights have no minimum-separation requirement; tiny separating perturbations of the teeth leave this distinction intact. This is not a counterexample for U_N.
* The theorem describes the true-exterior reference; the original spectrum is deterministic apart from a common origin, so its conditional law given the whole exterior can be singular. Only averaged residuals such as (3), not a total variation bound on these two full conditionals, are proposed. A local spectral observable can be recovered via the exact finite determinant tests of the existing resampling register; one still needs dynamical cancellation for that *growing*-window comparison.
* No numerical experiment stands in for KMD or for a limit of the actual pin. A companion finite replay compares the exact chord and Cayley densities for different numbers of spectators, tests the potential, tilt and eventual comparisons, and includes a synthetic clustered case. It does not estimate microscopic statistics on the native tower.

## 7. Uniform quantitative macroscopic concentration and independent separated bulk windows in the same resampled arc

The single-center result extends beyond simply moving the center together with the whole arc. **Fix the same resampling arc**, and observe points or multiple windows anywhere a fixed fraction away from its boundary.

**Theorem B.** Under (1), fix c>0 and k∈N. Take any k centers s+x_i inside the same arc, with |x_i|≤(1−c)R and |x_i−x_j|≥cR for i≠j. Then under Q_{N,s} their centered local configurations converge jointly to k **independent** unit Sine-2 processes. The convergence of products of any fixed bounded local Laplace tests is uniform over all such s and x_i (when the packing constraints are nonvacuous). In particular all these bulk observation loci have the unit sine law, not just the midpoint. This is independence within the resampled Gibbs reference, not within the original deterministic spectrum. The proof uses the equilibrium of the resampling itself and exact nested Gibbs consistency, not a purported single-center control of off-diagonal kernels at distance R.

**Uniform equilibrium concentration.** Write ν_n=n^{-1}sum_i δ_{t_i} for the internal empirical probability in the Cayley coordinate of (4), and ν_*=dt/2 on [-1,1]. For any fixed weakly closed set A of probabilities on [-1,1] which does not contain ν_*, there is c_A>0 with, uniformly over s for large N,

    Q_{N,s}{ν_n∈A} ≤ exp(−c_A n²).                               (8)

For clarity the speed n² and constant are only for a *fixed* closed deviation, not a claimed microscopic rate. Define

    J(ν)= int int log|x−y| dν(x)dν(y) − int V dν,

allowing J=−∞. The unique maximizer is ν_*. Indeed 2 int log|x−y| dν_*(y)=V(x)−2 for x∈[-1,1], by elementary integration. For every finite-energy ν put σ=ν−ν_*. Expanding the quadratic gives J(ν)−J(ν_*)=int int log|x−y| dσ(x)dσ(y)≤0, strictly unless σ=0. One self-contained check: regularizing −log|u| by −(1/2)log(r²+u²), its signed total-zero integral is int_0^∞ e^{−rt}|int e^{itx}dσ(x)|² dt/t. This follows by integrating the elementary identity int_0^∞ e^{−rt}(1−cos(tu))dt/t=(1/2)log(1+u²/r²) and using total mass zero. The interchange is valid using the O(t²) cancellation at zero and the exponential at infinity. Let r↓0 for the two positive self integrals and the cross integral separately, after subtracting their common finite upper bound; their finite limits exist since ν has finite energy and the uniform measure's potential is continuous. The Fourier expression is nonnegative, and if it vanishes then the Fourier transform of σ vanishes identically; compactly supported signed measures are determined by these integrals (or by polynomial moments). If ν has infinite negative logarithmic energy then it cannot be a maximizer.

The upper envelope (6), the contraction t/α→t, continuity of V on the closed interval, and ε_N→0 give

    sup_{|t|≤1} [n^{-1}log w_N(t)+V(t)]_+ → 0,

uniformly in s: fix α, take limsup, then α↓1. On each closed inner interval (5) gives uniform convergence of n^{-1}log w_N to −V, also from below. Work with the integral normalization Z of the *labeled* density prod_{i<j}|t_i−t_j|² prod_i w_N(t_i) on [-1,1]^n; any 1/n! cancels in probabilities. A lower bound follows by choosing iid test points with ν_a=dt/(2a) on [-a,a] for fixed 0<a<1. Jensen's inequality for the log of the integral gives

    n^{-2} log Z ≥ n^{-1}log(2a) + int n^{-1}log w_N dν_a
                    +(1−1/n) int int log|x−y| dν_a(x)dν_a(y).

The rhs tends to J(ν_a), and J(ν_a)→J(ν_*) as a↑1 (the log-energy rescales by log a). For the numerator restricted to A, let ell_M(x,y)=max(log|x−y|,−M), continuous on [-1,1]² with its diagonal defined to be −M. The normalized pair log sum is ≤int int ell_M dν_n²+M/n. The volume is at most 2^n, so the normalized log numerator has limsup at most sup_{ν∈A} [int int ell_M dν²−int Vdν]. As M→∞ the supremum decreases to sup_A J by compactness, continuity of the truncated functionals and monotone decrease (take a convergent subsequence of maximizers). Since J is upper semicontinuous, the strict maximizer and compactness give sup_A J<J(ν_*). This proves (8). All bounds are uniform at the stated fixed deviation.

Since ν_* has a continuous distribution function, weak convergence to ν_* implies uniform convergence of distribution functions; this is uniform in probability here by (8), using any fixed finite grid and monotonicity. The map x/R↔t is uniformly o(1) from the identity on the whole closed interval since R/N→0. Also n/(2R)→1 uniformly. It follows that if X' is sampled from Q_{N,s}, then

    sup_{subintervals J of the replaced arc} |#_{X'}J − |J||/R → 0

in probability uniformly in s. Against a fixed tolerance there is even an exp(−c n²) tail. For instance choose a finite deterministic grid on [-1,1] of sufficiently fine mesh relative to the tolerance and use (8) on its fixed neighborhoods; no exchange with a growing grid is needed. Outside the arc the old deterministic labels are unchanged. Any circular interval splits into at most three interior/exterior pieces; hence the *whole* resulting array has Δ'_N/R→0 in probability, uniformly over s.

**Nested resampling.** Around bulk point x_i take a symmetric subarc of radius r=cR/4 (decrease the constant if necessary). These arcs lie inside the large arc and are pairwise disjoint; r/N→0. Conditional on the entire exterior to one such subarc and its inside count under Q_{N,s}, the particles in the subarc have exactly the finite circular β=2 reference law with these data. To verify, condition first in labeled coordinates on which indices are in the subarc, then on the other coordinates. The squared Vandermonde splits into the subarc Vandermonde, all subarc-to-exterior factors including the originally frozen exterior labels, and an irrelevant exterior-only constant. Removing label identities gives the stated canonical fiber law. Endpoints of the subarcs are null under the sampled inside density.

For a fixed local test F_i at x_i, its conditional expectation therefore tends in L¹ to Sine_2(F_i), uniformly over the stated choices. Indeed the conditional expectation is the deterministic center expectation in Theorem A applied to the full random boundary array X'. We have Δ'_N/r→0 in probability uniformly. From this one may choose a deterministic η_N↓0 with sup_s Q_{N,s}(Δ'_N/r>η_N)→0. On arrays satisfying Δ'_N≤η_N r the conclusion of A is uniform by the same countersequence argument as in §5; on the complement use boundedness. The event used for the estimate need not itself be exterior-measurable: the conditional-expectation variable is a measurable function of the exterior and count, and its unconditional L¹ error is bounded by the displayed good-array estimate plus the bad-array probability.

For all large N, every other fixed local test is measurable outside subarc i. Replace F_i in the expectation of the product by its conditional expectation, then by its sine constant with o(1) error. Iterate for the fixed k tests. This proves the claimed product limit, hence joint local weak convergence by Laplace determination. This second theorem also rules out reading long-range correlations of the original deterministic map from independence manufactured by its Gibbs reference.

### Finite replay and provenance

`computations/verification/verify_growing_native_exterior_sine.py` (companion file) used 4 exact rational ratio checks of original squared chords and Jacobian versus (4), including antipodal and endpoint exterior labels and repeated exterior nodes. It checked the two envelopes (6) on a 263-point grid at α=1.5 in 5 finite cases, then computed the conditional orthogonal-polynomial kernels by positive Stieltjes recurrence at two different overresolved Gauss–Legendre orders. Up to the irrelevant global rotation, four fixtures were exact **bare** split-dilation spectra at N=41² and 41³, obtained from the 8 cycles of each order 5·41^{b−1} and the one fixed point (cf. the repo prime-power bare transport theorem); one fixture used synthetic clustered equal teeth. On the local sample x=−0.65,0,0.35,0.8 the maximum disagreement between the two quadrature orders was 4.0e−13; the finite reference-to-sine maximum differences ranged 0.00297–0.04723. Neither approximation is a certified enclosure or a numerical test of the fixed-strength asymptotic. The possible finite bare-to-native perturbative transfer is **not** used to label these bare kernel evaluations native. The exact finite Cayley algebra and positivity order can be formalized separately; KMD's uniform analytic theorem and the infinite-dimensional asymptotics are not Lean-certified by this note.
