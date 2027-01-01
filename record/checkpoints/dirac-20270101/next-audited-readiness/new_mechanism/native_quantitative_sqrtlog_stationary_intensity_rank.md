# Quantitative native stationary intensity rank throughout a square-root-logarithmic clock block

**Actual stronger asymptotic theorem.** Retain the literal unheated zero-character U_N, τ=10⁻⁸⁰, N=41^n, original physical position Gram P=|ψ_i(x)|², J=11ᵀ/N and B_c=PPᵀ−J. There are absolute constants c₁,c₂>0 and sufficiently large native dimensions such that

    #{ eigenvalues β of B_c with β≥c₁/N } ≥ c₂ sqrt(log N/log log N).       (1)

The first constant uses only fixed-map classical bounded distortion and the second the fixed analytic estimates; no effective dimension onset is asserted. This strengthens the sparse powers-of-two loglog theorem (SHA 3923580f9015d06cd8bccea5ee6da21c0b04e0774f5ecff0317267a19ea8cae8) by a new all-clock **relative reciprocal-gap estimate for nearby initial vertical branches**, with no chronological clock ratio needed. Every clock in a full growing contiguous sufficiently-short positive block contributes quantitative diagonal transversality. This still does not give a positive fraction of N stationary overlap modes or handle the signed Heisenberg scalar.

The proof retains the bunched invariant endpoint slopes, exact real phase separation, an elementary fixed-interval analytic propagation and the true uniform open-contour kernel. Its new ingredient is that if two nearby trajectories have initial momentum difference small compared to the inverse horizontal derivative scale of either, then their first common length-m horizontal products are comparable with distortion exp(O(t log(1/t))) independently of m. This replaces the earlier sparse-clock requirement.

## 1. Quantitative within-clock and sparse cross-clock phase separation

Use the notation and constants of the bunched slope theorem §§1–3. In particular write f_t for the actual classical map, t=τ/(2π), w_u=−1/sqrt2, w_s=+1/sqrt2. Its strong cone gives horizontal derivative multiplier>4 after first vertical step and projective contraction ≤1/16, with ||Df_t^±||≤8. Its invariant slopes have uniform C¹ cap O(t) relative to constants and first-order expansions s_{u,s}=w_{u,s}+t h_{u,s}+O_{C¹}(10²⁷|t|^{3/2}), where h_u,h_s are the explicit absolutely convergent endpoint harmonic series of that theorem with C^{1,1/2} norm≤10¹⁰. Finite-time slopes converge to the invariant ones in C¹ at rate C .6^m; their **value** difference also contracts at rate C(1/16)^m by the very same value-only fractional-linear contraction.

For each diagonal branch of clock m write its actual endpoint momenta p_in(q),p_out(q) on original position lifts, and B_m=∂_{p_in}Q_m<0 at its actual trajectory. Let b_m^*(q)=−1/B_m(q)>0 (not the arithmetic branch count b_m). Then

    p_in′(q)=s_s^{(m)}−b_m^*,      p_out′(q)=s_u^{(m)}+b_m^*,
    φ_m″(q)=s_u^{(m)}−s_s^{(m)}+2b_m^* .                            (2)

The following additional bound is uniform over all branch labels and clocks:

    |d_q log b_m^*(q)| ≤ C |t|.                                    (3)

