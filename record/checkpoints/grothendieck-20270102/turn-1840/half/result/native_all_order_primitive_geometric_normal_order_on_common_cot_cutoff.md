# Actual all-order primitive geometric coincidence normal ordering on the common microscopic cot cutoff

For the unchanged physical map and literal quantum operator, this evaluates **all geometric collision blocks** of the complete finite-order microscopic scalar cot expansion, including the first mixed cubic, on the same high-probability event of 71870cbd. It is not a statistical independence assumption: the contractions are consequences of the positive fixed-fibre stability law and the actual nonzero action-charge exponential estimate. The remaining all-distinct signed primitive blocks are not evaluated. Their contributions might also be of leading size (in particular the covariance below is the unsaturated diagonal ramp, not the CUE plateau).

## 1. Exact long primitive signed field and compact cutoff

Retain the actual ordinary corrected scalar root coefficient β_m(x) of `native_full_translated_root_weyl_sewing.md`, at translation k=0. Its phase includes the genuine magnetic closing holonomy and feedback; its exact absolute value is |det(I−DF^m(x))|^(−1/2), since the scalar corrections are unitary phases. This is the ordinary finite graph coefficient of that source, without its exponentially negligible vertical determinant correction. Use its actual cyclic invariance, as established for the same-geometric Planck law 9c91098d. Let L_N=C_0 log N, rounded up, with C_0 sufficiently large for the all-clock reconstruction 5e55c374. For each primitive geometric orbit o of actual period m≥L_N put

    u_o(w,α) = (m/N) bar β_m(o) exp(−s m/N + i m α + 2 i t m/N),
    w=t+i s/2, s>0.

The sum over primitive geometric orbits of u_o is the long primitive cot analytic part A(w,α). For a lower probe use the conjugate of the corresponding upper u_o. All expansions below may first use a finite upper clock cutoff; the resulting identities pass to the full fields in the specific conditional sense explained below. The full quantum analytic part is A_full=(Z/i−1)/2 in the upper half-plane. Its exact short quantum part B is the same normalized Fourier sum with 1≤m<L_N. Uniformly |B|≤L_N, using |p_m|≤N.

For m≥L_N, deletion of all imprimitive ordinary roots changes the scalar trace by O(1), independently of m,N: at a proper divisor d|m the repeated unstable multiplier Λ_d^(m/d) gives |β_m|≤C |det(I−DF^d)|^(−1) exp(−c(m−2d)) for d≤m/2. For d=m/2 this sums to O(1) by the full positive stability mass of the actual fixed fibre at d. For d<m/2 one has d≤m/3 and the remaining exponential factor absorbs the divisor count. This is also the argument in the maintained `physical_native_negative_ap_relinked_primitive_family.md`. The global bound uses the exact unitary scalar phase, not a proportional-clock approximation. Parseval with e^(−sm/N) then gives O_K(N^-1) squared error over every fixed compact scalar upper probe set, and analytic submean estimates give the corresponding compact-supremum bound as in 71870cbd.

The all-clock reconstruction 5e55c374 has the same normalized scalar squared error; hence

    E sup_(w∈K) |A_full(w)−B(w)−A(w)|² ≤ C_K/N.             (1)

Here A is defined as the grouped-clock analytic series (the coefficient sums are finite at each clock). It converges locally uniformly at each N, because the grouped full root series differs from the true analytic resolvent by the all-clock comparison there and the imprimitive coefficient bound just proved. No absolute sum in individual orbits is asserted for the singleton grouping. On the common Ω_N of 71870cbd, possibly excluding an additional event of probability N^-1/2 by the same slow compact exhaustion, (1) ensures |A|≤C_K(M_N²+L_N+1)=N^o(1) on every fixed compact. This extra exclusion does not affect that source's linear derivative conclusion. Every bounded-degree product of full fields on Ω_N can be replaced by its expansion in A+B with expected absolute error o(1), by (1), the common bound, and Cauchy–Schwarz. This includes mixed probes and their conjugates, and can be used without applying untruncated Fourier identities after the indicator.

## 2. Equality block sums

For a fixed finite set of signed probes indexed by i, let u_o(i) stand for the corresponding upper u_o or conjugate lower u_o. For each nonempty subset I of source labels put S_I=Σ_o ∏_(i∈I)u_o(i), grouped by clock as above. Write s_i>0 and t_i for the upper probe corresponding to each sign ε_i=±1. Uniformly for fixed compacts of these probes:

