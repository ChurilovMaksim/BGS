# The only surviving coherent defects at a fixed-map logarithmic clock have many unit discrepancies

**BGS-TRACE-469 (scoped).**

The original U=exp(iNτA_N)M_N is always at fixed τ=10⁻⁸⁰ on sufficiently large odd N. Neither the form factor nor its coefficients below are phase-averaged. Set
~~~
 F_m(e)=Σ_(n−n'=e) T_n conjugate(T_n'),      n_d(e)=#{z:e_z=d},  d≠0,
 S_m(n)=Σ_(e:n_d(e)=n_d for all d≠0) F_m(e),    q(n)=n_1+n_(-1).
~~~
Here the (signed) gain-size histogram n records every signed local gain, but not the individual site names. The zero histogram gives the true once-counted balanced sector, not a factorial pairing representation. The charge satisfies Σ_z e_z=0, hence a histogram with only ±1 discrepancies has n_1=n_(-1)=h. Define its subtotal as S_m^unit(h); h=m is the maximally supported disjoint sector.

There exist fixed constants η,c>0, not asserted to be numerically large, such that for m→∞, m≤c log N:
~~~
 Σ_(n: some n_d>0 with |d|≥2) |S_m(n)|
 + Σ_(0≤h≤ηm) |S_m^unit(h)−1_(h=0)m|  → 0.                              (1)
~~~
The first sum alone is ≤C^(2m)/√N, with no restriction at all on q or transfer order. Thus in raw unnormalized absolute units,
~~~
       |Tr U^m|² = m + Σ_(ηm<h≤m) S_m^unit(h) + o(1).                    (2)
~~~
No cancellation between different histograms is used in the discarded sum. The remaining large, **pure-unit** histograms, in particular the extreme disjoint h=m, are not bounded. This is a true physical interference reduction at a short clock, not a Heisenberg-time CUE claim.

**Polynomial clocks, without limiting the unit discrepancies.** Define the nonlinear excess L(n)=Σ_(|d|≥2)(|d|−1)n_d. For every fixed 0<γ<1/30 and all growing m≤N^γ, there is K_γ<∞ such that
~~~
    Σ_(L(n)≥max(1,ceil(K_γ m/log N))) |S_m(n)| ≤ C exp(−c_γ m).             (3a)
~~~
Thus even when the clock is a true positive power of N and the unit discrepancies are unrestricted, any unremoved histogram has only O_γ(m/log N) total excess beyond one per differing site (with the stated integer cutoff). This does **not** make the remaining near-unit charge small.

There is also a polynomial-clock conclusion: for a fixed integer q₀≥0, as m→∞, m=o(N^(1/(2(q₀+16)))),
~~~
           Σ_(q(n)≤q₀) |S_m(n)−1_(n=0)m| → 0,                            (3)
~~~
with other discrepancies wholly unrestricted. If m=N^o(1) grows, (3) holds instead with the growing cutoff q₀=⌊c₁ min{m/log(m+1),log N/log(m+1)}⌋, with fixed sufficiently small c₁>0. These exponents are conservative. The sum in (3) does not bound individual F_m(e).

## Formal independent tags, including absolutely controlled exceptional Fourier weights

Give each nonzero signed gain d its own formal tag v_d, and v_0=1. The generating polynomial G=Σ_n S_m(n)∏v_d^n_d can be computed without any hypothetical probability law: for each site receiving p positive and q negative time slots assign the formal moment b_(p,q)=v_(p−q). Multiplication over sites followed by summing the original two paths is *exactly* G. Use the actual slot partition expansion with an equality indicator on each block and cumulant κ_(p,q) from
~~~
        log [ Σ_(p,q≥0) b_(p,q) s^p t^q/(p!q!) ].
~~~
Tags beyond |d|>m may be set to zero as they will not be used. The constants below are uniform in the number 2m of variables: for |v_d|≤2^|d|, the moment series is absolutely within e^{2(|s|+|t|)}−1 of 1 in a fixed small bidisk. Cauchy there gives |κ_(p,q)|≤C^(p+q)(p+q)!. The only nonexceptional blocks (in the terminology of the [two-resolvent reduction](physical_native_disjoint_renewal_bridge.md)) are pure singletons and one-plus/one-minus pairs: their weights are v_1, v_(-1), and 1−v_1v_(-1). All higher local tags enter exclusively through exceptional blocks. Put t₀=v_1v_(-1).

