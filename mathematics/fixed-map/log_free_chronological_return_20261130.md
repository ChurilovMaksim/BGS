# A log-free chronological trace estimate for every odd dimension

The [dyadic norm argument](dyadic_commutator_named_return_20261129.md) loses a factor \(\log r\) by bounding each merge at quadratic order. This note removes that factor. At the fixed τ=10^-80, the strongest bounds below give one fixed bounded modulated local count gap \(>0.107\) for every odd \(N\) from \(10^{16}\) through \(7\cdot10^{50}\) and \(>0.590\) for every odd prime power from \(10^{16}\) through \(2\cdot10^{52}\). They use a window of 100,000 mean spacings. The asymptotic fixed nonzero coupling remains open.

## A quadratic trace expansion which does not accumulate errors at each scale

Use the [literal kick](fixed_map_path_model.md) and write A_j=M^j A M^(-j), and let I be any contiguous subinterval of [0,r−1] of length m. Use normalized Schatten norms. Put P_I=∏_(j∈I)^increasing exp(it A_j), X_I=it∑_(j∈I) A_j, Y_I=−(t²/2)∑_(j<k in I)[A_j,A_k], W_I=e^(X_I)e^(Y_I) and Q_I=1+X_I+X_I²/2+Y_I. Both exponentials in W_I are unitary for real t. Assume that at subblocks occupying a fraction x of the root length, the bounds are ||X||₂≤a√x, ||X²||₂≤zx and ||Y||₂≤zx.

For two consecutive children L,R the exact polynomial identity is Q_I=Q_L+Q_R−1+X_LX_R. At each node, writing a_I=a√x and z_I=zx, use trace Hölder and the real-argument exponential Taylor remainder:
\[
 \|W_I-Q_I\|_1\le (7/6)a_Iz_I+z_I^2/2,\qquad
 \|W_I-1-X_I\|_2\le (3/2)z_I,\qquad
 \|W_I-1\|_2\le a_I+z_I .
\]
All norms are normalized; the trace norm products use Schatten Hölder. For the first bound the cubic term of e^X, quadratic term of e^Y and the product of the linear errors contribute a_I z_I/6, z_I²/2 and a_I z_I. The cross product (W_L−1)(W_R−1) differs from X_LX_R in trace norm by at most (3/2)(z_L a_R+a_L z_R+z_L z_R). This follows by replacing its left factor and then its right factor and applying Hölder. Its first two terms cost ≤(3/(2√2))a_I z_I, and the last ≤(3/8)z_I².

Telescope \(P_I-W_I\) recursively by first comparing \(P_LP_R\) to \(W_LW_R\), then to \(W_I\); all exterior factors in these telescoping steps are unitary. For the local comparison write \(W_LW_R=W_L+W_R-1+(W_L-1)(W_R-1)\) and use the exact polynomial identity. Include W_root−Q_root after the telescope. Each W_I−Q_I appears at most twice, so the total trace-norm error is at most 13az+(11/4)z². For the cubic contribution, at each split the sum of (s_child/s_parent)^(3/2) is at most (1/3)^(3/2)+(2/3)^(3/2), hence the sum over the tree is below 3.8 times the root. This makes the cubic coefficient (7/3+3/(2√2))×3.8<13. For the quadratic contribution, the exact sum of the squared block sizes is 2m²−m plus the number of odd internal block sizes. This identity follows by induction, since 2(floor(s/2)²+ceil(s/2)²)=s²+1 for odd s and =s² for even s. There are at most m−1 internal nodes, so the quadratic tree factor is at most 2, and (1+3/8)×2=11/4.

The real trace of Q is 1−||X||₂²/2 because X is anti-Hermitian and Y is a sum of commutators. Therefore
\[
 \operatorname{Re}\operatorname{tr}_N P_I
 \ \ge\ 1-a^2/2-13az-(11/4)z^2 .
\]
At the full bare return, P_I=ρ^-1 U^r. Since P_I is unitary, the same result directly gives ||P_I−I||₂²≤a²+26az+(11/2)z². The proof needs no operator-norm smallness for the product or its sums. Real-time unitarity replaces that assumption. This is a log-free scalar-return estimate and does not require a separate approximation to e^X.

## Common bounds for the fourth moment and the full chronological commutator

