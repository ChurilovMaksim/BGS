# Sharp entropy-scale envelope of absolute compatible-return moments for an individual physical pin

**Registry:** BGS-TRACE-1796. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**An exact conditional positive tightness criterion and sharp information barrier, not a proof of the required moment estimates.** This result concerns the actual compatible-deck grid cardinality of the native model at Heisenberg clocks. It identifies exactly what a pointwise upper bound could follow from absolute scalar Haar moment data alone, and why even the entire exponentially precise *approximate relative moment hierarchy* cannot determine an individual BGS-scale pin value beneath that entropy threshold at the precision specified below. Counterexamples are explicitly abstract contamination/finite tables, not new realizations of the native trigonometric dynamics. No nonlinear dynamical cancellation or Haar approximation at fixed physical τ is proved.

## 1. True compatible grid and normalization

In the notation of TRACE522/1613 and the full-cover conditional moment formula, m≥1, R the native integral cat on the physical characteristic torus, expanding eigenvalue λ=3+2√2, H=log λ. For any compatible deck h, its affine fibre has exactly

    Δ_m=|det(R^m−I)|=λ^m+λ^(−m)−2.

The observed return matrix at characteristic x is the actual unitary V_{m,h}(x)=B_m(x)W_{Jh}; use the genuine uniform average of Δ_m points. Thus with **unnormalized matrix trace** put X_{m,h}(x)=|Tr V_{m,h}(x)|²∈[0,N²] and M_{N,r}(m,h)=Δ_m^(-1)Σ_x X_{m,h}(x)^r. On h=0, x=0 is one genuine point with weight Δ_m^(-1), and X_{m,0}(0)=|Tr U_N^m|². At m/N→c>0, log Δ_m=Hm+o(1) and log Δ_m/N→Hc. These statements require no mixing hypothesis and apply at literal τ=10^-80.

For Haar V∈U(N), define a_{N,r}=E_Haar |Tr V|^{2r}, r≥1 (so the ordinary Haar trace-square mean is 1, **not N**). The standard character/Schur–Weyl formula, already used in the project for balanced moment commutant rank, gives

    a_{N,r}=Σ_{λ⊢r, ℓ(λ)≤N} (f^λ)² ≤ r!,                    (1)

and equality if r≤N. Here f^λ is the number of standard tableaux of shape λ (dimension of the associated symmetric group representation). The sum over all partitions is r!, for instance by the regular representation or the permutation-to-tableau-pair correspondence. Equivalently a_{N,r} is the trace of the Haar projection on End((C^N)^{⊗r}), as in the actual conditional channels. No division by N^r or N^{2r} occurs in M_{N,r} or a_{N,r}; the post-Heisenberg reference scale and desired native pin tightness are of order N, not order one; this is not yet a bound on the actual individual pin.

For every fixed C>0, the following uniform strengthening holds through **linear** degree r≤CN:

    a_{N,r}/r! = 1−O_C(exp(−N log N+O_C(N))).                (2)

