# Sharp positive / negative / positive separation at three consecutive admissible dimensions

The same original full signed observable at τ=10⁻⁸⁰ satisfies
    Q_{3^108−2}/W > 18,488,   Q_{3^108}/W <−0.10,   Q_{3^108+2}/W >10.59 .
These are consecutive allowed odd dimensions, not times in one dimension. The central inequality is proved by [fractional spectral transport](heis_physical_fractional_transport_ternary_20261203.md); both neighboring certificates are below. This is a finite theorem, not an infinite-sequence obstruction at a fixed nonzero coupling. It concerns a specifically normalized comparison statistic, not eigenvalue spacing itself. The right-hand side 18,488 is in W units; it is not raw Q nor a percent change.

## The left neighbor

Neither certificate uses a numerical eigensolver or an unproved primality test. N=3^108−2=601·52631·106900421090874596152461517302068995360899089 is squarefree; all three displayed factors are prime. The exact bare clock is R=111042812408145986753369401097524168931133927660. Its factors are 2²·3·5·277·6681276318179662259528844831379312210056193; Pocklington/trial divisions and the norm-one group powers for R and all R/p are in the standard-library replay. Thus M^R is a scalar with true minimal projective period R, and the complete multiples in the open window are kR, 30452≤k≤60902. Since N/R≈30451.245 there are 30,451 of these times. No time outside that list is presumed to have zero trace.

Use the node bounds in mathematics/fixed-map/shared_return_orders_20261130.md, especially “Conditioning the determinant content on the dimension”, and the underlying real-trace expansion in log_free_chronological_return_20261130.md. Put K=∏_{p|N}(1+1/p), d#=Σ_{d|N} φ(d)/d≤8, z=|τ|N^{3/2}, F=593/500. All 32 ordinary symbol labels u have norm u₁²−2u₂² coprime to this N; all are invertible in the quadratic algebra, so their S-orbit has length exactly R. For all 1,024 ordered label pairs D_uv=gcd(det(u,v),det(u,√2v)) is nonzero and ≤163, coprime to N. Both assertions are exactly replayed in the source coordinates (and follow simply because the smallest prime is 601). Therefore every orbit repeat L_u=1 and every gcd(N,D_uv)=1. An interval of k≤R consecutive transported Weyls from one input label is an orthonormal subset. By triangle over input coefficients its linear bound is a√(k/R) with a=F z√(R/N).

For the fourth/chronological bound use the cited full-period coefficient Z=2Σ_{u,v}|c_uc_v|√[(gcd(N,D_uv)+4/3)min(L_u,L_v)]≤2F²√(7/3). The node scale b=(Z/√2) z² √[K 2^ω (R/N) d#] is therefore bounded with ω=3,d#≤8 by b=F² z²√[(14/3)·8·K·(R/N)·8]. This keeps the actual tiny period ratio rather than a global worst-case bound. Both estimates hold for every contiguous subblock with its required time fraction. The real trace lemma implies ε=||ρ^{-1}U^R−I||²_{HS,N}≤a²+26ab+11b²/2<3.675×10^-10. Numerically the upper inputs are a<1.337×10^-5 and b<5.391×10^-7. The actual scalar comparison, not an orbit-count ansatz, now controls every k return:
    |Tr U^{kR}|/N ≥ Re tr_N(ρ^{-1}U^R)^k ≥1−k²ε/2 .
All these right sides are strictly positive. Sum their squares against ALL their original nonnegative weights. Dropping other squared traces is safe for the lower bound, while the ENTIRE subtracted N term at every original time is paid with ≤W by decreasing-weight right Riemann sum. Using the published 800-cell lower grid for w and upper continuum W gives
    Σ_{k=30452}^{60902} lo[ceil(800kR/N)](1−k²ε/2)²/WU −1 > 18488.1143 .
Both native and optimized [the left exact replay](../../computations/verification/heis_physical_left_dimension_replay_20261203.py) passed 13 prime certificates, all 1,024 label pairs and all 30,451 returns.

## The right neighbor

For N=N_+ the verified arithmetic facts are
    N=671633×5034582746116891729456744192724659405059798211
(a product of different primes), and the bare projective period is
    R=211336679933748764127405750978003027846195149545124 .
Its prime factorization is 2²·7·13·3229·8330165387·3914237455087·5514481187115914572891. Verify the factors' primality, (3+2√2)^R=1 in Z/N[√2], and for every distinct prime s|R check (3+2√2)^{R/s}≠1 in that ring. Under the original exact odd periodic Weyl action, this gives the projective period and M^R=ρ1 for |ρ|=1 by the scalar commutant. The test checks 16R<N<17R and 32R<2N<33R. There is no estimate based on a conjectural Artin density, probable-prime output or rounded structure constants.

Use the published global chronological estimate of mathematics/fixed-map/log_free_chronological_return_20261130.md (refined coefficients in “Sharpened multiplicity and final finite endpoints”). Write z=|τ|N^{3/2}, K=∏_{p|N}(1+1/p), d(N)=4. The actual scalar-return distance d_R²=||U_N^R−M_N^R||²_{2,N} is bounded by ε=a²+26ab+11b²/2 with a≤3.3z and b≤54z² K√d(N). At this specific N, ε<0.00011351. This proof's use of the uniform coefficient upper bounds does not require the separate previously tabulated worst-case all-odd finite cap or order-genericity. All prime factors here exceed the fixed label and pair contents; the cited global bounds are more than sufficient.

Set V=ρ^{-1}U_N^R. Since V is unitary, ||V^k−I||₂≤k√ε and Re tr_N V^k=1−||V^k−I||₂²/2. For every k=17,…,32 this yields a positive certified normalized absolute trace ≥1−k²ε/2. The public original 800-cell rational convolution replay with exact lower lo[i] and integral upper WU gives
    Σ_{k=17}^{32} (1−k²ε/2)² lo[ceil(800kR/N)]/WU − 1 > 10.59818 .
This is the claimed lower bound, and no assertion is needed about the individual signs of the physical path terms. It is an actual scalar trace bound at an input several orders beyond where unitarity plus |τ|N²≪1 would apply. Normal and optimized replay [the right exact replay](../../computations/verification/heis_physical_consecutive_dimension_replay_20261203.py) passed exact factor checks by Pocklington/trial division (21 primes), full order, 16 genuine unmarked scalar resonances, and rational weight sum.
