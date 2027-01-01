# Sparse native return-free chart unions: relative classical no-hit survival at Heisenberg times

**Scope.** Actual nonlinear physical area-preserving F at fixed kick. For a sparse chart union of area polylog(N)/N with logarithmic-logarithmic return-free horizon, prove the complete classical area probability of avoiding it for m≤BN is exp(−m a+o(1)) with RELATIVE error, not merely Poisson absolute total-variation. This is relevant to exact first-return profile completion. It is not a quantum absorption norm theorem, a marked W6 scalar trace estimate, or a full endpoint-conditioned quantum return law.

## 1. Uniform nonlinear short-lag overlap, independent of arithmetic lattice height

Take J≤(log N)^C disjoint small physical product chart rectangles of comparable width Δ=R/√N with R a fixed polylogarithmic function (e.g. loglog N), in one fixed macro chart. Their union Ω and its enlarged union are return-free for 0<|t|≤T=C_T loglog N by the same packing proof of c3cdd88a: bad-center bound and conflict degree now cost only powers of log N, since T=O(loglog N), still leaving ≥N/polylog N possible centers. Select only J of them; all fixed chart metric/density margins uniform. One may use the full chart rectangles here; fine internal aperture thinning only decreases overlap bounds, but adds boundary components (still polynomial in log N). Write a=μ(Ω), a≈JΔ². We will use the actual full physical area µ.

For any two such rectangles P_i,P_j and any integer t≥1,

    μ(P_i ∩ F^−t P_j) ≤ C(Δ³+Δ² λ_-^−t),                  (1)

with fixed λ_->1. This bound is purely geometric, and stronger for this purpose than counting bare translated branches. Fix start stable coordinate s in P_i. The image under F^t of its unstable plaque is an immersed unstable curve in the torus. Divide it, by intrinsic arc length, into consecutive pieces of a small fixed length ℓ0 plus at most two partial endpoint pieces (one if shorter than ℓ0). Choose ℓ0 below a fixed injectivity radius and use the actual globally narrow unstable cone relative to the expanded eigenline: on a lift of such a piece its projection along that line is strictly monotone with derivative bounded above/below in arc length. Since the diameter of any lift of P_j is CΔ, and at most bounded many lifts can meet a curve piece of length ℓ0, the length of its intersection with P_j is ≤CΔ, even if the subset has multiple connected components. No need piece is a full local Markov plaque.

The inverse preimage density in intrinsic length on each full image piece has bounded distortion independent of t: distances between its preimages at t−r are ≤C λ_-^−r ℓ0 by unstable contraction backwards; summing the Hölder variations of the actual unstable-log Jacobian gives a uniform bound. Chart leaf metric factors comparable uniformly. Thus the preimage portion mapping into P_j is at most CΔ fraction of the whole preimage length of each full piece. These preimage lengths sum ≤CΔ, so full pieces contribute ≤CΔ² in initial unstable length. For a partial endpoint piece, its intersection length ≤CΔ and inverse expansion ≤Cλ_-^−t, giving ≤CΔ λ_-^−t per partial piece. Finally integrate s over interval width Δ with bounded physical density. This proves (1), including short t where the image is only a single partial piece. No arithmetic lattice count, symbolic-word genericity or closeness of λ_- to bare λ is required.

For union Ω, actual short overlaps vanish for t≤T by construction, while for t>T,

    μ(Ω∩F^−t Ω)≤C J² (Δ³+Δ² λ_-^−t).

Hence for any fixed L=C_L log N,

    N Σ_(1≤t≤L) μ(Ω∩F^−t Ω)
             ≤ C N J² [L Δ³+Δ² λ_-^−T] = o(1),             (2)

choose C_T sufficiently large depending on J,R polylog exponents. The first term NΔ³=N^-1/2 R³, the second is only a fixed polylog times λ_-^-T; T=C_T loglog N can make it vanish at any fixed inverse-polylog rate. The chart packing loss remains only polylog, so available charts ≫J. This uniform physical short-overlap law is the key rare-cluster control.

## 2. Relative ψ-mixing for arbitrary finite past events from the exact normalized Gibbs transfer

