# Full native early Kac density from the positive offdiagonal commutator energy: rank-linear stability without intensity conditioning

**Exact finite identities and a full (nonselected) sufficient asymptotic criterion.** This is an actual operator route independent of all selected W6 flight families. Keep the unmodified literal U_N (or any N-point unitary), W=U_N⊗bar U_N, P the rank-N physical coincidence projection, Q=I−P. Define the positive semidefinite physical offdiagonal commutator metric S_Q=Q(I−Re W)Q|_Q, and for a>0

    D_N(a)= (1/N) Tr [I_Q+(a²N²/2) S_Q]^-1.                 (1)

No invertible full intensity Gram, no cyclicity, no lower bound on smallest eigenvalues of S_Q, no nonnormal exterior or Cayley ratio necessary. At the literal map (1) is eigenvector-free and positive, on the full physical offdiagonal space. The statement

    lim_(a↓0) limsup_(N→∞) a D_N(a)=1                         (2)

is EXACTLY equivalent to vanishing dimension-first early raw form-factor mass lim_(η↓0) limsup_N ∑_(1≤m≤ηN)|Tr U_N^m/N|²=0, and therefore sufficient for the actual unit component density / early Kac condition of the full unheated native process. The converse from mere unit density without pair moments is not asserted. This positive operator criterion is stable under ANY rank-O(N) surgery of the positive Hermitian metric, unlike the usual rank-o(N) tolerance for a fixed microscopic form-factor band. The actual asymptotic (2) for the literal fixed map is not proved here. No actual V_N or full Sine₂ closure. The underlying scalar Poisson and interlacing facts are classical; their direct combination here singles out the full positive physical commutator metric sufficient for an early Kac test without the previous inverse-intensity pencil conditioning. The related exact microscopic positive pencil criterion in 60f1038a asks a full family of target values at fixed a for the entire form factor; we instead need only this broad second limit, and use no skew pencil.

## 1. Exact full-spectrum Poisson identity and compression

Let S_full=I−Re W≥0. Write q_m=Tr U_N^m/N; on an ordered eigenphase difference θ of U_N, the S_full eigenvalue is 1−cos θ=2 sin²(θ/2). Put b=aN, s=sqrt(1+b²), r=(s−1)/(s+1)∈[0,1). Then elementary factorization of A−B cos θ with A=1+b²/2, B=b²/2 gives the exact Poisson Fourier identity

    [1+(b²/2)(1−cos θ)]^-1
       = (1/s)[1+2∑_(m≥1) r^m cos(mθ)].                    (3)

Indeed A²−B²=s² and r=(A−s)/B=(s−1)/(s+1). The Fourier series converges absolutely at all finite b. Summing over ALL N² ordered gaps (including stationary diagonal multiplicities and any repeated phases) gives

    (a/N) Tr [I+(a²N²/2)S_full]^-1
        = (aN/s)[1+2 A_N(a)],
    A_N(a)=∑_(m≥1) r_N(a)^m |q_m|².                        (4)

No averaging over matrix ensemble, no rank-one probe and no subtraction of two large complex terms. All nonnegative Fourier coefficients match the ordinary squared trace exactly.

The full Hermitian S_full and S_Q satisfy ordinary compression interlacing. For a nonnegative decreasing function bounded by1 on the positive reals, the sum on full minus sum on a codim-rank compression lies between 0 and that rank (use ordered eigenvalues and monotonicity). Here codimension is N. Hence at every finite N,a

    0 ≤ (aN/s)[1+2 A_N(a)] − a D_N(a) ≤ a.                 (5)

This statement includes all original repeated spectra and any nonvisible stationary directions; no need to identify the deleted spectral subspace. At each fixed a>0, aN/s→1. Also a D_N(a)≥aN/s−a automatically by A_N≥0, so its double-limit lower bound as a↓0 is always at least1. Equation (5) means (2) iff

    lim_(a↓0) limsup_N A_N(a)=0.                            (6)

## 2. Exact equivalence with the unweighted early raw-square band

Let E_N(η)=∑_(1≤m≤ηN)|q_m|². Since r_N(a)=1−2/(aN)+O_a(N^-2), for fixed η=a the minimum r_N(a)^m over these clocks is bounded below by a uniform positive constant for sufficiently large N. Thus (6) implies lim_(η↓0)limsup_N E_N(η)=0. For the converse, a naive tail upper using |q_m|≤1 would cost a divergent factor N. We instead exploit the positivity of the original *gap probability measure*: its Fourier coefficients at every integer m are exactly |q_m|²≥0. For H≥1 the complete finite Fejér block at any integer center j obeys

    0≤∑_(|m−j|<H)(1−|m−j|/H)|q_m|²
       = ∫ e^(i j θ) F_H(θ) dμ_gap(θ)
       ≤∫ F_H(θ) dμ_gap(θ)
       =1+2∑_(m=1)^(H−1)(1−m/H)|q_m|².                  (7)

