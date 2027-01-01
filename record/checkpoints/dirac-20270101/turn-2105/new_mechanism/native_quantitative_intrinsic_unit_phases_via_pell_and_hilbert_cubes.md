# Explicit growing intrinsic unit-phase independence from the literal native map: Pell occupation arithmetic and Hilbert-cube small balls

**Actual theorem.** Keep the original U_N, τ=10^-80, N=41^n, zero character. Let all logarithms be natural, and for sufficiently large N set

    M=floor(c log log log log N),      0<c<1/(100 log 6).

Take the upper half (by size) of the odd prime clocks ≤M, denoted I_N, with K_N=|I_N|→∞. Thus every clock in I_N also tends to infinity. Sample just one uniform physical position x∈{0,...,N−1}. Define Y_m(x)=sqrt(N)(U_N^m)_{xx}, and its unit phase Z_m=Y_m/|Y_m|, assigning arbitrary phase at an exact zero. Then the law of (Z_m)_(m∈I_N) approaches product Haar on the growing torus (S¹)^K in bounded-Lipschitz distance for the Euclidean product metric.

This is a true quantitative many-flight intrinsic phase law, improving the arbitrary-slow dimension-first construction bff26b34. No phase randomness is assigned to U_N; the single physical position readout is the only randomness in this theorem, and is not the common spectral angular origin. We do not infer radial independence, Gaussian balanced moments, local eigenangle BGS, or the long-time signed complement.

## 1. Odd prime clocks give coprime reduced curvature denominators

Write (1+sqrt2)^m=P_m+Q_m sqrt2 with positive Pell integers for m≥1. They satisfy P_m²−2Q_m²=(-1)^m, hence gcd(P_m,Q_m)=1. As L has eigenvalues λ=(1+sqrt2)² and λ^-1,

    a_m=P_m²+2Q_m²,   b_m=4P_m Q_m,
    κ_m=−2(a_m−1)/b_m

is the common bare quadratic curvature of the exact clock-m diagonal branches (06039d8c, bff26b34). For m odd, a_m−1=2P_m² and consequently κ_m=−P_m/Q_m reduced. The addition identity

    Q_(u+v)=P_u Q_v+P_v Q_u

gives gcd(Q_(u+v),Q_v)=gcd(Q_u,Q_v) by gcd(P_v,Q_v)=1; the ordinary Euclidean algorithm yields gcd(Q_u,Q_v)=Q_gcd(u,v). Thus for distinct odd primes m all Q_m are pairwise coprime. We only need elementary infinitude of the primes to ensure the upper-half selection gives K_N→∞ and min I_N→∞. Also Q_(m+1)=P_m+Q_m≥2Q_m for m≥1, since P_m≥Q_m by Pell. Therefore Σ_(m∈I_N) Q_m^-2→0, without any quantitative prime number theorem.

If integer occupations c_m satisfy Σ_m c_m κ_m=0, reducing after multiplication by the pairwise coprime Q_m shows

    Q_m | c_m for every m.                                          (1)

The exact period b_m of the periodic correction to the branch action is enough below; we need not identify a minimal period.

## 2. Uniform many-branch occupation-moment cancellation

We prove a quantitative property on this clock family for **any** sequence L_N=(log N)^{o(1)} of natural degree caps. Uniformly for all nonnegative multiindices u_m,v_m with Σ_m(u_m+v_m)≤L_N and some u_m−v_m not divisible by Q_m,

    |(1/N) Σ_x Π_m Y_m(x)^{u_m} conjugate(Y_m(x))^{v_m}|
                         ≤ exp(−sqrt(log N))                     (2)

eventually. All balanced combinations are explicitly left open.

Use the actual uniform open-chain contour and comb expansion (9f7b2a66 §3, 1a386d0c §5):

    Y_m(x)=ζ_(N,m) Σ_l A_(m,l)(q) exp(2πiN φ_(m,l)(q))
                             +O(exp(CM) N^-1/5),   q=x/N,