* |I|=1: S_I is precisely the appropriate A or bar A, retained with its complete signed phase.
* |I|=2, signs opposite: the covariance is

      S_{ij} = C_{ij}+O_K(1/N),
      C_{ij} = [s_i+s_j−2i ε_i(t_i−t_j)]^(−2),          (2)

  where the sign ε_i multiplies the difference. Indeed the common α phase and opposite physical scalar phases cancel exactly. The primitive geometric sum converts to a rooted sum by dividing by m. Thus S_{ij}=N^-2 Σ_(m≥L_N) m exp(−[s_i+s_j−2i ε_i(t_i−t_j)]m/N) Σ_(primitive rooted x)|β_m(x)|². The exact fixed-fibre stability mass is 1+O(e^-cm) by `native_full_translated_root_weyl_sewing.md`, and removing nonprimitive squared mass costs O(m e^-c'm) as in 9c91098d. The geometric series identity Σ_(m≥1)m z^m=z/(1−z)^2 gives the stated covariance; the omitted short m<L_N cost O(log²N/N²)=O(1/N). This is uniform in α. It is not the Haar plateau: the integrated factor is t, not min(t,1), at all proportional clocks.
* |I|=2, same sign: S_{ij}=O_K(N^-1), uniformly in α. The actual charge-two fixed-fibre estimate in `native_full_translated_root_weyl_sewing.md` eq. translated-root-action-moments gives |Σ_roots β_m(x)^2|≤C N exp(−c m), with the exact level-2N corrected phase and pressure-zero transfer. Its primitive restriction differs by at most the exponentially small imprimitive squared mass. Multiply by m/N² and sum absolutely over m≥L_N; this is O(1/N), even without using extra logarithmic smallness. Opposite orientation conjugates the same estimate, not a different action phase.
* |I|=k≥3: |S_I|≤C_k N^-k, uniformly in α and fixed compact probes. For each m, |Σ_o ∏u_o(i)|≤m^(k−1)/N^k × Σ_primitive rooted |β_m|^k. Uniform hyperbolicity gives max_x |β_m(x)|≤C e^-c m. The entire squared stability mass is O(1). Consequently the last rooted sum is O_k(e^−c(k−2)m). The resulting clock series is absolutely summable. We do not apply this absolute bound to singletons, or to opposite-sign pairs without their microscopic radial damping.

These equality blocks are same-geometric-orbit, not merely equal rooted points; the factor m^(k−1) is necessary. For any fixed finite upper-clock truncation all block identities are ordinary finite sums, and all nonsingleton blocks converge absolutely by grouped clock as the cutoff tends to infinity. In the same-sign pair the grouped sum converges absolutely despite no such assertion on the entire unsigned two-shore orbit library. All singletons converge by §1. Thus the finite identities below define uniquely the complete distinct-orbit sums as limits of simultaneous clock cutoffs, rather than as an unjustified unconditionally convergent multiple individual-orbit series.

## 3. Exact partition inversion, all fixed orders

For a finite set J of signed source labels, let D_J be the signed sum of ∏_(i∈J)u_(o_i)(i) over **pairwise distinct primitive geometric orbits**. Set D_empty=1. The equality partition of a tuple specifies the unique partition of J on which its orbit labels agree. Elementary inclusion–exclusion on set partitions gives the exact identity

    D_J = Σ_(π partition of J) ∏_(I∈π) [ (−1)^(|I|−1)(|I|−1)! S_I ].       (3)

Indeed the coefficient of any tuple of equality partition ρ is the product over its true blocks R of Σ_(π_R partition of R)∏_(I∈π_R)(−1)^(|I|−1)(|I|−1)!. This sum is 1 when |R|=1 and zero otherwise: the factor counts precisely the signed permutations with the specified cycle partition; the sum of signs of all permutations vanishes by a fixed transposition for |R|≥2. Thus only the actual all-distinct tuple remains. Take the simultaneous cutoff limit just established to obtain (3) for the radial full library.

Apply (2) and the other block bounds to (3). On the common Ω_N every singleton is N^o(1), so all terms containing a block of size at least 3 or a same-sign pair are o(1) uniformly on fixed compacts. Replacing each opposite pair by its actual limiting C_ij costs o(1) by the same finite-product bound. Consequently

    D_J = Σ_(disjoint matchings M of opposite-sign pairs in J)
           (−1)^|M| (∏_(ij∈M) C_ij) (∏_(i unmatched) A_i) + o(1)        (4)

uniformly on Ω_N, where A_i denotes the appropriate A or conjugate A. In particular with p upper and q lower factors at one conjugate height,

    D_{p,q} = Σ_(0≤j≤min(p,q)) (−1)^j j! binom(p,j)binom(q,j)
               C^j A^(p−j) bar A^(q−j) + o(1),   C=1/(4s²).            (5)

Equivalently (by the inverse matching expansion), the full product is the sum of these distinct blocks with all disjoint positive opposite-shore contractions. This inversion is just the finite identity in which choosing a matching and then a matching of its unmatched labels enumerates each final matching of k edges with total coefficient (1−1)^k. All errors are O(N^-1+o(1)) on Ω_N for every fixed order. The exact short factors B can be left as designated singletons: expand the true product into choices of long and short at each label and apply (4) only to the long labels. Each designated short factor is O(log N), so the conclusion remains uniform o(1) on Ω_N and in expectation there. No short orbit coefficient, approximate quantum prefix, or short-label independence claim is needed.

## 4. In particular the first opposite-half-plane mixed cubic

For two upper and one conjugate factor at the same height, (3) gives

    D_{2,1} = A² bar A − 2 S_{1,1} A − S_{2,0} bar A + 2 S_{2,1}
            = A² bar A − 2 C A + o(1).                                   (6)

The identical-short-shore geometric pair is removed by genuine charge-2 pressure, the all-three-identical block by hyperbolic cubic absolute summability, and the two positive/negative identical-shore pairs each give an explicit C A contraction. Including designated exact short factors in the complete hybrid cube replaces the contraction 2 C A by 2 C(A+B), up to o(1), because two choices of the upper long label contract with the lower long label and leave the third upper as B when it was short. The remaining terms are the respective distinct long-orbit sums and designated short vertex factors. This is a genuine all-clock native geometric Wick baseline for the complete actual cot cube; it has been obtained before taking expectations, and hence is valid under the same general cutoff without assuming tail uniform integrability.

For the full-origin law, the contraction with the remaining centered analytic factor has mean zero. Under Ω_N that assertion is **not** automatically true; the truncated expectation EΩ(A+B), including its possible missing imaginary intensity after conversion to Z, must be retained. Neither the bare opposite-shore covariance C nor (6) equals the CUE mixed-loop value. For example C has the unsaturated linear-clock tail while the CUE pair covariance includes the plateau. The entire signed all-distinct primitive contribution is precisely the remaining potential compensator. The native all-distinct mixed term is still open; no deduction of the full Bourgade–Huang premise, weak Sine₂, or canonical J₂ is made.
