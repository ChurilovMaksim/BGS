# Sharp microscopic factorial-moment transport hierarchy under finite-order displacement and source count moments

**Registry:** BGS-TRACE-1980. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**General theorem.** Consider any two N-point spectra on the unfolded circle of circumference N, with multiplicities allowed, matched by labels x_i and x_i+δ_i (choose any real lifted displacements). Fix transport exponent s≥1 and factorial order k≥2. Suppose
\[
 e_s=\left(N^{-1}\sum_i|\delta_i|^s\right)^{1/s}\longrightarrow0.
                                                               \tag{1}
\]
Let c_j count ORIGINAL points in unit half-open bins j∈Z/N. A fixed finite source count moment p, with
\[
 k<s+1,\qquad
 p\ge p_c(s,k):=\frac{k(s-1)+1}{s+1-k},\qquad
                         \sum_j c_j^p\le C_p N,              \tag{2}
\]
suffices to transfer all fixed compact common-origin local kth factorial correlation tests defined below. If instead the original unit-bin counts have a uniformly bounded cap (p=∞), transfer holds for k≤s+1. These thresholds are sharp as general count-moment assumptions: whenever the corresponding condition fails, matched examples satisfy the given source count bound and (1), but even a **fixed interval kth falling-factorial count moment** has a nonzero limiting difference. Counterexamples can be simple spectra, and for k>s+1 require only uniform bounded source counts. In particular for RMS transport s=2, pair moments require cubic count control (the separate canonical pair theorem is stronger for the Heisenberg weighted trace); third local factorial moments require a uniform source cap rather than any finite p; fourth and higher local factorial moments cannot in general be transferred by RMS even with bounded original bin counts. This distinction is separate from weak common-origin point-process transfer, which does not imply moment convergence or uniform integrability.

## 1. Precise local tests and normalization

A fixed bounded Lipschitz function f:R^k→C compactly supported in [-L,L]^k defines a common-origin factorial functional on the unfolded N-circle:
\[
 \mathcal M_{k,N}(x;f)=\frac1N\int_0^N
     \sum_{\substack{i_1,\ldots,i_k\ \mathrm{distinct}}}
     \sum_{a_1,\ldots,a_k\in\mathbb Z}
       f(x_{i_1}-u+a_1N,\ldots,x_{i_k}-u+a_kN)\,du.           \tag{3}
\]
For N>2L each selected label has at most one lift in the support for each coordinate of a tuple. The summation is over distinct LABELS even if two eigenangles coincide; this is the usual factorial counting convention. The factor 1/N averages the single common origin uniformly. The theorem includes fixed smooth compact tests and compact Fourier-modulated tests f(y)=g(y)e^{2πi ξ·y}, with bounded Lipschitz compact g and fixed real ξ. It also covers products of indicators of fixed bounded half-open intervals in the coordinates (and finite linear combinations of these), treating their strict boundaries by origin averaging rather than claiming pointwise Lipschitz continuity. For the common interval I=[0,L) this is exactly
\[
 \mathcal M_{k,N}(x;1_{I^k})
      =N^{-1}\int_0^N (C_x(u,I))_{\underline k}\,du,
\]
where C_x counts the unfolded circle points in u+I and \(z_{\underline k}=z(z-1)\cdots(z-k+1)\). The first moment k=1 is exactly ∫f independently of the spectrum for all such one-point tests. We assert transfer of the fixed compact functionals (3), not arbitrary growing Fourier tests, or the full Heisenberg-scaled global trace products from local convergence.

All displacements and bin units in this note are **unfolded**. For angular radians Δ_i the conversion is δ_i=N Δ_i/(2π); it does not affect a little-o scale, but is fixed here.

## 2. Source count controls the arrival k-th moment of rare moved points