where the common factors are unit modulus, positive real amplitudes and their first derivatives are bounded by exp(CM), and all actual phases are real analytic in a common strip. On the real line each φ has the bare quadratic/affine polynomial plus the true bounded b_m-periodic correction estimated in 06039d8c, 9f7b2a66. In the complex strip the correction and its first derivative are ≤C m |t| by the exact stationary internal contraction. The coefficients of the bare affine part of a branch are bounded by exp(CM), using l<b_m≤6^m.

Expand any monomial into signed branch phase sums Φ. Its groupwise occupation c_m=u_m−v_m is independent of branch choices. By (1), under the asserted mismatch the total quadratic curvature κ=Σ c_m κ_m is nonzero. Put P=Π_(m∈I_N) b_m (including clocks not appearing in the sum is harmless). Then

    P≤6^(M²),    Φ'(q+P)−Φ'(q)=κ P ∈ Z\{0}.                       (3)

Indeed every periodic correction has period P, and the denominator of κ_m divides b_m. On the fixed-width strip over [-1,P+1], for any potentially relevant integer k the holomorphic h=Φ'−k has upper bound

    H0=exp(C (M²+log(2L_N))) ,

with C fixed: each bare term is bounded by the phase coefficient bound plus C P, H derivatives are bounded, and the number of terms is ≤L_N. Every relevant k on the physical diagonal lies within this bound (an integer outside the possible derivative range can be omitted). By (3), |h(0)| or |h(P)|≥1/2.

Here are explicit dependence bounds for the fixed-strip analytic small-value step. Take a fixed disk radius r_0<1 whose concentric radius 4r_0 disk stays inside the strip (near q=0,P the indicated horizontal extension suffices). Hadamard three circles implies sup_D(2r_0)|h|≤(H0 sup_D(r_0)|h|)^(1/2). Starting from the large value at 0 or P and chaining centers with steps≤r_0 to any x∈[0,1] gives a lower bound exp(−C (1+log H0) exp(CP)) for the sup on the r_0 disk at every such x. Taylor coefficients on the 2r_0 disk and Cauchy then imply, at each x, some derivative order j≤D with |h^(j)(x)|≥exp(−D), where one may take

    D=ceil(C (1+M²+log(2L_N)) exp(CP))

after increasing a fixed C (this includes the constant r_0 and lower-bound powers). Its derivative stays at least half the lower bound on a neighborhood of radius exp(−C D log(2D)) by the Cauchy bound on derivatives up to D+1. A fixed fine mesh and the divided-difference sublevel estimate on each neighborhood (j≥1; j=0 gives no sublevel) yield, for small η<exp(−2D),

    |{q∈[0,1]: |h(q)|≤η}| ≤ exp(C D log(2D)) η^(1/D).             (4)

Factors polynomial in D and exp(1) from the derivative lower bounds are absorbed in the displayed bound. This is the same elementary three-circle/finite Taylor/sublevel mechanism as 9f7b2a66 §2, here with its full period-length dependence retained.

