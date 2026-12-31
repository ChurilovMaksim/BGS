# Positive actual soft log-clock block: two-sided digit density and true Hilbert–Schmidt decay

**Scope.** We retain the literal physical U_N, actual mixed holonomies, and the uncompressed positive-word soft transfer L_c=R U_2 R of c28fda3b. A logarithmic block of this true soft transfer has an explicitly spread **common** ordinary winding-digit law on both correlated shores (no independence), with uniform upper density and an inner lower density on a polynomial rectangle. Together with the actual uniform scalar fourth moment ladder this gives true subquadratic Hilbert–Schmidt survival of the soft block on the logarithmic, rather than proportional, clock. The original signed trace admits precisely this soft block up to the already-proved insertion error. Neither the actual signed trace with the remaining sharp bulk nor the full native BGS pin is hereby evaluated.

## 1. Exact uncompressed word and its ordinary digit law

Use the positive definite smooth autocorrelation core g of c28fda3b with p_n≥0, Σ_n p_n=1, p_n=p_−n and all polynomial moments finite, g(1)=1 and support in a fixed O(τ) chord radius. With true mixed inverse fixed axes M_i, R=g(M_1)g(M_2)^2g(M_1). Let T=2J for integer J growing proportionally to log N. The exact product identity

 (R U_2 R)^T = R (U_2 R^2 U_2^-1) … (U_2^(T−1) R^2 U_2^−(T−1)) (U_2^T R U_2^−T) U_2^T

factors the common physical clock to the right (powers grouped in ascending date j, from 0 to T). Each factor is the genuine independent sampling of finitely many integer exponents n with law p_n, at most eight per date, with at least one of each axis at every date. All signs on the two physical shores are correlated, opposite as specified by M_i. Let d_j be the signed two-axis total of these integer digit draws on a single shore, and center the dates by common exact clock translation J so the ordinary label is

 Z=Σ_(j=−J)^J L^j d_(j+J),     R_N=λ^J.                    (1)

Here L is the actual integral expanding clock in the dual winding coordinates; the sign of Z is reversed on the other shore. Multiplicities m_{j,i} of each draw are positive and uniformly bounded by eight. By independence of the integer exponent draws, the centered digit law has characteristic function

 φ(θ)=E e(Z·θ)=∏_(j=−J)^J∏_(i=1)^2 g(e((L^j e_i)·θ))^{m_{j,i}}             (2)

on the ordinary torus. It is real nonnegative. Nonzero φ implies that at every date both centered coordinate representatives of (L^T)^j θ have chord distance ≤8τ from 1. These representatives satisfy the exact unwrapped recurrence: the difference between adjacent bare images is an integer vector whose norm is <1, by fixed ||L|| and τ tiny. Hence projecting in the stable/unstable eigendirections of L^T from the two end times shows that the central representative θ lies in a fixed shape parallelogram of diam O(τ/R_N). Its area is O(τ²/R_N²). Fourier inversion, 0≤φ≤1, gives

 sup_z Pr(Z=z)≤C_τ R_N^-2.                                 (3)