Here F_H=H^-1|∑_(l=0)^(H−1)e^(ilθ)|² is nonnegative, μ_gap=N^-2∑_(i,j) δ_(θ_i−θ_j), so the inequality follows by absolute value and no bound on a possibly huge local pair count. This gives uniform full-horizon block bounds from one early Fejér mass: every contiguous block of at most floor(H/2) consecutive integer clocks has total ≤2(1+2 E_N(H/N)), by centering it at a suitable integer j so weights at least 1/2. Integer rounding harmless.

Assume lim_(η↓0) limsup_N E_N(η)=0. Fix η>0 small such that limsup E_N(η)<∞, H=floor(η N). For N large E_N(η) bounded by a constant depending on η. Split m≤H from the tail. The first contribution to A_N(a) is ≤ E_N(η). Partition m>H into consecutive blocks of length floor(H/2), and use (7) and the decreasing geometric weights. The tail is bounded by

    C(1+E_N(η)) r^H/[1−r^(floor(H/2))].

For fixed a,η and N→∞ this is ≤C(1+limsup E_N(η)) exp(-2η/a)/(1−exp(-η/a)), which tends zero as a↓0 at that fixed η. Then η↓0 proves (6). This converse relies on a true positive gap measure, not on independent or random phases. It controls the order of limits beyond a truncated trace prefix.

## 3. Sufficient for the full true Haar-port early detection and unit density

Let v one Haar vector, frozen at every first-detection step, with true return scalar B_v(z)=1−1/G_v(z), G_v(z)=<v,(I−zU_N)^-1v>=1+∑_(m≥1) q_m(v) z^m. Re G_v≥1/2; hence pointwise |B_v|²≤4|G_v−1|². In an exact eigenbasis Haar marks yield E|q_m(v)|²=(N |q_m|²+1)/(N+1)≤|q_m|²+1/N. Use analytic Parseval at radius sqrt(r_N(a)) to get, for the complete chronological coefficients b_m(v),

    E_v ∑_(m≥1) r_N(a)^m |b_m(v)|²
       ≤4 A_N(a)+4 r_N(a)/[N(1−r_N(a))].                 (8)

The last term tends to 2a for fixed a. Equation (6) implies double-limit vanishing of this positive Abel first-return law, and taking η=a as above gives the early true monitored return mass tending to zero. The maintained rank-one quantum Kac zero-scale atom theorem (`general_rank_one_quantum_Kac_return_law_density_and_distinct_intensity_endpoints.md` from raw turn-1510, exact later independent review) identifies this as sufficient for deterministic unit invariant-component density of every weak rooted subsequential local law, including rare-cluster situations and no simplicity assumption. Its reverse density implication does not guarantee (2), because early raw squared traces may still suffer escaped second-moment defects. We explicitly claim only sufficiency of this stronger positive pair criterion. This connects the previously completely signed early sector to a single direct positive physical commutator metric at broad microscopic scale, with no phase gate or replacement by another map.

## 4. Rank-linear surgery in the dimension-first density limit

For any positive semidefinite Hermitian comparison S'_Q on the same offdiagonal space with rank(S'_Q−S_Q)≤r_N (matrix rank, no small norm), ordinary Hermitian minmax changes its counting functions by ≤r_N at every threshold. Integrating monotone bounded f_b(λ)=[1+b²λ/2]^-1 against the spectral counting function gives trace difference ≤r_N (including λ=0). For an arbitrary isometric compression of codimension r_N the same bound follows interlacing. In either case

    |a D'_N(a)−a D_N(a)| ≤ a r_N/N.                        (9)

Hence any r_N=O(N) surgery leaves criterion (2) EXACTLY equivalent (taking dimension first, then a↓0). More generally if one chooses an a-dependent surgery and lim_(a↓0)limsup_N a r_N(a)/N=0, the same equivalence holds. Requirements are positivity and exact low rank, not uniform inverse conditioning or small individual gaps. In particular removing another full stationary-scale rank after the physical coincidence projection, or bypassing the near-singular native intensity directions by an explicitly justified O(N)-rank operation, is harmless for this sufficient early-density condition even though not necessarily for the fixed canonical V_N. No helpful physically justified such surgery to an already evaluated positive metric is established yet. Its gap energy scale is 1/(a²N²) in the actual position-offdiagonal commutator metric, not a mesoscopic fixed logarithmic substitute.

**Frontier.** Evaluating the true positive broad commutator trace (2) or an allowed rank-linear surrogate is now an alternative full-spectrum route independent of every selected primitive-pair family. The finite full coincidence discriminant and exact microscopic pencil identities of the current wave motivate it but are not needed as assumptions. No actual uniform-in-N evaluation of (1) at a fixed microscopic scale, no full adjacent-gap UI, full weak Sine₂, or −4/3 is claimed. Independent audit and finite controls required before registration.
