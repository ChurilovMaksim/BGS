# Concentration-compactness for all-order escaped local moments: exact closed profile cones

This is a general moment-defect classification theorem for arbitrary integer order, with a converse realization by deterministic spectra. It extends the project’s earlier quadratic profile defect ideas and the new cubic Ward construction to all orders. It does NOT prove the native BGS weak universality premise or suppress its escaped moment defects.

## 1. Definitions

For a compactly supported probability measure mu on R and integer k>=2 define its k-fold reduced autocorrelation measure by

```
T_k(mu) = pushforward of mu^{⊗k} by (x_1,...,x_k)
                                    -> (x_2-x_1,...,x_k-x_1).
```

This is a probability measure on R^{k-1}, retaining all repeated configurations. Define C_k to be the vague closure, in positive locally finite Radon measures on R^{k-1}, of the nonnegative finite conic combinations

```
sum_{j=1}^s c_j T_k(mu_j),    c_j>=0, mu_j compactly supported probabilities.
```

Closure is in the topology of integrating compactly supported continuous tests; no bound on total mass at infinity is assumed. The class of positive locally finite measures with vague topology is metrizable on local bounded subsets (and sequential convergence/diagonal approximation can equivalently be defined with the usual countable family of compact tests including local mass cutoffs). Thus every member of this closure admits a sequence of finite conic combinations converging vaguely.

For a stationary random locally finite point measure xi of finite kth local count moments, define its reduced kth moment measure R^(k)_xi by

```
integral psi(z) dR^(k)_xi(z)
= E integral chi(x_1) psi(x_2-x_1,...,x_k-x_1) dxi^{⊗k},
```

where chi is any nonnegative compactly supported continuous anchor with integral one. This is independent of chi: the kth moment measure, in coordinates (x_1,z), is translation invariant in x_1 by stationarity. On every relatively compact measurable offset set, its marginal in x_1 is a locally finite translation-invariant measure, hence a constant multiple of Lebesgue measure. Rectangle and monotone class arguments yield product dx_1 R^(k)_xi(dz). This gives independence, positivity and local finiteness. Repeated points are counted with their ordinary multiplicities (not factorial); all lower-order contributions are automatically retained.

## 2. Necessity: every lost kth moment lies in the profile cone

Let xi_N be stationary unit-intensity random point measures converging weakly in the vague point-process topology to xi. Assume

```
sup_N E xi_N([0,1])^k < infinity.                           (2.1)
```

Then xi is stationary of intensity one, has finite kth local moments, and every lower positive count power p<k is uniformly integrable along the sequence. Every vague subsequential limit of the reduced kth moment measures has the form

```
R_* = R^(k)_xi + Delta,     Delta>=0, Delta in C_k.           (2.2)
```

Such subsequential limits exist because local masses of the reduced moment measures are uniformly bounded. All assertions apply to full common-uniform-root spectral laws, without independence of any pair or higher roots.

### 2.1 Tight moments and positivity of the defect

Stationarity and covering by unit intervals give (2.1) uniformly on every compact interval, with the expected length-dependent bound via (sum n_i)^k<=s^(k-1)sum n_i^k. Lower moments p<k are uniformly integrable by the elementary power-tail inequality. The stationary weak limit has intensity one by uniform integrability of the first powers tested against continuous compact functions; kth local moments are finite by Fatou with a larger continuous compact cutoff. Stationarity passes by continuity of translations.

For a compact offset test support, the anchor and every coordinate x_i lie in one bounded interval, so R_N is locally uniformly bounded by its kth count moment. Extract vague limits of positive Radon measures by diagonal compactness. For every nonnegative continuous compact offset test psi, the corresponding anchored product integral on point measures is a nonnegative continuous function in vague topology (all variables have compact support; product measures converge locally). Portmanteau/truncation gives liminf of expectations >= the limiting expectation even without kth UI. Thus R_* dominates R_xi as positive measures. Set Delta=R_*-R_xi.

### 2.2 The exact diameter-taper block identity

For L>0 set I=[0,L) and for z=(z_2,...,z_k),

```
d(z)=max(0,z_2,...,z_k)-min(0,z_2,...,z_k),
g_L(z)=(1-d(z)/L)_+.
```

For any such stationary law, exactly as measures,