One may simultaneously resolve dipoles. Multiply each |d|≥2 tag by its own modular character χ_(k_d)(x)=exp(2πi k_d x/N), and allow the two unit gains a common opposing character χ_(±k). First put the common character into U'=D_(χ_k)U: every ordinary path acquires its proper modular phase; the residual high-gain frequencies are k_d−dk. Absolute position transfer P is unchanged, and the reverse B transforms to D_(χ_k) B D_(χ_k)*. All powers of U' have the same |(U'^a)_(x,y)|≤A^a/√N, |Tr U'^a|≤A^a estimates by the exact linear-character extension of the [identified open and closed path bounds](physical_native_identified_path_kernel.md). If the two original root cycles have opposite signs, adjunction of the negative-color amplitude is understood. The variable exceptional cumulant is now a Fourier series of functions of one site, with sum of absolute Fourier coefficients ≤C^(p+q)(p+q)!: use the same moment/logarithm series in the normalized Fourier ℓ¹ Banach algebra on ℤ/N, since a single modular character has norm one. The resulting absolutely summable linear modulations of free pure variables are permitted by the same native contour. No claim is made for unsmoothed arbitrary spatial weights of large Fourier norm. We use U below to include any such common twist.

## All exceptional blocks and broken matching orders

Write f for the total number of pure singleton slots, k for the number of ordinary one-plus/one-minus pairs, E=Σ_pure(|B|−1)+Σ_mixed(|B|−2) for the defect rank, D≤3E for the total number of slots in exceptional blocks, b_e for their count. In E here 'pure' includes singletons of zero cost. The two paths give 2m=2k+D+f. Write d for the number of positive undirected cycle edges missing in the negative cyclic order on the k ordinary pairs (d=0 if k≤3). Let p_e be the number of exceptional pure blocks, so D−2b_e=E−p_e and D≤3E−p_e (each exceptional block spends at least one unit of E). For k≥14 choose the color with fewer exceptional time slots, losing at most D/2 compressed edges which span such a slot. The two compressed undirected orders have the same d exclusive edges in each direction. Apply the established [12-color conflict bound](physical_native_balanced_trace_moments.md) on that color's remaining exclusive candidates: its largest color class yields an induced matching of ν≥ceil((d−D/2)_+/12). A negative exclusive power can be contracted by the same unitarity argument, using the conjugate. For k≤13 the entire permutation count is bounded by 13!; no d-entropy is incurred. There we may use ν=0 for E>0, and choose one genuine exclusive edge if E=0 and the order is broken (then k≥4 and there are no exceptional exclusions). A nonbase diagram, i.e. any exceptional block or any non-dihedral remaining order, has I=max(E,E−p_e+ν)≥1.

Here are details retaining constants for polynomial clocks. Set |v_1|,|v_(-1)|≤s≤2 and |v_d|≤2^|d| otherwise. Each singleton contributes at most s, and all ordinary mixed cumulants at most (1+s²)^k. Apart from the absolute exceptional cumulant factors, the diagram estimates have constants C^(1+E+f+d), **not C^m**. Indeed, for k≥4, at least k−d−D−f ordinary common unoriented edges of the compressed cycles correspond to a single native step in *both* original cycles. Factor these c common kernels out before integrating pure variables: in absolute value the kernels are P,Pᵀ or H_(xy)=|U_(xy) U_(yx)|, doubly substochastic with entries ≤C/N. With all mixed coordinates fixed, the pure sign-definite contour applies to the other 2m−2c=O(D+f+d) genuine factors; it gains N^(p/2) for the p pure free variables including singletons. A common edge cannot have a free pure endpoint. Resolve exceptional pure cumulants into modular Fourier characters as above if applicable. Summing the k ordinary mixed labels in the common corridors costs at most C N^(k−c): each path costs at most N and an intact cycle at most C by the entry bound and substochastic products. Exceptional mixed labels are summed trivially. Including all one-step powers gives the same exponent −E/2 as in the two-resolvent proof.

Independently, if ν>0, sum all singleton arcs exactly into true unitary powers, factoring out their constant scalar singleton weights first. The six outer factors on each selected pair and its single inner unitary edge yield the N^(−1/2) gain per pair relative to absolute flat-entry summation. The previously counted genuine common kernels away from its 2ν endpoints can be retained; discarding at most 4ν common edges keeps the same exponential-constant budget as ν≤d. All other true powers together have at most f excess in their lengths beyond one. Summing the remaining common paths rather than charging a constant per time step gives C^(1+E+f+d) times N^(b_e−D/2−ν/2)=C^(1+E+f+d) N^(−(E−p_e+ν)/2); exceptional labels are fixed in the unitary pair contractions. For k≤3 simply retain no common edges; their total original length is at most 6+D+f. For ν=0 the pure estimate alone suffices. Thus both the combined maximum exponent −I/2 and the claimed constant budget hold. In particular there is no product of an opaque contour output with arbitrary weights on its free variables.

Choose D exceptional slots and their weighted partitions *jointly* at cost binom(2m,D)D!≤(2m)^D times C^D: the permutation-cycle formula sums ∏(|B|−1)! as D!, and the factorials |B|! in the cumulant bound cost only the extra ∏|B|≤2^D. The choices of D≤3E cause just a rank-dependent constant. Choose the f singleton slots in ≤binom(2m,f) ways. The remaining ordinary-order bijections at fixed d cost ≤2(m+1)(2m)^d, by the cut-fragment description. The products of v_1,v_(-1),1−t₀ can be factored exactly before applying those bounds. Summing (Cs)^f binom(2m,f) over f is bounded by exp(Cms); (1+s²)^k≤exp(ms²). For k≥14, 2d≤D+24ν and ν≤I−E+p_e; hence
~~~
    2(D+d)≤3D+24ν≤24I−15E+21p_e≤24I+6E≤30I .
~~~
For k≤13 simply use D≤3E≤3I and absorb the bounded permutation count, without a clock factor for d. The choices of E,D,p_e,d at fixed I are absorbed into the exponential bases. It follows that after removing all nonbase diagrams the uniform error is
~~~
       |G−G_base(t₀)| ≤ C m(Cm)^15 exp(Cm(s+s²))/√N,                     (4)
~~~
whenever (Cm)^15/√N≤1/2 with a sufficiently enlarged C. In particular it is ≤C^(2m)/√N on the entire large polydisk s=2 and costs only C m(Cm)^15/√N when s≤1/m.

## A trace estimate for the actual dihedral base on a fixed disk

There is first the k=0 term t₀^m |Tr U^m|². For each k=m−j≥1, the rooted compositions and direction count from the two-resolvent proof give the sum of
~~~
 (m²/k) t₀^j (1−t₀)^k ·
      Σ_(a,b compositions of m into k parts) Tr(∏_(i=1)^k K^±_(a_i,b_i)).
~~~
The forward branch is always included, the reverse only for k≥3 (the two orders coincide for k=1,2). All these terms depend on t₀ alone; no high tag occurs. Treating the forward uniform-density line as in that proof gives the **exact** contributing scalar
~~~
      m² Σ_(k=1)^m (1/k) binom(m−1,k−1)t₀^(m−k)(1−t₀)^k
                             = m(1−t₀^m).                                (5)
~~~
The all-uniform-line terms with mismatched gaps cost A^(2j)/N, since at a mismatch their scalar is tr_N U^(a−b) and |a−b|≤j. For products crossing between the uniform line and its orthogonal complement, expansion into 2^k projectors would be too costly in a polynomial clock. Instead use the sectors only at mismatched edges: for a_i=b_i the transfer is doubly stochastic and has exactly zero off-block terms. There are at most 2j mismatched positions, because each such position has at least one extra unit of gap. With no mismatches the block trace splits exactly. Otherwise there are at most 2^(2j) cyclically consistent choices along stretches between mismatches (including empty stretches). Each trace with both sectors contains two crossings bounded by A^(|a_i−b_i|)/√N; their total power loss is at most A^(2j)/N and rank is at most one. All other factors are contractions. For s sufficiently small the total projected-density error is therefore ≤C m² exp(Cm(s+s²))/N, using binom(m−1,j)^2 paired compositions and Σ binom(m−1,j)^2(Cs)^(2j)≤(1+Cs)^(2m). The k=0 term and the last subtracted scalar m t₀^m are ≤(A²s²)^m+m s^(2m).

For the residual all-orthogonal forward branch and the reverse branch let ρ<1 bound both ||P−uu*|| and ||B||, where u is the normalized constant vector; these are the two established [native gaps](physical_native_equal_occupation_ramp.md). All K^± are contractions by row-and-column Cauchy–Schwarz. Among the k factors, at least k−2j=m−3j are ordinary K_(1,1) with norm ≤ρ in the relevant branch. For k≥2 reserve two factors for Hilbert–Schmidt norms; these norms together cost at most A^(2j+4) by individual power flatness and the two total gap lengths. Thus the product trace is ≤A^(2j+4)ρ^max(m−3j−2,0), without any dimension factor. For k=1 only a single trace is present, bounded directly by A^(2m) via flatness on its diagonal (and a bounded scalar for the compression). Its prefactor has j=m−1. By choosing a sufficiently small fixed s₀>0 we obtain, uniformly |v_1|,|v_(-1)|≤s₀,
~~~
 |G_base(t₀)−m| ≤ C m² ρ₀^m + C m² exp(Cm(s+s²))/N,     ρ<ρ₀<1.          (6)
~~~
Indeed the composition sum after extracting ρ^m is bounded by C m²(1+s²)^m(1+C's)^(2m), allowing ρ^(−3j−2) in C'^j, and the k=0,1 remainders are exponentially small on a smaller disk. The gaps are at the actual fixed, nonzero τ; no convenient numerical value of 1−ρ is assumed.

## Rank spent by nonlinear tags

There is a useful exact support restriction in the cumulant variables. In any monomial from a block cumulant, partition that block into the subgroups producing its moment factors (this is the combinatorial cumulant formula). Each high tag v_d with |d|≥2 consumes a subgroup of at least |d| slots. In a pure block of r slots, their total excess Σ(|d|−1) is at most r−1. For a mixed block, if there are at least two high-tag subgroups the total is at most r−2. If there is exactly one, it either occupies at most r−1 slots or has both signs and hence imbalance at most r−2. Its excess in either case is at most r−2. With no high tag the assertion is automatic. Therefore every monomial of a full partition satisfies L(n)≤E. Fourier modulation does not change this algebraic support.

To extract all histograms with L(n)≥L₀≥1, remove *every* E<L₀ diagram identically, not merely the dihedral base. On the full circles |v_d|=2^|d| the remainder has the same geometric bound as (4) but the I-series starts at I≥L₀. Consequently its absolute value is at most C^(2m)((Cm)^15/√N)^L₀. Multivariate Cauchy and the convergent Euler product below give the same bound on the sum of absolute histogram subtotals. Given γ<1/30, choose δ>0 with 15γ<1/2−2δ. Uniformly for m≤N^γ, (Cm)^15/√N≤N^(−δ) for large N. Choosing K_γ>(2 log C+1)/δ gives (3a) even when the threshold first rounds up to 1. No subset of the low-excess signed sum is controlled by this high-rank argument.

## Extracting entire gain profiles, including polynomial clocks

At least one |d|≥2 tag implies the corresponding coefficient of G_base is exactly zero. Use (4) on |v_d|=2^|d| for *all* d. By repeated one-variable Cauchy, |S_m(n)|≤C^(2m)N^(-1/2) 2^(−Σ |d|n_d) for every such histogram. The sum of the weights over even the impossible histograms is bounded independently of m by Π_(d≥1)(1−2^(−d))^(−2)<∞. This proves the first assertion of (1). For pure-unit histograms with n_1=n_(-1)=h, use (4),(6) with |v_1|=|v_(-1)|=s₀. The corresponding coefficient error is at most s₀^(−2h)[C m²ρ₀^m+C^(2m)/√N]. Choose η small enough that ρ₀ s₀^(−2η)<1, then choose c small enough that (C²s₀^(−2η))^m/√N decays for m≤c log N even after the polynomial counting factors. This proves (1),(2).

For (3) use the smaller radius s=1/m (when m grows beyond 1/s₀). The bound after extracting n is at most
~~~
 m^q 2^(−Σ_(|d|≥2)|d|n_d) [ C m²ρ₀^m + C m(Cm)^15/√N ] .
~~~
There are ≤(q₀+1)² choices of the two unit counts up to q₀ and the high-order Euler product is bounded. For fixed q₀ the stated polynomial growth condition is sufficient. For the growing cutoff reduce c₁ so that (q₀+1)²m^(q₀+2)ρ₀^m tends to zero and m^q₀≤N^(1/4); the extra fixed factors m^16 and (q₀+1)² are N^o(1). This gives (3) in the full stated subpolynomial window, not by extrapolating the small numerical τ. Uniformity under the modular frequencies above also implies the same ℓ¹(histogram) estimates with the inner norm ℓ² over the corresponding jointly dipole-resolved subtotals by finite normalized Fourier Parseval. At the zero histogram the dipoles are zero, so m is subtracted only there. Individual native charge vectors, all large pure-unit h at the fixed origin, the entire form factor and the Heisenberg window remain unresolved.