Use the fixed mixing Markov coding of physical area and normalized ahead-looking Hölder potential q, \mathcal L1=1, stationary future law ν, uniform exponential Hölder spectral gap. This is the same thermodynamic input as weighted_periodic_equidistribution §3. We spell out the needed **relative** mixing for arbitrary cylinder-union past events, not just individual fixed cylinders. For an event A specified by the previous n symbols, its conditional probability given current future y is the positive normalized branch sum

    f_A(y)=Σ_(admissible preimage words w∈A of length n) exp S_n q(w y).

For futures y,y' with same first letter, their admissible preimage word sets agree exactly (Markov property); summable Hölder variations of q give

    |S_n q(w y)−S_n q(w y')|≤C d_θ(y,y')

with constant independent of n,w. Hence f_A has a multiplicative Hölder bound within each first-letter cylinder (if empty both zero). Its sup on such cylinder ≤C times its average on that cylinder. Since each first-letter cylinder has fixed positive ν-mass, global sup ≤C ν(A). For distinct first-letter cylinders d_θ=1, so the global Hölder norm also ≤C ν(A). This holds for arbitrary unions of previous-n words, with no bound on their count or n. Across a free gap g, \mathcal L^g f_A=ν(A)+O(e^−cg ν(A)) uniformly. Therefore for any subsequent future-cylinder event B (arbitrary union, arbitrary length),

    |μ(A∩F^−g B)−μ(A)μ(B)|≤C e^−cg μ(A)μ(B),              (3)

where g counts the actual number of free symbols between the past and future marked groups. The same holds for any finite past event on specified subintervals by viewing it as a union of cylinders over its full span; future likewise. This exact relative form is important for exponentially small survival probabilities. No invocation of absolute mixing error multiplied by inverse rare-event probability.

For hard geometric Ω, approximate it above and below by centered cylinder unions Ω^+,Ω^- of depth K=C_K log N, according to whether the projected cylinder intersects / is contained in Ω (up to area-null boundary coding). By coding Hölder diameter ≤e^-cK all imperfect atoms lie in a physical collar of the finitely many chart boundaries; total boundary length polynomial in logs and area density bounded. Choose K large enough that μ(Ω^+\Ω^-)≤N^-D for any desired fixed D. Then each approximant has area a+O(N^-D), and its short-overlap sums differ from those of Ω by at most O(L N^-D). It is no longer exactly return-free but (2) still holds. Each hit event depends on centered symbols ±K around its date. Take L=C_L log N large beyond 2K; for j≥L, (3) gives its pair overlap at most 2a², uniformly. Thus it suffices to prove survival for either cylinder approximant and sandwich.

## 3. Complete RELATIVE survival via conditional hazard blocks

Let A be such an approximant, mass a'=a+O(N^-D) (write a for it temporarily). Uniformly for m≤BN, prove

    μ(no hit A at t=0,...,m−1) = exp(−ma+o(1)).             (4)

The o(1) in exponent is uniform and does not rely on ma bounded. Choose block length B_N=ceil((log N)^C_B) with fixed C_B>1, large relative to all preceding constants if needed, so B_N≫K,L and B_N a→0. Partition into full consecutive blocks, let A_i be event at least one hit in block i. Stationarity gives common p, and union first two Bonferroni inequalities give

    p = B_N a + O(B_N S+B_N² a²),
    S=Σ_(t≤L) μ(A∩F^-t A),                                 (5)

since all longer pair intersections≤2a². The adjacent block joint hit q=P(A_{i-1}∩A_i)≤C(B_N S+B_N² a²) by the same pair union bound (for each lag at most B_N possible pairs). By (2), NS=o(1), also N B_N a²=o(1) since a≤polylog/N. Thus accumulated joint and quadratic errors will be negligible even if ma grows like a power of log N.

Let E_i=∩_(j≤i) A_j^c and define conditional hazard p_i=P(A_i|E_{i−1}) with E_0 whole space. For i≥2, condition first only through E_{i−2}; block i separated from all marked coordinates through block i−2 by one full block minus 2K symbols, so (3) gives P(A_i|E_{i−2})=(1+O(ε_N))p, ε_N=C exp(−c(B_N−2K)). Thus

    p_i ≤ (1+Cε_N)p/(1−p_{i−1}).