```
(1/L) E pushforward[(xi|_I)^{⊗k} by differences] = g_L R^(k)_xi.   (2.3)
```

Indeed product measure factorization in anchor coordinates shows that for fixed offsets z, the allowed x_1 with all x_1+z_i and x_1 in [0,L) form an intersection of k translates of I, of Lebesgue length (L-d(z))_+. No endpoint convention affects this length. This proves the identity without any limiting or probabilistic assumption on internal locations.

Let n_I=xi(I), and if n_I>0 set mu_I=(xi|_I)/n_I. Decompose the left side of (2.3) into counts n_I<=K and n_I>K:

```
B_{L,K}^{lo}(xi)= L^-1 E[1_{n_I<=K} n_I^k T_k(mu_I)],
B_{L,K}^{hi}(xi)= L^-1 E[1_{n_I>K} n_I^k T_k(mu_I)].
```

The n_I=0 term is zero. For each law and each fixed L,K, its high part is in C_k: it is a finite positive mixture of T_k of probability profiles on the compact [0,L], with total mixing mass bounded by L^-1 E n_I^k<infinity. The map from probability measures on [0,L] to T_k is continuous by product weak convergence and continuous difference pushforward, so this finite mixture is approximable by finite conic combinations, e.g. partition the compact probability space into finitely many sets of arbitrarily small weak-metric diameter. This uses no density of the point process or any moment independence.

### 2.3 Remove bounded counts, then remove the taper

Along the selected subsequence R_N->R_*, fix L and integer K. The low part B_{L,K}^{lo}(xi_N) converges vaguely to B_{L,K}^{lo}(xi). To see this, every test is a bounded function of the restricted point measure on I, with bound K^k||psi||. Almost surely under the limiting law there are no points at either endpoint (stationary finite intensity has diffuse mean measure), so the restriction and its count are continuous at that realization; the count is integer-valued and eventually constant, hence the indicator n_I<=K causes no discontinuity. The expected bounded function converges by weak convergence and the almost-sure continuity criterion.

The left side of (2.3) has vague limit g_L(R_xi+Delta) because g_L is continuous. Therefore the high parts converge to

```
g_L Delta + B_{L,K}^{hi}(xi)
```

and this belongs to C_k by its closure. Now let K->infinity; the limiting law has finite local kth moment, so B_{L,K}^{hi}(xi) tends to zero even in total mass. Hence g_L Delta is in C_k. Finally L->infinity gives g_L->1 uniformly on compact offset sets, and again closure yields Delta in C_k.

This is the key concentration-compactness statement, in particular valid for k>=3 where pair control alone does not determine the lost measure. It is not merely positivity of all test defects: the limiting positive measure must lie in the closed convex cone generated by one common microscopic profile on all k legs.

## 3. Sufficiency: every element of the cone is realizable with weak Sine and all lower moments

Conversely for every integer k>=2 and every Delta in C_k, there exist deterministic simple spectra of dimension N (each sufficiently large N, hence any odd subsequence) whose common-uniform-root periodic processes xi_N satisfy

```
xi_N => Sine_2,
R^(k)_xi_N -> R^(k)_Sine + Delta vaguely,
sup_N E xi_N([0,1])^k < infinity.
```

Thus their count powers p<k are uniformly integrable, all reduced moments of integer order j<k converge to their Sine values, and **if k>=3** the entire averaged CUE pair ramp also holds on every continuous compact clock test:

```
N^-2 sum_{m>=1} f(m/N)|p_m|² -> integral f(t) min(t,1)dt.
```

The latter pair-ramp assertion is not made for k=2, where the defect itself affects pair energies.

### 3.1 Realize one finite cone combination

First Delta=sum_{j=1}^s c_j T_k(mu_j) finite. Omit zero coefficients. Put M_j=floor((c_j N)^(1/k)) and n=N-sum_j M_j. Choose a Haar U(n) background, scaled in the length-N spectral circle. For each j, choose M_j-point empirical compact approximations mu_{j,N}->mu_j, perturbing locations by o(1) if needed to ensure distinctness. Place that profile around a distinct fixed macroscopic circle center (e.g. s equally spaced centers), with offsets in microscopic scaled coordinates given by those profile points. Different profile centers therefore diverge from each other in scaled distance; all cluster supports bounded for this stage. Haar background angles are simple and avoid these fixed points almost surely. The completed N phases define a random unitary spectrum from which deterministic samples will be selected.