To prove it, the full derivative of the diagonal orbit with respect to q starts at (1,p_in′)=(1,s_s^{(m)})+(0,1/B_m). The first summand is the preimage-vertical direction for the actual m-step map. At intermediate j<m its slope belongs to the backward cone (it is a backward iterate of the final vertical), so its horizontal magnitude contracts forward by ≥4 at each such step. The final vertical vector is bounded by the last derivative norm≤8 times the previous length. Thus this summand's norm at time j is ≤C4^−j also at j=m, adjusting C. The second summand is the forward image of the initial vertical scaled by 1/B_m; at j≥1 its horizontal magnitude is |B_j/B_m|≤4^{-(m-j)}, with slope in the unstable cone, and at j=0 its norm obeys the same bound up to the absolute first-step denominator. Consequently the entire diagonal Jacobi field at time j is ≤C(4^−j+4^{-(m-j)}), whose sum over all dates is absolutely bounded uniformly in m. The logarithm of |B_m| is the sum of the first vertical horizontal-multiplier log and the subsequent logγ(z_j,w_j), where w_j is the transported initial vertical **slope**. Their z derivatives are O(t), because D²f_t=O(t) and denominators≥fixed constants. The derivative of w_j in q obeys the 1/16 projective recursion with forcing O(t) times the just-summable orbit Jacobi field; its initial derivative is also bounded by O(t)|z′₀|. Summing this derivative recursion gives Σ|w′_j|≤C|t|. The w derivative of logγ is uniformly bounded. This proves (3). All constants can be kept ≤10¹⁵ using the elementary real flow and cone bounds of the predecessor.

We claim that for every sufficiently large fixed clock m, every pair of its distinct branch phases φ,ψ, and every integer k,

    sup_{0≤q≤R} |φ′(q)−ψ′(q)−k| ≥ e^−(10m),                       (4)

where R=10²⁰ is a fixed interval; and the same bound with m replaced by max(m,n) holds for every pair of branches of two sufficiently large clocks n>m, with no clock ratio assumption. No dependency of R on the clocks occurs.

**Within-clock quantitative version.** Suppose |ε(q)|=|φ_2′−φ_1′−k|≤σ=e^−(10m) on [0,R]. The final branch momentum separation δ(q) is positive between zero and one after a cyclic branch representative choice, and can be arranged δ(0)≤1/2 by swapping and a whole-period branch shift (only the integer k changes). By positive twist and ||Df^m||≤8^m, δ(q)≥8^-m, since different input labels differ by at least one unit of the initial position coordinate and ∂_q_in p_out=−1/B_m≥8^-m along that interpolation. The initial momentum difference mod integer is δ−ε, so both endpoint torus separations≤δ+σ≤2δ for large m. The logarithmic reciprocal comparison of the bunched slope proof applies verbatim with factor two: intermediate torus differences≤2δ·8^min(j,m−j), and the ratio of the two reciprocal B's differs by at most Cδ(sqrt8/4)^m. Hence (2) gives |δ′|/δ≤C|t|+Cρ^m, ρ=.8, by the finite slope derivative cap.

As in that proof use affine endpoint paths p_out(0)+w_u q,p_in(0)+w_s q and a constant δ₀=δ(0), with approximating errors on [0,R] bounded by C R(|t|+ρ^m), and δ varying by the corresponding small relative factor. Here C≤10¹⁵ is sufficient for the nondecaying terms, so R=10²⁰ and literal t still make these errors negligible for the half-Hölder difference quotients. The actual signed initial displacement is δ−ε; in the stable slope difference it may be replaced by δ with error ≤C|t|σ (since slope derivative cap O(t)), and after dividing by tδ this is ≤Cσ8^m. Equations (2), (5) of the bunched slope proof, and its reciprocal difference show

    ε′/(tδ) = H_u(q)−H_s(q)+error,  ||error||∞<1/10                 (5)

for all sufficiently large m, where H_u,H_s are the affine first-order p-difference quotients exactly as in its §4 (δ₀ may be signed when branches are swapped). All decaying terms divided by t tend to zero; remainder relative is O(10²⁷ sqrt(|t|)); replacing endpoints uses their half-Hölder C¹ bounds. The stable initial δ discrepancy just accounted for is exponentially small. The terminal ν=8+1/sqrt2 coefficient of H_u−H_s has modulus>11, and all other frequencies separated by ≥1, with total absolute coefficient sum≤10⁹. Its normalized Fourier projection at ν on [0,R] therefore has modulus>10.

On the other hand integration by parts gives

    |(1/R)∫₀ᴿ [ε′/(tδ)]e^(-2πiνq)dq|
         ≤ (σ8^m/|t|)(2/R+sup|δ′/δ|+2πν) →0.

This contradicts (5), proving (4). A negative δ representation would work identically via absolute values in the quotient and its sign; the cyclic choice above is simpler.