Call an index good if |δ_i|≤1 and bad otherwise. Its exact source-target unit-bin transport count x_{lj} among bad indices has row sums ≤c_l; target occupancy b'_j=∑_l x_{lj}. For finite p define
\[
 S_j=\sum_l x_{lj}^p,\qquad
 E_j=\sum_{\substack{i\ \mathrm{bad}\\i\ \mathrm{arrives\ in}\ j}}
                        |\delta_i|^s .
\]
For every nonempty arrival bin E_j≥b'_j≥1. For any q≥1 real, at most 5q source bins have circular index distance ≤2q; by finite Hölder they contribute at most (5q)^{1−1/p}S_j^{1/p}. Any point from a farther source bin has true circular displacement >q in unfolded units (bin distance minus one); its given lifted absolute displacement cannot be smaller. Thus
\[
 b'_j\le (5q)^{1-1/p}S_j^{1/p}+E_j/q^s.                       \tag{4}
\]
If q exceeds the circular length the near region saturates, its count is still ≤5q, and the far estimate remains true with zero far mass. Choose q=(E_j/S_j^{1/p})^{1/(s+1-1/p)} when ≥1. This gives
\[
 b'_j\le C_{p,s} S_j^{s/[p(s+1)-1]}E_j^{(p-1)/[p(s+1)-1]}.
                                                               \tag{5}
\]
If this optimizer is <1, E_j<S_j^{1/p}; (5) follows from b'_j≤E_j since the two exponents on S_j and E_j combine to exactly one when S_j=E_j^p. In fact for p>1 one also has S_j≤(b'_j)^p≤E_j^p so q≥1 automatically, but the preceding argument covers either case. Empty bins have zero both sides. The finite p in (2) is >k≥2, so no p=1 case of this optimization is needed for sufficiency.

Let a=sk/[p(s+1)-1], b=k(p−1)/[p(s+1)-1]. The threshold in (2) is exactly a+b≤1. Source count is paid only once:
\[
 \sum_j S_j=\sum_{l,j}x_{lj}^p
        \le\sum_l\left(\sum_jx_{lj}\right)^p
        \le\sum_l c_l^p\le C_pN,\qquad
 \sum_j E_j\le N e_s^s .
\]
Raising (5) to order k and applying generalized Hölder over N target bins (including the factor N^{1−a−b}) yields
\[
                      \sum_j(b'_j)^k\le C N e_s^{s b}=o(N).  \tag{6}
\]
This handles arbitrary arrival clusters without a maximum displacement or target cap. For the original bad occupancy b^0, ∑ b^0_j≤N e_s^s, b^0≤c. The threshold p_c−k=(k−1)^2/(s+1−k)>0. Interpolation gives
\[
 \sum_j(b^0_j)^k
 \le(\sum b^0_j)^{(p-k)/(p-1)}
             (\sum (b^0_j)^p)^{(k-1)/(p-1)}
 \le C N e_s^{s(p-k)/(p-1)}=o(N).                            \tag{7}
\]

If instead c_l≤C_∞ uniformly, near mass in (4) is at most C q. Optimizing q=E_j^{1/(s+1)}≥1 gives b'_j≤C E_j^{1/(s+1)}. For k≤s+1, Jensen in the sum of energies yields ∑(b'_j)^k≤CN e_s^{sk/(s+1)}=o(N); original bad occupancy has ∑(b^0_j)^k≤C^k N e_s^s=o(N). These include the equality k=s+1. Thus (6)–(7) are replaced by the appropriate cap bounds without an artificial finite p limit.

## 3. Transfer of the genuine common-origin local factorial tests

At either endpoint, the good occupancy in each bin is pointwise bounded by the fixed-radius convolution of the original count array c (good shifts at most one unfolded unit). Thus its count p moment is O(N) under (2) by finite Young, and its kth moment is O(N) since k<p. In the cap case good counts stay uniformly bounded. For a common origin u let G(u),B(u) be good and bad counts in a fixed bounded window containing the support of f in every coordinate. Enlarging the window by a fixed unit-bin collar changes only constants. Such local counts are bounded by sums over O_L(1) bins. By the elementary bound on powers of a finite sum and counting each bin for a bounded origin length, normalized origin integration gives
\[
      N^{-1}\int_0^N G(u)^k\,du=O(1),\qquad
      N^{-1}\int_0^N B(u)^k\,du=o(1)
\]
at both endpoints, using (6)–(7) or cap estimates. Every tuple with at least one bad label contributes absolutely at most C_f[B(u)G(u)^{k−1}+B(u)^k] in aggregate, by the binomial bound on (G+B)^k−G^k (which also bounds the factorial distinct-label subset). Hölder on the normalized origin measure shows that both endpoint bad-tuple totals are o(1).