The common-root Laplace tests of the scaled Haar background converge in probability to Sine. A direct proof uses its projection kernel, diagonal n/N<=1 and compact scaled sine-kernel convergence; for root average variance separate pairs of roots separated by at most K/N (a set of measure O(K/N)) and use cross-kernel bound O(1/(K-2R)) between two fixed compact root windows elsewhere. Determinant series tails are uniformly dominated by (window length)^j/j!; for each fixed j the determinant decouples as cross entries vanish, then let K->infinity. The finitely many inserted profiles change bounded local tests only on root sets of measure O(1/N) (or the unnecessary crude O(sum M_j/N)); hence preserve weak Sine in probability.

For reduced kth moments apply the same spatial self-averaging directly to compact anchored kth product tests. Precisely an ordinary kth product integral is a finite sum of factorial integrals over partitions of the k coordinate labels by equality; their bounded kernels are supported on one compact window. The corresponding Haar factorial moments are determinant integrals of orders <=k, with diagonals <=1. Their expectations converge to Sine. For variance, use two root windows as above; at separated windows, the factorial products use disjoint points, and determinants of order <=2k factorize uniformly as the cross-kernel entries vanish. At close windows, Cauchy--Schwarz and the uniform local count moments of order 2k bound absolute covariance uniformly. This follows from the factorial moment bound by powers of the window length. Therefore Haar background rooted kth compact product tests converge in probability. The same argument applies to every lower order and to fixed window count powers.

### 3.2 Pure profile term and vanishing mixed terms

For each compact continuous offset test psi supported in [-R,R]^{k-1}, the reduced moment measure for a fixed deterministic N-periodic spectrum is the normalized per-period sum over anchored k-tuples and their other periodic lifts, with coefficient 1/N (derive from the uniform root and integral-one anchor exactly as in the hexagonal theorem). A tuple whose offset test is nonzero has all points within 2R of one another in scaled coordinates. For sufficiently large N, no tuple from two distinct profile centers can contribute. A pure single profile term is exactly

```
(M_j^k/N) integral psi dT_k(mu_{j,N})
    -> c_j integral psi dT_k(mu_j).
```

Terms mixing s' inserted points and k-s' background points, 1<=s'<k, vanish in expected absolute value: one of the inserted points restricts all other coordinates to a fixed-size scaled interval near that profile. Sum over the at most (sum M_j)^{s'} inserted choices (and at most bounded k-dependent positional combinatorics). The expected background count power k-s' in the relevant interval is bounded uniformly in N and location by the Haar determinant factorial bound. Thus their contribution is O_R((sum M_j)^{s'}/N)=o(1), even for s'=k-1. Periodic lifts introduce at most a fixed factor for all sufficiently large N (the scaled period tends to infinity). Markov gives vanishing in probability. Adding the Haar moment convergence in probability proves the finite-combination limit.

For k>=3 the pair ramp is unchanged. The background trace statistic V_N(f) at dimension N, n/N->1, has expectation tending to the Haar ramp and variance O_f(1/N): as proved in the cubic companion, the uniform Haar fourth cumulant is O(n) via rank-n determinant logarithm and the covariance of quadratic trace energies is O(n) off diagonal, O(n²) on diagonal. Added traces are bounded in modulus by sum M_j=O(N^(1/k)), so their normalized band square cost is O(N^{2/k-1})=o(1). The mixed trace energy is bounded by the geometric mean of this and the tight background energy. Thus the whole pair ramp remains true in probability. For k=2 this argument correctly does not discard the insertion square cost.

### 3.3 Diagonal realization for every vague cone limit