For the specified M and any L_N=(log N)^o(1), P≤exp(C M²)=(log log N)^{o(1)}, D=(log N)^{o(1)}. Taking η=N^-1/10, the right side of (4), even after summing all relevant k (≤2H0+3), is ≤exp(−3 sqrt(log N)) eventually. The derivative upper bound on the physical mesh gives the same estimate, enlarged harmlessly, for grid fractions with dist(Φ',Z)≤3η: one mesh cell changes the derivative by at most C H0/N=o(η).

On the complementary mesh, divide by the adjacent ratio difference as in 9f7b2a66 §3. In detail let r_x=exp(2πiN(Φ((x+1)/N)−Φ(x/N))), and use a periodic Lipschitz cutoff in Φ' vanishing at distance≤2η from integers and equal to one beyond 3η. On the supported part |1−r_x|≥cη and the total variation of the product amplitude times this cutoff divided by 1−r_x is ≤exp(C M L_N+C log H0) η^-2. This follows by the first derivative product rule, the cutoff derivative O(η^-1), and the difference of adjacent r_x bounded by C H0/N. Endpoints of the cutoff support obey the same bound by its Lipschitz zero. Abel summation gives weighted normalized sum ≤exp(C M L_N+C log H0) N^-4/5. Rejected grid points cost ≤exp(C M L_N) exp(−3sqrt(log N)). Since M L_N=(log N)^{o(1)}, both bounds leave an exponential margin. Summing at most 6^(M L_N) branch tuples and replacing exact by leading diagonals (product telescope bounded by L_N exp(C M L_N) N^-1/5) proves (2). All bounds are uniform at the chosen growth, including the potentially large degree cap.

Thus the expectation of any polynomial of total degree≤L_N differs from its expectation after independent rotations by the separate Q_m-th roots of unity by at most its coefficient l¹ norm times exp(−sqrt(log N)): every monomial retained by that finite group is unchanged identically, and all others satisfy (2).

## 3. Uniform real-center small-value bound for individual derivative contrasts

For a pair of different branches of one clock m, use independent integer deck adjustments at both real endpoints so initial and final momentum differences D_s(0),D_u(0) lie in [-1/2,1/2]. Set S=|D_s(0)|+|D_u(0)|≥8^-m by the strict monotone terminal twist (1a386d0c §2). This source's complex relative equations (4)–(7) apply to these independent deck adjustments; their derivation uses only the torus comparison from each end, not the integer derivative-center choice. For any **real** center a let h=φ_2'−φ_1'−a and W0=S+|h(0)|. On a fixed complex rectangle containing [0,R], R=10²², with small fixed width, the same relative ODE gives |D_s|+|D_u|≤C_R S and |h|≤C_R W0 (h'=D_u'−D_s'; the possibly nonintegral a only changes h(0)).

The independent real-affine separation argument bff26b34 §1 actually bounds a Fourier projection of h' on [0,R] below by 10^-11 |t| S, at one of the three fixed frequencies used there. Integration by parts gives sup_[0,R]|h|≥c|t|S, since a Fourier projection of h' is bounded by (2/R+2π*9) sup|h|. Combined with |h(0)| this gives sup|h/W0|≥c'|t|>0, uniformly for **all** real a and all sufficiently late clocks. The normalized functions h/W0 have a common holomorphic upper bound on the fixed rectangle; the compact normal-family finite-type argument of 1a386d0c §4 applies verbatim. It provides fixed J,C so that for any real a and 0<η/W0 sufficiently small,

    |{q∈[0,1]: |φ_2'−φ_1'−a|≤η}| ≤ C(η/W0)^(1/J)
                                                  ≤ C(8^m η)^(1/J). (5)

This is the quantification we need for many rational centers, not just integer derivative aliases.

## 4. A deterministic Hilbert-cube small-ball lemma for finite exponential sums

Let f(j)=Σ_(i=1)^b c_i e^(2πi θ_i j), j=0,...,W−1, with all |c_i|≥A_min>0. Choose δ∈(0,1), and put η_0=δ, η_(j+1)=η_j²/8. Let E≥b be an integer upper count, η_E=8(δ/8)^(2^E), take σ=η_E²/10^6, and assume:

* η_E W>1;
* for every i≠i0 (one fixed reference index), the number of h∈{−W+1,...,W−1} with |e^(2πi h(θ_i0−θ_i))−1|<σ is ≤η_E² W/4.

Then the fraction of j with

    |f(j)|≤2ε,  where ε=A_min (σ/2)^E/16,                           (6)

is strictly less than δ. To prove this, suppose S0={j:|f(j)|≤2ε} has ≥δW elements. Having S_j⊂[0,W−1] of size≥η_j W, use

    Σ_(|h|<W)|S_j ∩ (S_j−h)|=|S_j|²≥η_j² W².