It remains to compare good-only tuples using the SAME labels and actual displacements. For bounded Lipschitz compact f, the exact difference for a fixed tuple of good labels is bounded by C_f∑|δ_i| and is zero unless every original label lies in the enlarged support of f relative to the origin. For each chosen label i and each origin where it could contribute, all other relevant labels lie within a fixed bounded distance of its original position. Let y_l be the convolution of c by a fixed counting window of radius depending only on L; then at most y_l^{k−1} partner lists correspond to i in original bin l. The origin interval of possible contribution by one i has uniformly bounded length. Thus good-only change in (3) is at most
\[
               \frac{C_f}{N}\sum_{i\ \mathrm{good}}
                          |\delta_i|(1+y_{l_i})^{k-1}.        \tag{8}
\]
For the hard interval product, difference of the two product indicators telescopes over one coordinate at a time; the change of membership of i is confined to endpoint-origin intervals of combined length at most C|δ_i|, while all other source positions must still be in the enlarged bounded windows. The same (8) therefore holds, truly averaging over the common origin; no uniform pointwise continuity at interval edges is presumed. Periodic lifts cause no extra term: for good moves one uses the corresponding translated lift, and integrates modulo N in the bounded support neighborhood, with N sufficiently large compared with L.

If p=∞ the local y_l are uniformly bounded, and (8) is O(e_s) by Hölder (or directly for s=1). Under finite (2), s>k−1≥1. Let q_0=1+(k−1)s/(s−1). Then p_c≥q_0 because after clearing the positive denominators the difference has numerator s(k−1)(k−2)≥0. Thus ∑ c_l^{q_0}=O(N), ∑(1+y_l)^{q_0}=O(N), by ordinary Hölder and fixed-window Young. Applying Hölder to (8), using exponent s and its conjugate s/(s−1), gives
\[
 \frac1N\sum_i |\delta_i|(1+y_{l_i})^{k-1}
 \le e_s\left(\frac1N\sum_l c_l(1+y_l)^{(k-1)s/(s-1)}
                                             \right)^{(s-1)/s}
 \le C e_s.
\]
Here the weighted source count in parentheses is bounded by Hölder with exponents q_0 and q_0/(q_0−1) and the q_0 moments just established. Good-only and bad-tuple estimates prove the theorem for all stated tests without postperturbation occupancy assumptions or a maximum bound on the bad displacement magnitudes.

## 4. Sharpness: explicit matched source and destination spectra

Choose I=[0,L) with any fixed L>0. Let M≈N^{1/k} be the number of added cluster points. Use an equally spaced (N−M)-point background on the unfolded circle of circumference N, unchanged in both spectra. Its spacing exceeds one unfolded unit, so every source bin contains at most one background point and every fixed bounded unfolded interval has O_L(1) background count.

For the first spectrum add r copies at each of q adjacent unit-bin centers j+1/2, j=0,…,q−1, with M=qr. For the second spectrum move all M added cluster points to the first center 1/2; match the background unchanged and the r points at successive centers to that cluster. In the finite-p case not satisfying (2), with k≤s+1, choose
\[
 0<\alpha<\min\{1/k,(k-1)/(ks)\},\qquad
              p/k-(p-1)\alpha\le1,
\]
q=floor(N^α), r=floor(N^{1/k}/q). Such a choice exists for 1≤p≤k by a sufficiently small α. For p>k it follows exactly from p(s+1−k)<k(s−1)+1, including k=s+1 where every finite p qualifies. Thus M/N^{1/k}→1, q→∞. The original source moment obeys ∑c_j^p≤N+q(r+1)^p=O(N). The matched displacement cost is
\[
 e_s^s=N^{-1}r\sum_{j=0}^{q-1} j^s
            \le C N^{-1}M q^s
                 =O(N^{1/k+s\alpha-1})\longrightarrow0.      \tag{9}
\]
For k>s+1, set q=floor(N^{1/k}), r=1, M=q instead, giving uniform bounded original bin counts even for p=∞ and cost O(N^{(s+1)/k-1})→0. These constructions cover precisely the false regimes of (2) or the failed cap threshold. For p=1 the original count bound is tautological; no division by p−1 is needed in its choice of α.