Now let finite combinations Delta_j->Delta vaguely. For fixed stage j all coefficients and supports are finite, so the proofs above apply once N is sufficiently large, no uniformity across stages required. Choose a countable dense family of compact nonnegative continuous offset tests and include local cutoff tests >=1 on every compact cube, as well as root Laplace tests and (k>=3) nonnegative clock tests for the pair ramp with local cutoffs. The tests characterize vague convergence, weak point-process convergence with local tightness, and vague convergence of positive pair energy measures. For each finite stage j choose thresholds N_j increasing to infinity such that for every N>=N_j there exists a completed spectrum realizing the first j finite lists of estimates to accuracy 1/j around the stage-j targets; also require the background dimension positive and n/N near one. Existence follows from the simultaneous convergence in probability of fixed finite test lists. For N_j<=N<N_{j+1}, use stage j and pick one such spectrum. This deterministic diagonal procedure gives the asserted weak rooted and vague kth moment limits; cutoff tests ensure uniform local mass bounds to extend from countable dense tests. Common-root point measures have intensity one exactly at each N, hence tightness independent of the tests.

Finally the exact taper identity yields

```
E xi_N([0,1))^k = integral g_1(z) dR^(k)_xi_N(z)
              -> integral g_1(z) d(R^(k)_Sine+Delta)(z) < infinity.
```

The taper is continuous compactly supported, and fixed interval endpoint counts vanish almost surely under the uniform root. Finite exceptional small dimensions are harmless. This proves the uniform kth moment bound and thus p<k UI, and applies the same continuity argument as in §2.1 to identify lower-order moments. The resulting exact cone realizability therefore has a higher-order tail constraint independently certified by the moment convergence itself.

## 4. Uniform cell envelope and all escaped signed test observables

There is a useful additional property of the cone and of all reduced moment measures with a bounded kth local moment. For each unit cell C_z=z+[0,1]^{k-1}, the mass R(C_z) is uniformly bounded in z, with bound depending only on E xi([0,1])^k and k. Indeed using an anchor in [0,1] and restricting each difference coordinate to its prescribed unit cell, all k points lie respectively in k intervals of length at most two, whose positions are arbitrary. Holder bounds the expected product of their counts by the uniform kth moment for length-two intervals. A compact continuous anchor supported in a bounded interval gives the same conclusion with enlarged bounded intervals. Consequently the defect Delta in (2.2) enjoys the same uniform cell bound. In particular any family of cone approximants converging vaguely to a locally finite member, each realized as above, also has uniform cell bounds when the local masses near 0 are uniformly bounded. For a direct profile proof, partition the reference line into unit bins; a profile offset cell forces the other variables into at most two neighboring bins at translated indices, and Holder bounds each resulting sum by sum_i mu([i,i+1))^k. This sum is at most T_k(mu)([-1,1]^{k-1}), since all same-bin configurations are in that offset cube. The same bound sums over conic combinations and survives vague limits with a fixed continuous enlarged cube cutoff.

Thus if a continuous signed kernel H on R^{k-1} has finite Wiener cell norm 

```
sum_{z in Z^{k-1}} sup_{C_z}|H| < infinity,
```

then its integrals against reduced moment measures are uniformly tail-controllable under the bounded kth moment hypothesis. Along a subsequence in §2,

```
integral H dR_N -> integral H dR_xi + integral H dDelta.
```

Conversely every Delta in C_k produces exactly these signed test defect values simultaneously under the realization in §3. This gives a precise general observer-level classification, not just a construction for one polynomial statistic.

For k=3 and H=H_a the integrable signed hexagonal Ward kernel, the exact identity from the companion is

```
N^-3 sum_m a(m/N) D_m = (1/6) integral H_a dR_N
                         - N^-3 sum_m a(m/N) N m.
```

Hence under weak Sine and bounded third local moment, every subsequential defect value is (1/6)integral H_a dDelta with Delta in C_3, and every measure in C_3 is realized along deterministic weak-Sine spectra with the entire pair ramp. The simultaneous values for any finite list of such Ward weights are precisely the corresponding linear images of this closed profile cone (no claim that the image itself is topologically closed). Both signs of the canonical Ward value already follow from the rational two-profile certificate. Cubic UI forces Delta=0; conversely under weak convergence and bounded cubic moments, if every vague third moment defect vanishes, then the third count moments converge to the Sine values by g_L, yielding cubic UI (distributional count convergence at boundary-atom-free windows plus convergence of expectations). Thus this cone exactly separates the unbounded third-order obstruction from lower-order local universality.

All statements above distinguish abstract deterministic spectra from the literal BGS quantization. No actual native profile is assumed, and the theorem does not prove that the native kth moment is bounded or that its defect vanishes.
