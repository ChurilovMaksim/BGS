# Fixed all-order one-target star: complete complex cancellation of the joined same-geometric pair sector

This is the fixed-k extension of 2353c237, with k≥2 rooted primitive source orbits at actual proportional clocks m_1,...,m_k, and one rooted primitive target at total clock M=Σ_i m_i. All signs are (+,...,+,−), or the global conjugate. Keep the actual fixed map, literal ordinary W6 coefficients, prescribed moving analytic ball g, and deep no-hit time ℓ from afbfb375; k is fixed independently of N. The clocks lie in any fixed positive proportional corridor. The result concerns the complete geometric-diagonal sector *after* joining the localized source roots into an M-root, not all original triples or higher-order configurations admitting any join at arbitrary cut dates. No estimate of the distinct resulting M-orbit pair is claimed.

## 1. Complete signed distinct star localization, all chronological cuts

Take one length-ℓ observation window at the start of each source, and k disjoint windows on the target at cumulative clocks t_i=Σ_{j<i}m_j, 1≤i≤k. All retained weights are one-body 1−B with B=∏q, q=1−g, on the true chronological windows. In the complete signed primitive product, every term of a finite expansion of the deletion complement contains a damped window on one shore. Its actual corrected graph operator product is factored into the finitely many disjoint marked windows and clean intervening stretches, exactly as afbfb375 §1: each designated damped window gives arbitrary inverse powers, the other windows and clean stretches bounded norm, with one nuclear end outside all windows and literal ratio correction retained. Imprimitive singleton removal is the same positive repetition argument of afbfb375. Impose pairwise geometric distinction by finite equality partitions of the k sources, as Cross0603e09d: a multiplicity-j≥2 geometric block has coefficient magnitude at most C_j |β_m|² and at most m^{j−1} independent root choices, so its deleted contribution is controlled by the actual positive no-hit mass on any one of its windows, times a fixed polynomial cost. The primitive target has strictly larger period than every source and cannot share its geometric orbit. Hence the complete distinct primitive star differs by O_D(N^-D) from its k source and k target window-marked version for every fixed D.

Independently reroot each source by its own first entry. On the target expand all k first entries a_i∈[0,ℓ), then cyclically reroot by a_1. With h_a(x)=g(x)∏_{t=−a}^{−1}q(F^t x), L=Σ_{a<ℓ}h_a, the source weights are L(x_i) and the target weight is the real nonnegative polynomial

    B_{mathbf m}(W)=1_primitive(W)Σ_{a_1,...,a_k<ℓ}
          ∏_{i=1}^k h_{a_i}(F^{t_i+a_i−a_1}W)
          1_{all k hit points in prescribed radius-9r ball}.

All target dates are their exact t_i+a_i−a_1, no retiming of source clocks. Impose hard supports only here, after the signed deletion and rerooting, at superexponential cost using the exterior g≤E_N and polynomial window multiplicities. This formula uses only a fixed number of windows per shore.

## 2. Join all original source cuts, retaining the exact physical ratios

All original rooted source points x_i are in the same small chart. Concatenate their k entire true primitive cycles in order, changing the k terminal connections. The same uniform cyclic near-bare Green contraction gives an exact M-root Z tracking this chronology with O(r) error. Equivalently recursively join the first j source cycles and source j+1, always rooted at the cut starting source x_1. At every finite stage the seam root lies in a fixed enlargement of the chart of size O_k(r), so the genuine binary join theorem applies. These two constructions give the same Z by expansivity (the sum of finitely many O(r) tracking errors stays below the threshold). Conversely, cut the M-root at the exact cumulative times t_i and close its k segments separately by the same contraction. Expansivity recovers the original roots, yielding an exact rooted bijection onto the admitted joined M-roots, even if an intermediate or final join is not primitive. No multiplicity factor occurs. Admit only those inverse source roots satisfying the original primitive/distinct and hard support restrictions.

Let K_{mathbf m}(Z)=β_M(Z)/∏_i β_{m_i}(x_i), exact literal ratio. In the recursive construction each intermediate fixed-period coefficient is nonzero and the binary ratio is bounded above/below, including repeated intermediate joins as in c9b1672b. With fixed k the same holds for K_{mathbf m}. Define

    A_{mathbf m}(Z)=1_admitted(Z) K_{mathbf m}(Z)^−1 ∏_{i=1}^k L(x_i).

The exact localized star is the same-total-clock pair sum Σ_{Z,W}β_M(Z)overline{β_M(W)} A_{mathbf m}(Z)B_{mathbf m}(W). As before, Z need not be primitive in this pair formula; W is primitive. Its geometric-diagonal Z~W sector is therefore primitive on both M shores.

On any primitive target orbit, the cyclic sum over all M rootings of B_{mathbf m}, without the hard patch, equals the cyclic sum of the product of k forward-window retention weights. Its deficiency from M is bounded by the cyclic sum of the k forward no-hit B factors. Restoring hard supports costs pointwise at most C_k M ℓ^k E_N. Since |A_{mathbf m}|≤C_k ℓ^k and ν_M=|β_M|² is exactly invariant, the actual positive no-hit estimate removes this deficiency with arbitrary inverse-power error. Thus the whole same-geometric sector equals

    M Σ_{x_1,...,x_k admitted; joined primitive}
          (∏_i |β_{m_i}(x_i)|² L(x_i)) overline{K_{mathbf m}(Z)}
      + O_D(N^-D).                                          (1)