For N large p→0, induction from p_1=p gives p_i≤2p and all conditioning events positive. For the lower bound (and refined upper), use exact identity

    p_i=[P(A_i|E_{i−2})−P(A_i∩A_{i−1}|E_{i−2})]/(1−p_{i−1}).

For i≥3, remove one more conditioned block: A_i∩A_{i−1} separated from E_{i−3} by one full block minus 2K symbols, so its conditional probability given E_{i−3} is (1+O(ε_N))q; dividing by P(A_{i−2}^c|E_{i−3})≥1−2p bounds its conditional probability given E_{i−2} by ≤Cq. For i=2 it is just q. Therefore

    |p_i−p|≤C(ε_N p+p²+q)                                  (6)

uniformly i. This controls the *relative* conditional hazard throughout the complete long survival event, not an absolute error in its tiny probability.

For n full blocks ≤BN/B_N, log probability product gives

    log μ(E_n)=Σ_i log(1−p_i)=−n p+O(n[ε_N p+p²+q]).

By (2),(5), this equals −nB_N a+o(1): n q≤C N(S+B_N a²)=o(1), n p²≤C N B_N a²=o(1), n ε_N p≤C N a ε_N=o(1), and n|p−B_N a|≤o(1). Uniform remainder for all numbers of blocks. An incomplete final block changes the time by ≤B_N and thus leading exponent by ≤aB_N=o(1); sandwich between consecutive complete-block survivals (for m<B_N directly sandwich whole space and one block). This proves (4). Since Ω^± masses differ by O(N^-D), their exponent difference at m≤BN is o(1); sandwich gives (4) for the actual hard Ω.

This is strictly stronger than applying a total-variation Poisson approximation, whose absolute o(1) error would not control μ(no-hit)~e^-ma when ma~log N or larger. Here we retain the relative error even if survival tends to zero polynomially in N.

## 4. Endpoint guard implications and limitations for open-flight first-return completion

For actual open flights with long durations d≫logN (e.g. d≥N^2/3/4), choose endpoint symbolic marks (future/past cylinders of depth J0=√N or smaller). If one considers only an interior no-hit interval separated from these two endpoint marker groups by free symbolic gaps g=C log N, then (3) factors its probability **relatively** from the endpoint product, regardless of tiny individual endpoint atom probabilities. Applying (4) to that interior interval yields exact survival exp(−d a+o(1)) when total removed endpoint/guard length O(J0+g) has a(J0+g)=o(1). One can include arbitrary additional positive/cylinder endpoint guard tests separated from the interior similarly. This supplies a product endpoint law for a **buffered** interior-no-hit open flight (with unspecified visit behavior in the separating gaps), which is already a useful exact scalar denominator factor. For strict full first-return no visit at ANY intermediate date, those remaining gaps must also be controlled.

Classically their bad mass is small in aggregate under broad endpoint membership: given x∈Ω, probability of another Ω visit within 1..G, G=O(√N+logN), is ≤(S+2G a²)/a for G≥L, by return-free/short overlap and relative long mixing. Under the sparse regime and choice of T large, this tends to zero: S/a≤C J[Δ L+λ^-T] (=o(1)), G a=o(1). The corresponding terminal bound by area invariance is identical. This is a genuine conditional **broad endpoint** early-return cap; not a claim uniform for each tiny individual Gibbs endpoint atom (a fixed future/past word may force an early visit). To complete strict first-return endpoint product, need handle those endpoint-dependent guard exclusions as parts of the true endpoint measures or by operator-norm signed aperture control, maintaining relative survival and polynomial entropy. We do not silently assume uniformity per atom.

In particular (4) suggests missing absorption factor exp(−a d_i) per long open flight, so completing all first-return interiors on a total clock m might multiply positive chart libraries by exp(−ma), potentially competing with their observed positive exponential rates at total effective dimension ~N a. But (4) concerns **classical area/probability weights only**. Quantum guiding soft-return block Q U and exact W6 marked phase interactions are not classical survival probabilities: connecting them requires an actual marked transfer theorem at this sparse shrinking aperture, and signed path interference may be decisive. No inference that quantum exterior trace decays by exp(−ma), no BGS pair law, and no claim that the previously proved unrestricted open-flight selected profile is a first-return profile. Those are the precise remaining bridges.