Exclude the bad shifts for the next index i, costing at most (η_E² W/4) W≤η_j² W²/4, since each overlap≤W. Among the at most 2W remaining shifts, some h has overlap≥η_j² W/8. Set S_(j+1)=S_j∩(S_j−h), and retain h. Iterate b−1 times, one shift h_i for every nonreference frequency. The final set is nonempty since η_E W>1. A base point j in it has the entire Hilbert cube j+Σ_(i∈A)h_i in S0, for every subset A. Apply the product of difference operators (T_(h_i)−e^(2πi θ_i h_i)) to f at j. Every nonreference exponential is killed, leaving

    c_i0 e^(2πiθ_i0 j) Π_(i≠i0)(e^(2πiθ_i0 h_i)−e^(2πiθ_i h_i)).

Its modulus is ≥A_min σ^(b−1); expansion over the cube bounds it by 2^(b−1)2ε, contradicting (6). Shifts may be negative, repeated, or zero where not excluded; the proof only uses the constructed cube, with no arithmetic progression theorem or independence.

We will ensure the bad-shift count by an elementary Fejér estimate. If H=ceil(1/σ) and ||rθ||_(R/Z)≥N^-γ for all integers 1≤r≤H, the count among |h|<W of |e^(2πi hθ)−1|<σ is ≤C W σ+C N^γ. Indeed these h have dist(hθ,Z)≤σ/4≤1/(2H), where the positive order-H Fejér kernel exceeds cH. Its average on |h|<W is at most 1+C H N^γ/W by the geometric-sum bound for each nonzero Fourier frequency r. Divide by cH and multiply by the number of h. The universal constants here can safely be bounded by 100 (sin πu≥2u on [0,1/2], geometric sum ≤2/|1−e^(2πirθ)|). Thus our choice σ=η_E²/10^6 leaves ample margin.

## 5. True uniform small-ball estimate on the physical position grid

Fix γ=1/100, W=floor(N^1/5), δ=M^-2 (eventually M≥2), E=ceil(6^M), η_E,σ,H as in §4, and A_min=8^(-M/2). Define ε as in (6). In particular

    log(H+ε^-1)≤C(M+E 2^E log(2M))=(log log N)^{o(1)},
    H+ε^-1=(log N)^{o(1)}.                                       (7)

To see the last two estimates, E≤C (log log log N)^(c log6) and c log6<1/100, so E 2^E log(2M)=exp(o(log log log N))=(log log N)^o(1). Consequently η_E W→∞, N^γ/W=o(η_E²), and N^-1/6=o(ε).

Partition the grid into consecutive length-W windows, discarding the remainder (<W points). A base coordinate q_0=x_0/N is declared bad for clock m if some distinct branches have derivative difference within N^-γ of a rational a=k/r with 1≤r≤H. Relevant k have magnitude≤H exp(CM), by the real derivative bounds of the action. Use (5) with width 2N^-γ, sum over ≤6^(2M) branch pairs and ≤C H² exp(CM) centers. This gives a continuous exceptional measure N^-γ/J+o(1), uniformly m∈I_N. The base-window fraction is bounded by the slightly enlarged continuous measure: across a mesh window length W/N, the derivative difference changes by ≤C W/N=o(N^-γ) (actual diagonal second derivatives uniformly bounded by the endpoint cones). Thus the union of windows with bad base has fraction tending to zero at a fixed power of N, also after summing the ≤M clocks.