The exact cancellation |β_M|²/K = (∏|β_{m_i}|²) overline K is the only amplitude conversion.

## 3. Positive exceptional families and short histories

Every imprimitive source and equality of two primitive source geometric orbits has exponentially small positive product measure by the argument of cecf2e24, with the other k−1 or k−2 total masses bounded. For an imprimitive final join, choose a multiple t of its proper period in [M/4,M/2]. The shifted joined orbit is equal to itself. For any one source interval I_i of length m_i on the cyclic M-clock, the measure of I_i lying outside I_i+t is min(t,M−t,m_i,M−m_i)≥c_k N (all lengths proportional, k≥2). Partition this difference by the other k−1 source intervals; on a consecutive subinterval of length c'_k N, two different source reference paths track each other to O_k(r). As before this implies a common Bowen track of length C_D logN at two dates. The independent positive product source mass of any such track is O_D(N^-D) by cecf2e24's positive periodic/Bowen argument, since k is fixed and only O_k(N²) date pairs are needed. Hence the imprimitive final join restriction can be deleted in (1) at arbitrary inverse-power positive cost after multiplication by ℓ^k. Intermediate repeated joins need not be removed at all.

Truncate each L at j_0=floor(ε logN) by the exact positive survival telescope and (4) of 6049ff4c. Every ∫L dν_{m_i}≤C and tail ≤Cexp(−c j_0 r²/G); telescope k factors in the positive independent product integral. Thus the error in (1) is at most C_k M exp(−c j_0 r²/G)+O_D(N^-D). The source hard patches are replaced by smooth buffered chart cutoffs at deep exterior cost. Replacing literal squared weights by ordinary stability weights incurs O_k(M/N) using positive product masses.

## 4. Actual cyclic corner phase and nonstationarity

Write x_i=(u_i,s_i) in the true local product chart. In the recursive join at cut starting source x_1, the seam after concatenating the first j cycles is within exp(−cN) of P_j=(u_1,s_j) (in the opposite convention swap stable/unstable labels and all signs). Indeed its first long future collar tracks x_1 and its last long past collar tracks x_j; the true bracket of their stable/unstable leaves is the unique local point with these two-sided exponentially close collar data. Uniform two-sided Green tracking, the actual chart transversality, and each collar of length proportional N give the claimed exponentially small difference, exactly as the binary seam-corner comparison in cecf2e24/800f7fd5. The same bound holds at every fixed recursive stage; intermediate actual joins are retained, not replaced by formal strings.

Let H(u,s) be a local primitive with H_{us}=ρ(u,s), the genuine physical area density, obtained by rectangular integration. The j-th binary join (between P_{j−1} and x_j, P_1=x_1) has area phase

    H(u_j,s_{j−1})+H(u_1,s_j)
         −H(u_1,s_{j−1})−H(u_j,s_j),

up to the fixed global orientation. This is exactly the true four-corner rectangle, and replacing the previous actual seam by its P_{j−1} changes the scaled phase by exp(−c'N). The k−1 rectangles telescope to the cyclic area

    J(x_1,...,x_k)=Σ_{i=1}^k [H(u_{i+1},s_i)−H(u_i,s_i)], u_{k+1}=u_1.

The product of the fixed binary half-density ratios is a bounded fixed Hölder function of the x_i (same true chart density cross ratios); the unitary feedback corrections are bounded and may be retained or dropped at O_k(N^-1). Each literal binary ratio differs from its corrected comparison relatively by O(N^-1), uniformly at proportional clocks; the product of fixed k−1 ratios has the same error. Because independent positive source product masses of truncated histories are bounded, all such relative errors cost O_k(M/N). This is not a signed replacement in the unpaired star.

Norm-uniform positive periodic equidistribution in the independent k source variables now transfers (1) to the genuine area^k oscillatory integral with phase ±2πNJ, with exponential error: truncated history product including all cutoffs and fixed half-density has C^α norm N^{C_k ε+o(1)}, while the oscillatory phase factor has polynomial Hölder norm. For fixed all coordinates except u_k, only the last rectangle contributes to its derivative,

    |∂_{u_k}J|=|∫_{s_k}^{s_{k−1}}ρ(u_k,s)ds|≥c|s_{k−1}−s_k|.

The region of stable gap ≤N^-γ has product measure O_k(N^-γ) and amplitude O(j_0^k). Outside, the same one-variable inverse with lower derivative N^-γ and Hölder Fourier translation argument of 2353c237 gives bound N^{-α+C_k ε+(2+α)γ+o(1)}. Choose small fixed γ, then ε. Thus the entire complex sector in (1) is bounded by

    C_k M [ exp(−c_k r² logN/G)+N^−c_k' ].

All constants uniform in center and proportional clocks; r^-2G=(logN)^{o(1)}. There are O(N^k) choices of k proportional source clocks, M=O(N), so normalized N^{-(k+1)} aggregation with bounded radial weights tends to zero. This proves an all-fixed-k actual complex geometric-pair elimination in the distinct primitive one-target star branch. It does not evaluate the resulting distinct same-M signed pair, nor multi-target or full common-origin Sine₂/J2.