The source cluster intersects any interval u+I in only O_L(1) of its q bins and hence contributes at most C_L r points. The set of origins where it intersects has length O_L(q+1). The difference of kth factorial count from the background-only count, normalized by N, is bounded by C_{k,L}(q+1)(r+1)^k/N=O(q^{1−k})→0, since M^k/N→1 and q→∞. The target cluster of M points is contained in u+I for origins of total length exactly L; the remaining background count there is O_L(1). The factorial difference is \((M+B)_{\underline k}-B_{\underline k}=M^k+O_{k,L}(M^{k-1})\) uniformly in those bounded B values. Its normalized integral therefore tends L M^k/N→L, while other origins have no cluster contribution. The unchanged background cancels when comparing the two spectra. Thus the kth interval factorial common-origin moment differs by L+o(1), despite (1). The same examples fail even for a fixed smooth compact product test f(y)=∏_{a=1}^k g(y_a) with g nonnegative, smooth, compactly supported, and nonzero. The source excess is bounded by the same O(q r^k/N) estimate in the enlarged support of g; the target pure added-cluster tuples have exact contribution \((M)_{\underline k}N^{-1}\int g^k\to\int g^k>0\), while all tuples containing fewer than k added cluster labels have total contribution O(M^{k−1}/N). The background is identical and cancels. This proves sharpness in the smooth compact class as well as for the interval count.

If desirable use simple spectra in the construction. Perturb each point in each configuration by at most N^{-k-2} in unfolded units to remove all exact coincidences. Source cluster bin centers have fixed interior margins, and the background spacing exceeds one by order M/N≫N^{-k-2}, so the same source count bound holds. Matched e_s changes by at most 2N^{-k-2}. For any prescribed ordered k distinct labels, a shifted endpoint indicator changes the tuple's interval membership on an origin set of length at most 2k N^{-k-2}; there are at most N^k tuples, giving normalized factorial-count moment error O(N^-3). Thus simple perturbations preserve both the limiting difference and matching. For the smooth product test its Lipschitz difference for each tuple is O(N^{-k-2}), even using the full origin interval in the average, so summing at most N^k tuples is O(N^-2) and gives the same conclusion.

## 5. Consequences and relation to the actual native program

In the previously proved deterministic canonical Fourier RMS transfer for k=2,s=2, the source cubic threshold p=3 is optimal. The present theorem extends the sharp threshold to fixed **local** compact common-origin factorial tests of every order and finite displacement cost. In particular RMS transport transfers third local factorial moments under a uniform original unfolded-bin cap, but not under any fixed finite count moment; fourth and higher can fail even under a uniform cap. Conversely a genuinely stronger unfolded displacement L^s control with s>k−1 permits a finite count-moment threshold explicitly given in (2). The counterexamples distinguish weak convergence (unaffected by a vanishing fraction of relocated points) from factorial-moment convergence and uniform integrability.

The actual native bare comb has all fixed finite count moments but not a uniform bin cap; the previous actual bare RMS/cubic canonical theorem gives the specific pair conclusion t=o(N^-5/3). The actual literal phase-rigidity TRACE1953 supplies suitable RMS weak matching in its stated perturbed regime, but does not establish a uniform original cubic count bound, let alone all the conditions above for a full factorial hierarchy. This general transport theorem is a sharp stability criterion/obstruction and does not prove fixed-pin Sine2, canonical V→8/3, or any presently open native higher signed trace estimate.

Dependencies: elementary finite Hölder, Young, transport-energy split, compact function Lipschitz and common-origin endpoint integration; the already reviewed cubic canonical transfer companion for the stated separate global pair result. Numerical and Lean checks concern finite transport arithmetic, thresholds, and explicit local factorial-count collapse controls, not the native fixed-pin BGS conjecture.