There is an inner density too. On the Euclidean torus ball |θ|≤d/R_N, the sum of squared centered angle arguments over all dates is ≤C d² by geometric sums of λ^{2|j|}. The fixed smooth autocorrelation satisfies 1−g(e(v))≤C_g|v|² for ordinary real v. Choose d>0 small enough depending on g, so the sum of all deficits in (2) is <1/2 there. Since all factors belong to [0,1], φ≥1/2 on this ball. For |z|≤d' R_N with a sufficiently small fixed d'>0, cos(2π z·θ)≥1/2 over the entire support of φ, by its preceding diameter bound (choose d' depending on τ and the fixed projection constants). Fourier inversion and the inner ball therefore give

 inf_(|z|≤d' R_N) Pr(Z=z)≥c_τ R_N^-2.                       (4)

No claim of a uniform law on all labels is made. For every fixed k≥1, the exact independence is not even needed for the Minkowski estimate ||Z||_{L^k}≤C_k Σ_j||L^j||≤C_k R_N, using the uniformly bounded moments of each d_j. Thus Pr(|Z|>R_N N^ε)≤C_k N^{-kε}, for every fixed ε,k>0. Equations (3),(4) are properties of the actual positive digit distribution at its conjugation-centered label, not a phase-ensemble model.

## 2. Transfer to actual physical holonomies with moment-controlled word error

Use the true scalar-free fixed-winding estimates SHA81400a45 and A1/order SHA74d30afc. We give their growth bookkeeping because here the integer digits have unbounded support rather than a fixed alphabet.

For integer labels d,d' the same-leaf product comparison (10), mixed commutator estimate (12) with tail in (13), and ordinary deck commutator via its homogeneous seminorm ≤C|d|/N give
 ||H_d H_{d'}−ω H_(d+d')|| ≤ C (1+|d|)(1+|d'|) η_N,
where η_N=(1+log N)^2 N^-b_* with the same b_*>.99 and arbitrary real base in the same gauge. This is obtained with exactly the fixed-source logarithmic cutoffs, independent of digit sizes: the explicit prefactors of relative-base comparison are |a|(1+|x−y|), mixed commutator |s||u| with tails |s|+|u|, and ordinary deck commutator proportional to |z| times displacement. Each finite product telescope uses only unitary factors, and the bound can be trivial for very large digits. The same proof gives
 ||S(x+a,x) H_d(x+a) S(x+a,x)^*−H_d(x)|| ≤ C (1+|a|)(1+|d|) η_N
for a stable displacement a by the bounded stable-conjugated comparison in 74d30afc with these explicit growth prefactors; reversing or using negative signs does not change them.

At each date j in the physical random word, powers of elementary actual axes, including the inverse on the second shore, combine to scalar times H_{±d_j} up to Cη_N(1+Σ|n|)^2 by the preceding estimate and a unitary power/product telescope (negative powers use H_-e=H_e*+Oη_N at the fixed unit label). Descend the boosts in the ordinary digit construction, inserting each new term on the LEFT of the already-built high-boost word. If c_j=Σ_{k>j} L^k d_k, then
 |L^-j s_(c_j)| ≤ C Σ_(k>j) λ^{j-k}|d_k|.
The random rhs has all fixed L^p moments uniformly bounded in j,J by the geometric series and the fixed digit moments. Exact A1 and conjugation by the common j clock reduce the next multiplication to the preceding stable-conjugated comparison at displacement L^-j s_(c_j). Thus its op error is bounded by Cη_N(1+|L^-j s_(c_j)|)(1+|d_j|). Hölder/Minkowski with all fixed moments shows that the total physical word error (each shore separately) has L^p bound

 ||ε_word||_{L^p}≤C_p(1+J)η_N                           (5)

for every fixed finite p. The same descending insertion produces the low-to-high physical factor order on BOTH shores; no replacement of the negative total winding by inverse of the positive word. Finally undo the common boost J by actual clock conjugation. Thus the two physical words, after removal of their common right U_N^T and after the same unitary coordinate conjugation, are projectively approximated by H_Z and H_-Z with the moment bound (5). This does not claim uniform approximation for every infinite-support word.

## 3. True log-clock soft HS decay

Choose J~K log_λ N with a sufficiently large fixed box exponent K exceeding the actual nearcritical one-copy exponent (the fixed factor permitted by (4) is harmless). Take two independent words of the same actual correlated-shore law; their labels Z,Z' have (3), all moments, and each individual word approximation (5). For any fixed Z, the actual all-base uniform scalar fourth moment ladder (TRACE2124, previously used in 551c8cf6) bounds E over a uniform integer rectangle of radius R_N N^ε of |Tr(H_Z* H_l)|⁴ by C N^{2−c_*}. It applies with fixed terminal contraction H_Z*, regardless of Z itself. The density cap (3) inflates this bound by at most C N^{2ε}. Outside the enlarged rectangle, use the crude absolute N^4 and the above arbitrary fixed moment tail choosing k large afterwards. With ε<c_*/8 this yields E_{Z,Z'} |Tr(H_Z*H_Z')|⁴≤C N^{2−c_*/2}. Identical for negative windings (their distribution remains centered/symmetric and same bound). By (5), fourth moment of the trace error on the two independent physical words is O(N^4(1+J)^4η_N^4)=o(N^{2−c_*/2}) since b_*>.99 and c_* can be decreased below 1/2. Minkowski in L^4 gives the same fourth moment bound for each actual physical shore's pairwise relative trace; the common right U_N^T and common conjugation cancel from its modulus.

Finally the actual operator Hilbert–Schmidt norm of the positive average word is
 ||L_c^T||_F² = E_{w,w'} [|Tr(V_1(w)*V_1(w'))|²−1] [|Tr(V_2(w)*V_2(w'))|²−1]
on both traceless adjoint tapes. (For full tapes omit the −1.) The scalar subtractions simply encode removal of the scalar adjoint flags; no positivity of an individual signed all-traceless word is needed. By Cauchy over the same correlated shore draws and the just-proved fourth moments, we get

 ||L_c^T||_F²≤C N^{2−c_*/2}.                             (6)

The result concerns logarithmic T of the uncompressed positive soft operator, with both shore correlations retained. Equation (6) improves true early soft HS survival, not a uniform contraction on all-traceless vectors or the signed trace o(N). By c28fda3b this very block may be inserted in the original signed K clock at o(N) expense per clock; the remaining arbitrary physical sharp bulk is not an independent terminal product or positive scalar trace. Bounds (3),(4) also make the ordinary winding law genuinely broad, compatible with the actual averaged crossed entropy/one-copy tests after word errors, but do not by themselves yield a four-endpoint spectral gap.

**Boundary.** Fixed τ, all actual holonomies kept; no independence between physical sign shores, no claim of Haar design for them, no actual scalar Lévy stationarity or BGS/J2 evaluation. The new proof is positive integer-digit probability plus uniform explicit moment control of the actual ordered boosted multiplications and actual scalar moment ladder.