For the proof use the actual Robinson–Schensted count in C. Schensted, *Longest increasing and decreasing subsequences*, Canadian J. Math. 13 (1961), 179–191, [doi:10.4153/CJM-1961-015-3](https://doi.org/10.4153/CJM-1961-015-3), [primary PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0008414X00013146), Lemma 3 and Theorems 2–3, printed pp.182,188–189: under the uniform permutation of r letters the tableau shape λ has probability (f^λ)²/r!, and its number of rows equals the length of the longest decreasing subsequence. Hence the missing fraction in (1) is the probability of a decreasing subsequence of length N+1. If r≤N it is zero; otherwise for each fixed choice of N+1 positions the relative order is uniform among (N+1)! orders, so union bound gives

    0≤1−a_{N,r}/r!≤binom(r,N+1)/(N+1)!.

For r≤CN use binom(r,N+1)≤2^r≤exp(C log 2 ·N) and (N+1)!≥exp(N log N−O(N)), proving (2). The exact classical combinatorial source above, not a random-matrix asymptotic heuristic, is used only for this linear-degree relative comparison. The upper bound and the pointwise implication below need only (1).

## 2. A linear-degree conditional moment bound yields actual O(N) pin tightness, and its optimal constant

Every power moment directly bounds any designated point because the genuine grid average is nonnegative:

    X_{m,0}(0)^r ≤ Δ_m M_{N,r}(m,0).                          (3)

Assume m/N→c>0 and r_N/N→γ>0. Suppose only the scalar conditional moment upper bound

    M_{N,r_N}(m,0) ≤ a_{N,r_N} exp(o(N)).                     (4)

For example scalar relative error tending to zero would suffice. A full complete compatible channel trace-norm error small compared with a_{N,r_N} would formally imply (4), but TRACE1797 excludes this complete-channel route at linear degree on the uniform grid. The scalar estimate (4) itself is not excluded. Use (1), (3) and Stirling log(r!)=r log r−r+O(log r). After taking r-th roots and dividing by N this gives the true physical bound

    limsup_N |Tr U_N^m|²/N ≤ γ exp(Hc/γ−1).                  (5)

The right-side function of γ has log derivative 1/γ−Hc/γ², so its unique minimum for γ>0 is at γ=Hc, value Hc. In particular with r_N the nearest integer to Hm, a Haar-scale linear-degree absolute scalar upper estimate already gives

    limsup_N |Tr U_N^m|²/N ≤ Hc.                             (6)

This mechanism is available entirely at fixed physical τ if the moment estimate is established there, and uses the actual grid mass, not synthetic conditional laws. It does **not** show (4) at that strength. In the presently proved weak-growing degree corridor r=o(N), the cardinality argument is inadequate to prove O(N) pointwise control even with exact Haar moments: write γ_N=r/N→0. For r→∞ the bound (Δ_m r!)^(1/r)/N is γ_N exp((Hc+o(1))/γ_N−1+O(log r/r)), which tends to infinity since 1/γ_N dominates log(1/γ_N); if r stays bounded the same conclusion is immediate from Δ_m exponential. Thus sublinear moment order does not suffice for this particular absolute-envelope method. This is a limitation of that method, not a contradiction to any low-degree moment proof.

Uniformly for the actual canonical clock band m/N∈[5/4,7/4], suppose (4) holds at each r_m nearest Hm, with log relative upper error o(N) uniformly in m. Uniform Stirling and Δ_m formula give X_{m,0}(0)≤(H m/N+o(1))N uniformly. The actual canonical weight w(z)=16(1−4|z−3/2|)_+² is nonnegative and continuous, and hence

    limsup_N N^-2 Σ_m w(m/N)|Tr U_N^m|²
       ≤ H ∫ z w(z) dz = 4H.                                (7)

Indeed ∫w=8/3, its center is 3/2 by symmetry, so ∫zw=4; Riemann sums uniform on the compact band. This proves conditional boundedness of the genuine canonical energy, a useful positive tightness conclusion. It does not evaluate the canonical limit 8/3, including the unresolved signed interference, establish the microscopic gap process, or imply the full Gibbs residual vanishes. It is an upper bound; both the actual linear-degree moments at fixed strength and the actual target asymptotic remain open.

## 3. Sharpness even for the entire relative moment hierarchy

For fixed b>0 define the Haar scalar moment visibility of an outlier x_N=bN by

    S_N(b)=sup_{integer r≥1} (bN)^r/a_{N,r}.

We show the exact exponential scale

    log S_N(b)=bN+o(N).                                       (8)

Lower: take r nearest bN. By a_{N,r}≤r! and Stirling,

    log[(bN)^r/a_{N,r}]≥r log(bN)−log(r!)=bN+o(N).

Upper across **all** r, not merely r=O(N): choose a fixed B>e b (Euler's e, not the deck size) and r_0=ceil(BN). Uniform (2) gives a_{N,r_0}^{1/r_0}~BN/e>bN. By monotonicity of L^p norms of the nonnegative Haar trace intensity, for every r≥r_0 one has (bN)^r/a_{N,r}≤1 for sufficiently large N. For 1≤r≤r_0, (2) gives a_{N,r}≥r!/2 uniformly, so the ratio is ≤2(bN)^r/r!≤2e^{bN}, using the positive exponential series. This proves (8) with explicit upper 2e^{bN}. In particular the linear order near bN is the strongest scalar-moment detector of such an outlier at the exponential scale; taking arbitrarily high moment orders does not improve the exponent.

The optimal pure-moment envelope of an individual grid point if all upper moments are bounded by their exact Haar values is

    E_{N,m}=inf_{r≥1}(Δ_m a_{N,r})^{1/r}.

By (3) this is a universal upper bound. From the argument for (6) it has limsup E_{N,m}/N≤Hc. Conversely, for any b<Hc, (8) yields (bN)^r/a_{N,r}≤Δ_m for every r≥1 and all sufficiently large N. Thus E_{N,m}≥bN eventually. Sending b↑Hc proves the sharp asymptotic

    E_{N,m}/N → Hc.                                          (9)

This envelope cannot, from these numerical constraints alone, be improved for unstructured uniform finite tables of Δ_m many actual unitary matrices. In fact assign the distinguished point any unitary of squared ordinary trace bN and every other point a trace-zero unitary. The actual finite point weights are Δ_m^{-1}. This table meets every Haar upper moment exactly as an inequality whenever b<Hc, by the preceding estimate. Existence of a unitary with prescribed trace modulus √(bN)∈[0,N] follows from continuity: diagonal phases can move from the regular N-clock (sum zero) to the identity (sum N), and modulus takes every intermediate value. This is an abstract table satisfying only the absolute moment upper bounds; it does not purport to arise from the native cocycle or to reproduce its lower moments. It proves sharpness of the moment-only envelope (9), not failure of native mixing.

A stronger **relative moment invisibility** comparison shows why even extremely precise approximate full scalar moment data cannot identify a BGS-scale pin value below the entropy threshold. Consider the abstract measure

    ν_b=(1−Δ_m^{-1}) Haar + Δ_m^{-1} δ_{V_b},

with |Tr V_b|²=bN. This is a mathematical contamination comparison with the same distinguished atom weight as the actual grid, not a claim of a uniformly finite compatible sample or a physical perturbation. For every integer r≥1,

    |E_{ν_b}|Tr V|^{2r}/a_{N,r}−1|
       =Δ_m^{-1}|(bN)^r/a_{N,r}−1|
       ≤Δ_m^{-1}(S_N(b)+1).

If b>0 fixed, the supremum of the absolute deviations has exponential scale exp((b−Hc)N+o(N)): use r≈bN to make the ratio exponentially large by the lower half of (8), and use the simultaneous upper for all r. Therefore for b<Hc the entire relative moment hierarchy, **with no moment-order cutoff**, differs from Haar by at most exp(−(Hc−b)N+o(N)), despite the designated atom having trace-square of order N. When b>Hc this atom would be detected by r≈bN. At the critical scale bN≈Hm the finer polynomial prefactors matter; no strict critical assertion beyond (9) is needed here.

Even without introducing a continuous reference mixture, two abstract uniform Δ_m-point tables identical at Δ_m−1 sites and differing at the distinguished site between trace-squares bN and b'N have scalar moment differences divided by the Haar reference a_{N,r} bounded uniformly over all r≥1 by Δ_m^{-1}(S_N(b)+S_N(b')), exponentially small if max(b,b')<Hc. This holds irrespective of the other points. Thus an exponentially accurate relative *comparison* of aggregate moment hierarchies at this precision is blind to such a change unless additional genuine geometric/analytic information connecting the designated point to the other samples is used. It is an information sensitivity example, not construction of two native maps with these differences. Exact all-moment equality at a finite level is not asserted.

## 4. Distinguish scalar high moments from complete tensor-channel topology

For two uniform tables differing in one matrix at a single site, the complete balanced degree-r operator means differ in operator norm by ≤2/Δ_m for every r (each representation is unitary). In ordinary superoperator trace norm the corresponding elementary bound is ≤2N^{2r}/Δ_m because the HS representation dimension is N^{2r}. Thus mere weak complete-channel convergence at polynomial precision, even growing r, does not see a single atom. Strong trace-norm absolute errors at high degree may be much more informative and are a different topology from scalar **relative** moments. Our sharp entropy-scale statement concerns only nonnegative absolute trace powers with their actual normalization; it does not assert the same sharpness for all possible coherent marked tensor observations. The physical Fourier and holonomy data of the actual compatible grid could in principle bridge the gap, but (8)–(9) show that such extra structure is necessary to infer the precise pinned limit from approximate aggregate Haar moments alone.

The only new external proof input for the linear-r relative comparison is the classical Schensted counting theorem cited with exact locators above; the Haar character/commutant identity is already established in project higher-moment theory. All other estimates are elementary finite positivity, factorial and Stirling inequalities, and L^p monotonicity. No claim to new general probability/representation machinery. The actual fixed physical conditional bridge gap, scalar signed pin cancellation and microscopic universality remain open.