**New relative horizontal-product lemma, without clock-ratio assumption.** Start two true classical points on the same initial vertical fiber with initial momentum separation δ_in on the circle (choose the shortest lift). Let their respective horizontal derivatives at dates m<n be B_m and B_n, each for that point's own initial vertical. Write b_max=max(1/|B_m|,1/|B_n|). If

    |δ_in| ≤ b_max/|t|,

then for all sufficiently large m,

    |B_n| ≥ 3|B_m|,       so b_max=1/|B_m|.                           (6a)

Here no assumption is made of equal endpoint momenta. To prove this, sharpen the uniform distortion in the all-fixed-clock frontier: on any initial p segment whose lifted output horizontal image at a date j has length at most one, the log of its horizontal derivative varies by at most C|t|, not just C. Indeed the earlier backward-growth cone bounds give a uniformly summable pair-state difference. The projective difference recurrence is now forced by D_z R=O(t), and its starting vertical image slope derivative is O(t), so the sum of slope differences is O(t) as well. Since the state derivative of logγ is O(t), and the w derivative is bounded, the same log-product telescope is O(t). The constant can safely be bounded by 10¹⁵ using the displayed cone and real flow constants. Thus distortion on every such segment is ≤exp(C|t|)<2.

Take as reference the point and clock r∈{m,n} with the smaller |B_r| (larger reciprocal). Choose an integer s>0 independent of the clocks, for instance s=200, so that 4^-s/|t|<1/4. The actual horizontal derivative B_j along the reference vertical satisfies |B_j|≤4^{-(r-j)}|B_r|. Hence for j≤m−s, |B_j δ_in|≤4^-s/|t|<1/4. The initial interval between the two points (using the integer-adjusted lift, which changes neither derivative nor torus orbit) must then have output horizontal length <1 at date j. Otherwise its first subsegment reaching length one would by the just-proved bounded distortion need length ≥1/(2|B_j|)>|δ_in|. In fact its output horizontal length is ≤2|B_j δ_in|, and output vertical separation no larger by the slope cone. Summing these actual pair-state distances through m−s is bounded by an absolute constant using geometric horizontal growth. The remaining s dates cost only O(s) in torus distance. As before the slope-difference recursion is forced by O(|t|) times these distances, so its sum, and hence the log ratio of the two first-m horizontal derivatives, is bounded by C|t|(1+s). At literal t it is less than log(4/3). Thus the first m derivatives of the two paths are within factor 4/3 of one another, irrespective of which was the reference. The longer path's remaining positive horizontal multipliers have size>4; its full |B_n| is therefore at least 3|B_m|. This proves (6a), even if the choice of smaller derivative initially was ambiguous. This relative comparison is why no homogeneous worst-case λ-vs-perturbed-λ discrepancy over long times is needed.

**All cross-clock quantitative version.** Let n>m. Assume the analogous |ε|≤σ=e^−(10n). Compare p_out on the two clocks modulo integer by shifting representatives so δ(0)∈[-1/2,1/2], and use a continuous lift δ(q)=p_out,n−p_out,m−integer on the whole interval. The corresponding initial difference mod integer is δ−ε. Unlike the same-clock case δ might vanish, so split into two regimes. At every q set b_max(q)=max(b_m^*(q),b_n^*(q)), which by (3) varies only by relative O(C|t|R), and satisfies b_max≥8^-m. The finite slope **value** tails at these two different clocks are O(16^-m), negligible relative to b_max. Thus

    |δ′| ≤ 10¹³|t| |δ| + 2 b_max + C16^-m,
    ε′ = (s_u(q,p_out,m+δ)−s_u(q,p_out,m))
       − (s_s(q,p_in,m+δ−ε)−s_s(q,p_in,m))
       +2(b_n^*−b_m^*)+O(16^-m).                                 (6b)