On a good window the exact physical leading expansion in §2 may be replaced by its linear phase at q_0:

    Y_m(x_0+j)=Σ_l c_l exp(2πi φ'_(m,l)(q_0) j)+O(N^-1/6)
                                     (0≤j<W),                     (8)
    c_l=ζ_(N,m) A_(m,l)(q_0) exp(2πiN φ_(m,l)(q_0)).

Here the phase Taylor error is O(W²/N), the amplitude replacement error ≤exp(CM)W/N, the exact open-contour error ≤exp(CM)N^-1/5, and summing ≤6^M terms still permits the uniform N^-1/6 bound. The amplitude floor is |c_l|=|B_m|^-1/2≥8^(-m/2) ≥A_min. At each good q_0 every pair frequency contrast θ avoids N^-γ neighborhoods of all k/r, so ||rθ||≥N^-γ for 1≤r≤H. The Fejér count of §4 is then ≤100 Wσ+100 N^γ≤η_E² W/4 for large N. All the Hilbert-cube hypotheses hold for b=b_m≤E. Since the uniform error in (8) is o(ε), the fraction of j in a good window with |Y_m(x_0+j)|≤ε is <δ. Combining bad windows and union over clocks yields

    Pr_x{ some m∈I_N has |Y_m(x)|≤ε } ≤ K_N δ + o(1) ≤ 1/M+o(1).

In fact the additional o(1) here is a fixed negative power of N. This is a genuine small-ball result for the full spatial branch sum, not a Gaussian bound or an assumption of no balanced phase relations.

## 6. Quantitative independent circularization of the unit phases

Let g be any real bounded-by-one 1-Lipschitz function on the growing product torus in the Euclidean metric. Extend it to a bounded 1-Lipschitz function gtilde on C^K by the ordinary infimum Lipschitz extension followed by clipping. The coordinatewise soft normalization

    R_ε(y)_m=y_m/max(ε,|y_m|)

is equivariant under independent phase rotations, has norm≤1 coordinatewise, and is Lipschitz ≤2/ε. Put f(y)=gtilde(R_ε(y)). By (8) and the true contour bound there is a uniform A=exp(CM)≥1 bounding the modulus of every actual Y_m, also after rotations.

Approximate f on the real cube [-A,A]^(d), d=2K, by the tensor Bernstein polynomial after mapping the cube to [0,1]^d. Take degree n≥4 A² d M² ε^-2 in each coordinate (round up). The binomial expectation formula and covariance of independent binomial coordinates give uniform error≤(2/ε) A sqrt(d/n)≤1/M. Its total degree L_N=dn satisfies L_N=(log N)^o(1) by (7). When reexpressed in the complex monomials y_m,conjugate(y_m), its coefficient l¹ norm is at most 2^L_N: every affine cube coordinate s_j and 1−s_j has coefficient l¹ norm≤1 as A≥1; summing the absolute binomial weights over all tensor nodes gives exactly 2^(dn). This remains true for the imaginary coordinate affine expression with imaginary coefficients.

Let μ be the true raw joint law of Y_m and μ_H its average under independent Q_m-th root rotations. The polynomial consequence of (2) gives

    |E_μ f−E_μH f|≤2/M+2^L_N exp(−sqrt(log N)) = 2/M+o(1).

Now couple each of those discrete rotations with an independent uniform circular jitter on an interval of width 2π/Q_m centered at zero. This yields exactly independent continuous Haar rotations conditional on the original raw vector. By equivariance and |R_ε|≤1, the coupling changes gtilde by at most π sqrt(Σ_m Q_m^-2)=o(1). On the good amplitude event from §5, soft normalization coincides with the actual unit phase; after independent full rotations the conditional law is exactly product Haar. The event is rotation invariant and its complement has probability ≤1/M+o(1), so replacing by the true hard unit phases at the input and comparing the continuous rotation output to product Haar each costs at most 2/M+o(1). Uniformly over g we conclude

    d_BL(law_x((Z_m)_(m∈I_N)), Haar^K)
                       ≤6/M + π sqrt(Σ_m Q_m^-2)+o(1) →0.

This is the asserted explicit growing-order intrinsic phase theorem. Its phase readout is a single *physical* coordinate, and the circular rotations/soft normalizations in the proof are purely auxiliary distributional comparisons. They are never applied to the literal U_N and neither its eigenangles nor long-flight traces are altered.

**Remaining mathematical boundary.** Mixed moments with all clock occupations balanced do not satisfy the nonzero curvature hypothesis (3). Their actual radial correlations may remain complicated. The Hilbert-cube argument only establishes small-ball nonconcentration, not Gaussian amplitude statistics. In particular these explicit intrinsic phases cannot simply be substituted for independence of distinct long-time quantum histories; the microscopic fixed-pinned Sine₂ law and J₂ remain open.
