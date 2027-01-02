# Positive density of individually nonvanishing true exact longest-flight durations

This concerns the original finite once-counted two-orbit geometric mask, at the literal coupling, without optional radical pruning. Fix the proportional two-switch width η of the preceding macroscopic bare calculation (5cb7581a; physical geometric width 65ef97c7). Fix any interval 0<a<b<η. At every sufficiently large tower level N=41^n and every original band m, a set of at least c(a,b)N different integer durations l with −bN≤2l−m≤−aN satisfy

    Re [U(m,l;τ)−U(m,l+1;τ)] ≠ 0,       τ=10^−80.                                  (1)

Here U(m,l;t) is the same full unmarked signed union for occurrence of a mutual hard maximal run of length AT LEAST l among distinct primitive geometries. Thus (1) is the actual signed statistic of the mutually exclusive geometries whose *longest* mutual run has length *exactly* l, not two incompatible choices of the same pair or flags conditioned on their private slip. The centers below depend only on N and m mod 2. At each N any nonempty nonnegative real algebraic weighted sum over any of the displayed true sectors (even mixing the band clocks) is likewise nonzero. We prove a uniform NEGATIVE lower magnitude bound for the bare witnesses, not a sign, scale, approximate rank, or density of detectable magnitudes after specialization. A positive shift of both numerical endpoints a,b can be taken arbitrarily small **but is fixed** before letting N grow.

**A genuinely signed discrete difference.** Use the exact bare series of 5cb7581a (2), already justified with exp(−cN) error throughout |q|≤ηN. Write T=log_λ(AN), T_d=T−log_λ(1−λ^−d), H(z)=∫_{z/λ}^z sin(t)/t dt, and

    J_d(q)=Σ_{v∈ℤ} H(λ^{T_d−v}) H(λ^{T_d−d−q+v}),     L=d+q−2T_d.

Let h=1−1/λ, λ=3+2√2. For z≤1 the sharp elementary bounds h sin(1) z≤H(z)≤h z follow by monotonicity of sin(t)/t and integration over the actual annulus. For any z>0 one has |H(z)|≤C min(z,z^−1). When L≥1, the common central interval T_d≤v≤d+q−T_d has between L−1 and L+1 integers, and each summand there lies between h² sin²(1) λ^−L and h² λ^−L. Outside this interval the absolute product is ≤C² λ^−L λ^{−2dist(v,[T_d,d+q−T_d])}. These two tails sum to ≤C' λ^−L uniformly in all fractional parts. Apply the lower estimate at q and the upper estimate at q+2, without assuming any monotonicity of H at large argument. It gives

    J_d(q)−J_d(q+2) ≥ [h²(sin²(1)−λ^−2)L−C''] λ^−L .                             (2)

The coefficient of L is strictly positive (sin(1)>1/2 and λ>5). Consequently, for a sufficiently large fixed B, if q_d is a nearest integer of parity m to 2T−d+B (choose the smaller at ties), the difference at q_d is ≥b_B>0 for all d≥1: T_d−T is uniformly bounded, so L=B+O(1). The bound is uniform over both clock parities. The signed two-sided convolution bound |J_{d'}(q)|≤C(1+|d'+q−2T_{d'}|)λ^−|d'+q−2T_{d'}| gives, for fixed c>0 independent of B,

    |J_{d'}(q_d)−J_{d'}(q_d+2)| ≤ C_B exp(−c|d'−d|).                             (3)

**A positive-density sieve for isolated fixed-order slips.** The exact original bare weights K_{d,N} equal 1 if 5 does not divide d, otherwise 41^{2min(n,1+v_41(d/5))}. Choose a',b' with a<a'<b'<b, and then choose a sufficiently large FIXED integer s and P=5·41^s. Candidate d in [a'N,b'N] are d=P t with 41 not dividing t. There are (40/41)(b'−a')N/P+O(1) of them. At each such point, for n>s, K_{d,N}=41^{2(s+1)}. For 0<|e|<41^s, if 5 divides d+e, the valuation of (d+e)/5 equals that of e/5; otherwise K=1. Hence K_{d+e,N}≤C(1+|e|)² locally with an absolute constant independent of s,d,n.

For d' outside [a'N/2,2b'N] its total weighted impact on (3) is O_B(N²e^{−c' N}) by K_{d',N}≤N². Inside this extended interval, remove a candidate d whenever there is a positive d' divisible by 5 with |d'−d|≥41^s, u=v_41(d'/5) and |d'−d|≤C_0(u+1), with C_0>4 log(41)/c fixed. Then all survivors obey K_{d',N}≤exp(c|d'−d|/2) for the remaining far pairs inside this interval (and trivially for 5 not dividing d'). Such an exclusion can only occur at u≥A_s=ceil(41^s/C_0)−1. For a given u, there are ≤C N/41^u+1 possible d'; each removes ≤C(1+(u+1)/P) candidates by their P-spacing. All these u are O(log N), so counting a union by a sum gives

    #removed ≤ C N 41^−A_s (1+(A_s+1)/P)+O((1+log N)²).

Here C is independent of s,N; the lower-order term is harmless after fixing s. Because A_s grows exponentially in s, choose s large enough that at least half the candidate density survives for all large N. From the near polynomial bound, the far survivor bound, and the distant N² exponential tail, (3) gives

    Σ_{d'≠d} K_{d',N}|J_{d'}(q_d)−J_{d'}(q_d+2)| ≤ C'_B

uniformly over all such survivors, with C'_B independent of s. Enlarge the fixed s at selection also to ensure b_B 41^{2(s+1)}>2C'_B+2. The single genuine slip then dominates all competitors in the *unmarked* exact-length response at this threshold. For q=q_d, l=(m+q_d)/2, the exact difference of the two bare union formulae is

    Re[U(m,l;0)−U(m,l+1;0)] ≤ −c_B (m/N)² 41^{2(s+1)} .                          (4)

The exponentially small error of both full witness formulae is included. Thresholds q_d,q_d+2 are in the original allowed strip for large N. Different candidate slips produce different integral l since |q_d−q_e|≥|d−e|−2≥P−2, and l and l+1 are ordered true thresholds. Thus at least c(a,b)N mutually exclusive duration classes have the strict bare sign for every m. In particular any nontrivial nonnegative sum of the bare witnesses has the same strict sign.

**Transfer and scope.** At every fixed N,m the exact two masks and their difference are fixed finite sets of raw conjugacy labels, independent of the analytic coupling parameter. Their original real sums are finite exponential polynomials with algebraic frequencies and coefficients as in TRACE1958 §1 (negate the frequencies for conjugation). By the Lindemann–Weierstrass specialization in 0ebb4245 §4, equality to zero at the literal nonzero algebraic τ would force equality to zero at 0. This contradicts (4), for the individual masks and every specified finite nonnegative algebraic sum alike. This conclusion about disjoint exact-duration support is not implied by extensive Toeplitz rank alone: a cumulative step has just one nonzero difference and can have full Toeplitz rank. The argument does not bound the literal sizes from below and does not settle the critical J2 signal or weak Sine₂.