Periodic integer endpoint shifts do not change slopes. Let b₀=b_max(0) and set M_s=10¹³. If |δ(0)|≤ b₀/(100 M_s |t|), the scalar differential inequality and fixed tiny M_s|t|R show throughout [0,R] that both M_s|t| |δ| and M_s|t| |δ−ε| are ≤ b₀/20 for large m. In particular |δ−ε|≤b_max/|t| at every q, so the exact relative-product lemma (6a) implies b_m^*=b_max and b_n^*≤b_m^*/3 pointwise. Then (6b) makes ε′≤−b₀ for all q, impossible since |ε|≤σ≪b₀. No division by δ occurs in this regime.

Otherwise |δ(0)|>b₀/(100M_s|t|). The differential inequality, or a bootstrap while |δ|≥|δ(0)|/2, gives

    δ has constant sign, |δ|≥|δ(0)|/2,  |δ′/δ|≤ C M_s |t|,

and relative change O(C M_s |t| R), since this last quantity is tiny. In particular |δ(0)|≤1/2 and |δ(q)|≤.501. All finite slope value errors divided by |tδ| are O(16^-m/b₀)→0. Replacing the initial δ−ε by δ costs O(σ/|δ|) in the normalized slope difference; this too vanishes uniformly because |δ|≥c8^-m/|t|. Insert first-order invariant slopes and affine endpoint approximations as before. Now (6b) yields

    ε′/(tδ) = H_u(q)−H_s(q) + 2(b_n^*−b_m^*)/(tδ) + error,

with sup error<1/10. The extra reciprocal term has absolute size ≤C·100 M_s and **absolute** variation bounded by this fixed size times O(C M_s |t|R), because each reciprocal varies relatively by (3) and δ by its signed derivative ratio. We make no lower bound on |b_n^*−b_m^*| in this regime; the estimate remains valid even when it crosses zero. Thus its normalized Fourier projection at ν differs from that of a constant by a negligible quantity; the constant projection is bounded by C·100M_s/(πνR)<1/10, using R=10²⁰ and the displayed inequalities (for instance the preceding bootstrap gives magnitude≤1000 M_s). The H_u−H_s projection remains >10, valid also for signed δ₀ since its unique coefficient modulus uses |sin πδ₀|/|δ₀|. Finally integration by parts on ε′/(tδ) bounds its projection by C σ8^m(2/R+sup|δ′/δ|+2πν)→0. This is a contradiction in the large-δ regime too. The all cross-clock quantitative separation is proved. No extremely long common lattice period or ratio separation was used.

When comparing a diagonal branch to the constant phase, no special separation is needed: (2) and the slope approximation give φ″(q) uniformly near −sqrt2 at all sufficiently large clocks, so (4) holds trivially.

## 2. Uniform analytic phase sublevel estimates on the physical diagonal

Let M be the largest clock under consideration, among all clocks in the contiguous sufficiently large fixed starting block. For every phase difference above, on the complex strip |Im q|<r for a fixed sufficiently small r>0 and real q in [−1,R+1], its derivative and all relevant integer shifts are bounded in modulus by exp(C M) (C may depend on the fixed R). This is uniform in branch labels. To verify the complex strip for the reduced action, use the same open internal equation H₀ y +∇G_t=0 centered at the bare stationary solution. Its inverse has ℓ∞ norm≤1 by the diagonal dominance 3/2−1/2≥1. For complex endpoints in a sufficiently narrow fixed strip the bare trajectory is q_j=(b_{m−j}q_in+b_jq_out)/b_m, whose coefficients are nonnegative with sum≤1. Thus the bare internal imaginary positions stay in that strip; the correction contraction from the one-step analytic Hessian bounds takes place in a sup norm ball of radius O(t), independent of m. The stationary solution is holomorphic there, and the reduced G_m is bounded by C m |t| by the exact linear stationarity displacement and bare quadratic correction. Cauchy on a smaller fixed strip bounds the endpoint derivatives as well. The explicit bare quadratic phase and ℓ<b_m≤6^m give the exp(C M) upper bound above. Integers k with larger absolute value cannot be relevant on q∈[0,1].