Use the [affine conic and two global lag classes](dyadic_commutator_named_return_20261129.md#two-cyclic-lag-classes-bound-the-divisor-average) with K(N)=∏_(p|N)(1+1/p), d(N) the divisor count, h=N/r and ω the number of odd prime factors. For two fixed literal input labels u,v write L_v=r/ℓ_v with ℓ_v their individual period, and D_uv=gcd(det(u,v),det(u,√2 v)). Group a pair of time indices by the Weyl output S^j u+S^k v. At each output use multiplicity ≤L_u L_v 2^ω min(m,gcd(N,det(S^j u,S^k v))). The trivial bound m L_v also holds. For the product B_I² with B_I=∑ A_j, retain all pairs, even if the determinant vanishes modulo N. The affine count uses the full local norm-one group on every prime power where the determinant vanishes, so the same bound holds there, including a globally zero determinant. Apply the divisor sum and two global lag classes as before. The normalized Hilbert–Schmidt bound is
\[
 \|B_I^2\|_2\le m\sqrt{2^\omega K(N)h\,d(N)}
 \sum_{u,v}|c_uc_v|\sqrt{2L_uL_v(D_{uv}+4/3)} .
\]
For t² times this bound, include only chronological pairs to bound ||Y_I||₂. Each Weyl commutator coefficient has modulus ≤2 and Y includes a factor 1/2, so the same constant works. No chronological sign cancellation is required.

For all subblocks of a root of length r, use a=C|t|√(12r). Since r≤2^(1−ω) N K(N), we can take
\[
 z=2t^2 N K(N)\sqrt{d(N)} \sum_{u,v}|c_uc_v|\sqrt{L_uL_v(D_{uv}+4/3)} .
\]
The literal 32 coefficients have C<1.151. If the first coordinate is nonzero, L_v=1. Otherwise let k be the positive odd part of the second coordinate. If k=1 then L_v=1. Otherwise k is a power of a single odd prime p and L_v≤k+k/p, from the prime-power reduction kernel and the group order for an omitted factor. Exact weighted replay gives the coefficient multiplying t² N K(N)√d(N) strictly below 152. It is enough to use a≤(1151/250)|τ|N^(3/2) and z≤152 τ²N³ K(N)√d(N).

For unbounded odd sequences this excludes weak Sine₂ whenever \(|\tau_N|N^{3/2}K(N)^{1/2}d(N)^{1/4}\to0\). It removes √log N from the previous sufficient condition on τ. On each fixed odd prime-power tower this includes o(N^-3/2 (log N)^-1/4). For primes it gives o(N^-3/2) without a logarithmic loss, now for both splitting types by the same method. A sufficiently small fixed multiplier in the corresponding sufficient bound gives uniform separation as well. The bounded statistic is the [previous modulated count witness](dyadic_commutator_named_return_20261129.md#one-fixed-bounded-statistic-and-the-explicit-comparison), with expectation at least the absolute normalized return trace.

## Sharpened multiplicity and final finite endpoints

For the sharper count, note that the global multiplier λ^(j'−j) is an element of the cyclic group of order r. It determines j' uniquely within the period even when the label orbit has repetitions. After choosing the first time in this way, pay only the orbit repeat of the second label. One can instead classify the second time first. Thus replace L_u L_v by min(L_u,L_v) everywhere in the moment estimate.

The refined global weighted coefficient is below 54. More precisely the rational upper is 2587809837393547096/48000000000000000. Using Σ |c_v|√L_v instead of C√12, the leading coefficient of |τ|N^(3/2) is below 3.3. At every odd N≤7×10^50, use √d(N)<80,000 and K(N)<18/5, both certified up to the larger cap 10^51. The divisor maximum through 10^51 is 6,341,787,648, obtained by visiting 5,592,614 ordered exponent vectors. It follows that a<0.00062 and z<0.534. The exact comparison gives physical mean minus reference mean >0.1075167, so the gap >0.107 holds for every odd N in [10^16,7×10^50] at literal τ.

The prime-power endpoint is **2×10^52** with gap >0.590. For N=p^j, use a≤A_p |τ|N^(3/2)√R and z≤Z_p τ²N³√(KRd(N)), without absorbing r/N into K. Here R bounds r/N, K bounds 1+1/p, A_p bounds Σ|c_v|√L_v, and Z_p bounds twice the weighted conic sum with min(L_u,L_v). For p=7, S has order 3 modulo 7. The split root 3 sends λ to 2, whose order is 3. Lifting gives R≤3/7. For p≥11, every supported label is primitive and all losses are one. The exact terminal rational guards use the following rows.

| p | K | R | A_p upper | Z_p upper | d(N) upper | a upper | z upper |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 4/3 | 4/3 | 1.2075 | 22.4200 | 110 | 0.03950 | 0.25100 |
| 5 | 6/5 | 6/5 | 1.1550 | 22.3710 | 75 | 0.03580 | 0.18600 |
| 7 | 8/7 | 3/7 | 2.7971 | 51.8930 | 62 | 0.05180 | 0.22900 |
| ≥11 | 12/11 | 12/11 | 1.1510 | 22.3710 | 51 | 0.03410 | 0.14000 |

These give gaps at least 0.593078625, 0.71365578, 0.59623703 and 0.779456595 respectively before rounding to the common statement. The comparisons are for the fixed bounded modulated statistic in a 100,000-spacing window. The physical limit at fixed nonzero τ remains open. The all-odd shrinking condition follows from the displayed error: the imposed factor makes both \(a\) and \(z\) tend to zero.


## Reproduction and limits

The [exact integer replay](../../computations/verification/log_free_return_envelope_replay.cjs) checks the 32 literal coefficient bounds, the four prime-power rows, and the all-odd divisor search and final comparisons. Assigning nonincreasing exponents to consecutive smallest odd primes minimizes the odd size for a fixed exponent multiset, so the search covers all feasible multisets. The trial division in the replay covers the first 32 odd primes. The analytic trace inequality is proved above, rather than inferred from the finite replay. No new claim is made about the limit at a fixed nonzero coupling.