For completeness an elementary analytic estimate supplies the needed sublevel rate without assuming finite-order nondegeneracy uniform in m. Let f(q) be any of these real analytic phase-derivative-minus-integer functions, with holomorphic bound M_f≤exp(CM) on the fixed strip and, by (4), a value of modulus ≥exp(−10M) at a point in [0,R]. Take a fixed disk radius r₁ small enough that disks of radius 4r₁ throughout this interval are in the strip. Hadamard three-circles implies

    sup_{|z−x|≤2r₁}|f(z)| ≤
        (sup_{|z−x|≤r₁}|f(z)| · M_f)^(1/2).

Propagate the lower bound along a chain of overlapping r₁ disks from its point to any x∈[0,1], with successive center distance≤r₁. The total number of disks is bounded by a constant depending on R,r but **not on M**. Thus every such complex disk at x has supremum≥exp(−C_R M), with fixed constant possibly huge. At real x take Taylor expansion on the disk of radius 2r₁. Cauchy makes the tail at radius r₁ after degree D≤C_R′ M smaller than half this lower bound, choosing a sufficiently large C_R′. Therefore some j≤D has

    |f^(j)(x)| ≥ exp(−C_R″ M),

using that r₁<1 and j!≥1. Upper derivatives through D+1 bounded by exp(C M) (D+1)! r₁^−(D+1) show that the same jth derivative remains ≥half this lower bound on a real neighborhood of radius exp(−C_R''' M log(2M)). A regular fine mesh on [0,1] therefore covers the interval by at most exp(C_R'''' M log(2M)) such neighborhoods.

On any neighborhood where j≥1 this derivative lower bound yields the elementary sublevel estimate length{|f|≤ε}≤C j²(ε/γ)^{1/j}, where γ is the derivative lower bound. To see it, from a set of length L choose j+1 separated points at spacing≥L/(2j) and apply the divided difference formula of order j (some derivative/j!); denominators lower bound via that spacing, while all function values have magnitude≤ε. The j=0 neighborhoods contribute nothing for ε<γ. Hence for ε<exp(−C_R M) the whole sublevel is bounded by

    |{q∈[0,1]: |f(q)|≤ε}| ≤ exp(C M log(2M)) · ε^(1/(C M)),        (10)

with one fixed sufficiently large C. This uses the fixed-interval lower separation, not a phase period growing with m. Constants are huge but independent of M,N.

## 3. Uniform true comb oscillation at short growing clocks

Use M=M_N=⌊c_* sqrt(log N/log log N)⌋ for a sufficiently small fixed positive c_*, and the whole list m=m_*,m_*+1,…,M, with m_* a fixed sufficiently large integer so §1 applies. Let ε=N^-1/10. The sublevel bound (10) tends to zero faster than exp(−C′ M) for every fixed C′: its negative log term has size log N/(C M). By the choice of a sufficiently small fixed c_*, this is larger than twice the positive C M log(2M) term, leaving a margin growing as M log(2M). Sum over the at most exp(C M) relevant integers and branch tuples, or retain the uniform bound. On the N-grid the fraction with distance of φ′ to the integers≤3ε is at most the continuous sublevel measure with width 4ε: by the derivative upper bound exp(C M) the entire mesh interval of any such point is included for large N, since exp(C M)/N=o(ε).

For any of the within-clock distinct, cross-clock, or constant comparison phases φ, and smooth amplitude A of value and first derivative bounded by exp(C M), it follows that

    N^-1 Σ_{x=0}^{N−1} A(x/N)exp(2πiN φ(x/N)) = o(exp(−C′ M))       (11)

uniformly, for every fixed C′. Proof on the good portion: multiply by a periodic Lipschitz cutoff in φ′, zero for distance≤2ε and one beyond 3ε. Let r_x=e^{2πiN[φ((x+1)/N)−φ(x/N)]}. It differs from e^{2πiφ′(x/N)} by O(exp(C M)/N), so the cutoff is supported where |1−r_x|≥c ε. Divide the weighted amplitude by 1−r_x, taking zero where cutoff zero. Its supremum and total discrete variation are bounded by C exp(C M) ε^-2, by the derivative bounds on A, φ″, cutoff gradient O(1/ε), and the adjacent variation of r_x. This estimate also holds across the first nonzero cutoff boundary by its Lipschitz zeros. Discrete summation by parts telescopes weighted differences of consecutive exponential phases and gives normalized bound exp(C M) ε^-2/N, negligible. The rejected portion is bounded by amplitude times the just-established sublevel fraction. This proves (11).

The genuine open-chain contour formula also has a uniform leading error at all these short growing clocks, before periodization. Its estimate follows directly by stationary rescaling, not propagation of m separate kernel approximations. The uniformly coercive centered contour as in fixed_power_plane_comb_flatness.md is straight u−iu in a fixed neighborhood. Restrict its scaled coordinates y=u/sqrt h to |y_j|≤h^-1/10. The summed third or higher Taylor error in the exponent after extracting the quadratic is ≤C m h^{1/2−3/10}=C m h^{1/5}, because interactions are only adjacent coordinates and their derivatives uniform at the literal coupling. The exact one-step amplitudes B_h have uniformly bounded derivatives in h and spatial strip; replacing their product by that at the stationary root costs at most C^m m h^{2/5} there, with the rescaled gaussian bound for integration. The straight-contour Jacobian is constant. Outside that cube the product coercivity bound (quadratic up to a fixed radius, then linear saturation) gives integrated tail ≤m C^m exp(−c h^−1/5) after rescaling, also for the leading Gaussian. Thus

    K_m(Q,q)=c_m (2πh)^−1/2 sqrt(F_{t,m,Qq}(Q,q))e^(iF_{t,m}/h)
                +O(h^−1/2 C^m m h^{1/5})                         (12)

uniformly in real endpoints and all chosen m≤M; |c_m|=1 from the fixed negative Hessian signature and one-step prefactors. The exact leading mixed derivative is the Schur-complement corner formula proved in the all-fixed-clock frontier. The contour error grows at most exponentially in m; M≪log N, so every stated error vanishes. The leading amplitudes and their first q derivatives on the diagonal are bounded by exp(C M), by the uniform polydisk endpoint bounds above, Cauchy, and F_{t,m,Qq}=1/|B_m|≥8^-m. Hence they meet (11).

After exact periodization over at most 6^m images, (12) gives each diagonal entry as its full sum of leading branches N^-1/2 plus an error bounded by N^-1/2 exp(C M) N^-1/5. Squared diagonal column norms and cross-column inner products now use (11) and sum at most exp(C M) terms. The incoherent diagonal masses are uniformly lower bounded c₀>0 by the actual all-clock classical bounded distortion, and every branch cross term, every different selected clock cross term, and every projection on the constant vector is o(1/M), uniformly. Therefore the Gram of the centered diagonal power columns for the selected list has smallest eigenvalue ≥c₀/2 eventually.

## 4. Quantitative min--max conclusion

The phase input columns (z_i^m)_i over the selected clocks have Gram with diagonal N and off-diagonal p_{n−m}=Tr U_N^{n−m}. The established actual fixed-plane-comb bound gives |p_d|/N≤C₀^|d|/sqrt N for 0<|d|≤M. Thus on the selected list its Gram has operator norm≤2N eventually. Since the centered diagonal columns equal (P−J) applied to exactly those phase input columns, min--max now gives at least the number of selected clocks eigenvalues of (P−J)*(P−J), hence of B_c, ≥c₀/(4N). The contiguous block contains M−m_*+1≥c₂ sqrt(log N/log log N) clocks eventually. This proves (1).

**Limits and dependencies.** This proof uses genuine m-dependent open contour error bounds only through m≤c_* sqrt(log N/log log N), quantitative separation from §1, and actual classical bounded distortion. It is not a trace formula at arbitrarily growing m or a statement about intensity rank scales comparable to N. The earlier finite 70-clock and unrestricted fixed-clock analyses motivate but do not imply this explicit growing count; the all-clock quantitative relative derivative comparison and fixed-interval analytic propagation are essential. In particular a global matrix-log floor requiring a *positive fraction* of N modes ≥c/N is still open, as is native J₂/Sine₂.
