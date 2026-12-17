# BGS-TRACE-810: Compensating nonpairable depth families in the literal finite \(41^{33}\) effective trace

## Statement and scope

Let \(p=41,N=p^{33},T=5p^{32},L=5p^{21},P=T/L=p^{11}\) and \(s=N10^{-80}\). Use the zero-character native kick \(U=e^{isA}M\), \(A_j=\operatorname{Ad}_M^j A\), and the TRACE-809 effective chronological trace at \(k=13\):
\[
 V_{13}=\operatorname{tr}_N\!\left[\prod_{t=0}^{13P-1}\exp\left(is\sum_{a=0}^{L-1}A_{Lt+a}\right)\right].
\]
The product is ascending and \(\operatorname{tr}_N=\operatorname{Tr}/N\). TRACE-809 gives total normalized bare-phase-unwound trace error <.00023 for this approximation. Expand the effective trace in its exact raw Weyl trajectories (no mask replacement for individual trajectories of the original \(U^{13T}\)). Let \(J\) be the once-counted sector for which the full transported labels can be perfectly paired with their opposites. TRACE-809 gives \(|J-f_{13}|<.0001\), where \(f_{13}\) is real and lies in \((-0.02657831843,-0.02657831842)\).

There are three initial pairwise disjoint nonpairable sectors \(A,B,C\), defined below entirely in the exact chronological expansion of \(V_{13}\), such that
\[
  \Re A>16.47,\qquad -3.843<\Re B<-3.841,\qquad
  2.284<\Re C<2.297 .
\]
The remainder \(R=V_{13}-J-A-B-C\) consists of all other nonpairable closed trajectories, counted once, and satisfies
\[
 \Re R<1+.026678319-16.47+3.843-2.284
       =-13.884321681<-13.88.
\]
Only unitarity \(\Re V_{13}\le1\) is used in this last step. This is a finite effective-trace result on large, opposing whole Taylor sectors. It neither bounds the full \(V_{13}\) below in magnitude nor compares the original canonical form factor with CUE. It is not a chronology-preserving equality of individual words with those of the physical map. The original-map comparison remains an aggregate trace estimate only.

## 1. Native setup, exact words, bath, and signed crossing lemma

Use the TRACE-786/806 native Weyl normalization. Split coordinates of each native mark are units; the Cartan action on them is multiplication by \(\lambda,\lambda^{-1}\), with \(\lambda=3+2\sqrt2\) of order \(T_j=5p^{j-1}\) modulo \(p^j\), the \(\sqrt2\) lift reducing to 17 modulo p. For the dominant antipodal rail \(v=(0,7)\), \(-v\), the coefficients are both \(9/20\), common norm −98, and no other raw mark has this norm. Write \(w=9s/20\), \(Q=p^{16}\), \(\sigma^2=s^2(132066/640000)\), \(\beta=T\sigma^2\), and \(\alpha=k^2\beta<1.97\) (\(e^\alpha<7.18\)). Here \(\sigma^2\) is the sum of squared amplitudes over unordered antipodal rails at one raw date; the Wick covariance is **twice** this. Every sector below prescribes a primitive set of raw dominant-rail net-single signed defects, one mark each, in distinct slow residues. Ban all bath insertions in those specific slow residues in every turn. Everywhere else allow arbitrary balanced raw words, independently at every raw (date, rail), where balanced means equal multiplicities of the two opposite labels across all k turns. The exact raw transported label in slow block t at offset a is \(S^{Lt+a}v\). Consequently such a bath does not change the exact imbalance of full Weyl labels. The distinct numbers of occupied raw net defect dates (four, six, ≥eight) prove disjointness and once-counting even with bath insertions of arbitrarily high degree.

For each raw antipodal date/rail the absolute balanced generating factor is bounded by the exponential of its unsigned pair mass. The full bath absolute mass is therefore at most \(e^\alpha\) per marked core placement, also when the bans are ignored. Keeping only one pair per raw date (including across different rails at that date) costs \(O(Tz^2 e^\alpha)\) where \(z=k^2\sigma^2\); a bound \(16Tz^2e^{6\alpha}\) suffices for the four- and six-core sectors and the generous higher-r allowances below. The operator exponential factorials hold in slow chronology by labeling the raw endpoints, ordering by (turn, slow residue, independent continuous uniform), and averaging the uniform tie order. The moving bath chord has a fixed own relative orientation: both its endpoints have the same raw date, so the same slow residue, with their two fixed turns and tie ranks.

The phase contributed by a pair of opposed bath endpoints interleaving another such pair is the signed full symplectic bracket of their first labels. With the pressed core present its extra phase is the symplectic bracket with the signed sum of the core endpoints enclosed. Select a crossed bath chord by least label, freeze other dates and tie ranks, and partition its raw date into intervals of fixed comparisons. For a core of \(2r\) endpoints, there are at most \(4(m-1)+8r+1\) intervals for m bath chords: two moving endpoints compared to the \(2(m-1)\) other bath endpoints and \(2r\) marked endpoints, plus at most \(4r\) cuts from banned residues. Each comparison is monotone under slow floor within this native nonwrapped order.

For a fixed nonzero charge V of valuation j≤5 (minimum split-coordinate valuation), put \(q=33-j\), \(\ell=\lfloor q/2\rfloor\), \(c=\lceil q/2\rceil\). Splitting the clock \(a=a_0+T_c b\) reduces each interval subseries to a geometric progression whose frequency is \(\eta(Ax-B/x)\) modulo \(p^\ell\), with at least one of A,B a unit. The fiber for any frequency has at most \(2p^{\lfloor \ell/2\rfloor}\) roots by a unit-leading quadratic (invert x when needed). The residue-zero contribution is counted separately; for the others bound the partial geometric sum by \(\csc(\pi f/p^\ell)\le p^\ell/(\pi f)+1\). With the native \(\log p<3.73\) this gives
\[
 D \le \frac{2p}{5}\,p^{-\lceil\ell/2\rceil}\left[2+\tfrac23(1+\ell\log p)\right]<3.16\cdot10^{-9}
\]
over \(\ell=14,15,16\), in whole-period normalization. The convenient earlier bound \(3.453\cdot10^{-9}\) can also be used. For bad charge divisible by \(p^6\), freeze the selected chord i and vary one crossing neighbor j; all other contributions to \(V_i\) including the whole core are then fixed. Each sign of the moving contribution imposes at most one class mod \(T_6\), by the primitive split coordinate, so per ordered i,j the bad fraction is ≤\(2/T_6\). Thus the signed bath–bath subtotal per placement is bounded by
\[
 (4\alpha^3+(8r+5)\alpha^2)e^\alpha D+2\alpha^2 e^\alpha/T_6.
\]
The more conservative replacement of the last term by \(\alpha^2e^{3\alpha}/T_6\) is harmless at this literal \(\alpha\). For bath–core crossings of a proper nonzero subset after bath–bath deletion, if \(D_c\) bounds the normalized interval echo for that subset, the analogous bound is
\((4\alpha^2+(8r+1)\alpha)e^\alpha D_c\).
Both formulas follow by summing the exact symmetric marked pair envelope \(\alpha^m/m!\) against the interval/neighbor counts. There is no independence approximation in summing signed intervals.

For a primitive core charge with q=33 the same geometric argument gives \(D_c<1.4\cdot10^{-10}\). At a lower q, separate complete \(T_q\)-periods and an incomplete endpoint segment with total relative loss ≤\(p^{q-33}\). The complete normalized bound is \((2p/5)p^{-q/2}\) with unit coefficients: at even q use simple stationary root counting, and at odd q the remaining digit yields a quadratic Gauss sum of modulus \(\sqrt p\). If only one coefficient is a unit the stationary equation has no root; this does not increase the bound.

After excluding these crossed baths every pair is in one cyclic core gap (or, equivalently, encloses the other full set). Give each gap independent copies of native free Wick variables. Removing repeated use of the same raw date across gaps costs the same sparse fourth-occupation bound because such a repeat has at least four raw endpoints. Restoring forbidden residues in the free model costs at most \(4rLz e^{4\alpha}\) in the generous guard used here. The reason is uniform in r: at a fixed raw date, the independent gap copies have respective available-turn counts \(k_g\) with \(\sum_g k_g\le k\) (the cyclic gaps use disjoint slots). Hence \(\sum_g k_g^2\le k^2\) and their combined unsigned pair factors cost at most \(e^z\) per raw date; removing high or multiply occupied copies uses the fourth-occupation bound. One may not instead simply multiply the full \(e^\alpha\) bound 2r times at larger r. Aggregate independent native Wick variables into each slow slot, variance **\(2\beta/P\)**. In a gap of duration \(a+f\) turns, \(a\in\mathbb Z_{\ge0},0\le f\le1\), its limiting marked moment is
\(e^{-(a+f)\beta}P_a(f)\).
For precise recurrence write \(P_a(f)=Q_a(2\beta f,2\beta(1-f))\); \(Q_0=1\), and
\[
  \partial_v Q_a=-\sum_{j=1}^{a-1}(a-j)P_j^0(u+v)Q_{a-j}(u,v),\quad
  Q_a(u,0)=P_{a+1}^0(u),\qquad
  P_j^0(t)=\frac1j\sum_{\ell=0}^{j-1}\binom j{\ell+1}\frac{(-jt)^\ell}{\ell!}.
\]
This follows by appending an independent semicircular kick to the B factor in \((AB)^aA\): one double mark contributes damping −a/2, and two single marks at separation j split off the unitary free moment of order j with multiplicity a−j. On unit moment polydiscs the coupled Euler vector field is Lipschitz ≤200 and bounded by 85 for k=13; the one-step Taylor remainder ≤\(26^4\delta^2/24\), \(\delta=2\beta/P\), total time \(2\beta<.024\). The conservative \(10^{12}(2\beta)^2/P\) per gap also fits the numeric receipts. Independently the exact discrete gap step bound is \((1+8k)\beta/P\): removing earlier occurrences of the newly appended slot and using \(\|e^{i\sqrt\delta S}-I\|\le2\sqrt\delta\) bounds each remove/reinsert product by \(4\delta\); its mean absolute trace change is ≤\(\delta/2\).

## 2. Sector A: a primitive four-defect family

Take plus coordinates x,y and minus z,w₀, all in the dominant native Cartan orbit with
\(x+y=z+w_0, xy=zw_0\bmod N\), \(r_0=v_p(x-y)\in\{9,\ldots,16\}\), and z defined by a depth \(33-r_0\) unit shift from x, with w₀ determined by the sum. The two near pairs are uniquely matched by the deeper residues, and are not equal as full labels. Select all chronological placements of the four marks, not only alternating ones. The exact unordered signed core-set count for each depth is \(D_{r_0}=T(p-1)^2p^{31}/2\) (choose x, the unit low difference for y, and the independent unit high split shift for z; exchange x,y gives the two representations). No two distinct raw orbit slopes commute since \(\lambda\) has odd order. Bare covariance closure is exact and transported labels stay primitive. Core slow-residue collision removal is bounded uniformly in root by \(6(2/P+2/p^9)/(1-1/p)<2\cdot10^{-13}\); use the two independent native unit grids and the affine root-conditioned differences.

The two alternating Weyl cycles have phase 1. Nonalternating cycles have a constant phase times the character \(e_{p^{r_0}}(\pm\gamma_{r_0}h)\), where \(\gamma_{r_0}=(98/\sqrt2)(\log(\lambda^5)/p)\bmod p^{r_0}\). This follows by expanding the two deep opposing shifts (quadratic products vanish where required modulo N); the low relative-root factor cancels out of the coefficient of h. The unit-digit mask subtracts the character at depth \(r_0-1\). Hensel/integer replay gives circular frequency distance >.137 for all depths 8,…,16. The two mobile endpoints are monotone in opposite directions between their at most two wraps, and the five pair comparisons have at most two equality/order cuts each per piece. Use the safe ≤64 intervals, the gap step variation bound above, and geometric summation by parts. The normalized nonalternating contribution after the full marked scale is <\(10^{-8}\), including additional finite-grid/floor comparison. Upon returning to fine fractional chronology, reindex a wrapped endpoint's turn modulo k (a bijection), then root the continuum time at x.

For the alternating cycles the fractional gap vector is \((f,g,1-f,1-g)\) with independent Haar f,g after the unit-grid coupling. There are k root turns and floor parts totaling k−2. If \(H_{a,b}=\int_0^1 P_a(f)P_b(1-f)\,df\), the resulting leading value summed across the eight strata is
\[
 8D_{r_0} w^4\cdot 2k e^{-k\beta}\,[t^{k-2}]
      \left(\sum_{a,b\ge0}H_{a,b}t^{a+b}\right)^2 .
\]
The eight strata have equal count and continuum limit. The α-weighted turn mass per depth is bounded before order selection by \(k^4 D_{r_0}w^4<14.573\). Core–bath subset valuations give \(D_c<1.6\cdot10^{-7}\) for r₀≥10 and \(D_c<9.07\cdot10^{-7}\) for r₀=9 (the odd q=9 Gauss improvement). The exact polynomial integral is in (16.48308,16.48309). Crossed bath error is <.0111 with conservative constants, and the other errors including doubled variance Euler remain <\(10^{-6}\). Thus \(\Re A>16.47\).

## 3. Sectors B and C: common-slope primitive neutral chunks

For r chunks take plus raw split roots \(x_i\) agreeing modulo \(Q=p^{16}\) but in distinct colors mod \(p^{17}\), and negative \(z_i=x_i+p^{17}a_i\), all \(a_i\) units modulo Q. Require \(\sum a_i=0\bmod Q\) and no nonempty proper zero subsum. Here take \(3\le r\le p\); B takes r=3, C sums all r≥4 (r=2 is not part of either sector). The colors match each plus and minus uniquely. Require cyclically alternating signs. Relative to common x₁ the signed coordinates are \(x_1(1+u_i)\), with \(p^{16}\mid u_i\). Simultaneous X,Y closure follows from the zero-sum primitive list (\(x_i\) agree modulo \(p^{16}\)). Cubic terms have valuation at least 48. In alternating order the Weyl phase reduces to the alternating sum of \(2u_i-u_i^2\) up to a common coefficient, so vanishes by simultaneous X,Y closure and reciprocal expansion. The core sign is \(i^{2r}=(-1)^r\). No other cycle order is part of B or C.

Let \(U_0=Q-Q/p\). Ordered count of roots is \(TQ^{r-1}(p-1)_{r-1}\); all-unit closed increment lists have count
\[
 J_r^{\rm all}=(U_0^r+(p-1)(-Q/p)^r)/Q.
\]
Use the unit Fourier sum at zero, at the other p−1 multiples of Q/p, and elsewhere. Divide by \(r!\) for unordered signed sets. A fixed proper zero subsum imposes a second independent linear equation (solve an inside and an outside variable), so excludes at most \(2^r Q^{r-2}\) ordered lists. For r=4 the exact primitive count is \(J_4^{\rm all}-3U_0^2+3U_0\) by opposite pair partitions. Using the exact r4 primitive count with an unconditioned Haar center costs up to twice the omission fraction (event deletion and normalization); the arithmetic guard below includes it. For r5–13 use all-unit counts in the quadrature and subtract exceptional weights absolutely.

The other plus root time fractions lie on p^−17 grids with distinct nonzero low digits. Match offsets lie on p^−16 grids whose digits satisfy a single exact zero-sum (the \(x_i\) reductions modulo Q agree). Conditional on all allowed residue choices mod p, the independent higher digits couple to Haar with displacements at most p^−16 for plus times and p^−15 for each free shift; the last shift is determined by the sum constraint. Include the T22 floor; all endpoints move circularly by ≤2/P even for r≤41. At a wrap, reindex the affected full turn modulo k before comparing placements. Each pairwise Haar difference is uniform because an available root/offset coordinate enters with coefficient ±1. The probability of ambiguity within distance \(4/P\) for any pair is at most \(16r^2/P\). Outside it chronology and floor allocation are stable. The coarse projection is not assumed to be exactly equivariant under elementary root shifts.

For each of the \((r-1)!r!\) alternating cycles rooted at fixed plus x₁, the rooted time-to-gap torus transform is an isomorphism: its inverse is partial summation, and the alternating time constraint imposes separately zero mod 1 on each odd and even gap group. Thus both groups are independent Haar r-tuples with sum zero mod 1. The sum d in ordinary representatives of each group is 1,…,r−1 and its simplex volume is \(A(r-1,d-1)/(r-1)!\), with Eulerian numbers, by ordinary simplex inclusion-exclusion. For given d₁,d₂ the integer floors sum to \(k-d_1-d_2\), with k possible root turns. The r! root tuple counting cancels the r! in the alternating-cycle count. For the unsigned finite-grid upper bounds let \(D_r^{all}\) include ordered roots times all units and put
\[
 \mathcal M_r=D_r^{all}w^{2r}\frac{k}{(r-1)!}\sum_{j=1}^{k-1}[j(k-j)]^{r-1},\qquad
 \mathcal M_r^{cr}=D_r^{all}w^{2r}(r-1)!k\binom{k+2r-2}{2r-1}.
\]
The first follows from the group generating series \(tA_{r-1}(t)/[(r-1)!(1-t)^r]=\sum_{j\ge1}j^{r-1}t^j/(r-1)!\). The second uses only that a cyclic order has at least one descent (\(d_1+d_2\ge1\)); it is charged on the finite ambiguity event. Consequently the entire finite selected tail r≥14 is bounded by
\[
 7.18\sum_{r=14}^{41}[\mathcal M_r+(16r^2/P)\mathcal M_r^{cr}]<.00220.
\]
No r≥42 is possible, since there are only 41 distinct deeper colors. There is no artificial \(2r\le k\) truncation.

For r=3 every balanced proper subset is an opposite pair or the negative of its complementary pair. Its exact valuation is 17 within matched color and 16 across different colors, hence q=16,17. Unit stationary complete bounds plus one leftover period, and q=33 for unbalanced subsets, give \(D_c<1.4\cdot10^{-10}\). The conservative constants give crossed error <.000425, and the independent sharpened bounds in Section 1 reduce it below .00024. Six root gaps use two triangles per parity (volumes 1/2), 12 cycles and ordered roots divided by 3!. The exact signed quadrature magnitude is in (3.84234833,3.84234835); other errors <\(10^{-6}\). Thus \(-3.843<\Re B<-3.841\).

For r=4,…,8, discard cores with any equal-sign-count proper subset X sum divisible by \(p^{23}\); for r=9,…,13 use \(p^{26}\). With c=23 or 26 respectively:
* If the plus and minus index sets coincide, freeze all but one increment inside and one outside. The inside increment is constrained mod \(p^{c-17}\); the outside is determined exactly by total closure. Conditional bad fraction \(\le(C_r)p^{17-c}\) per such subset, where \(C_r=5/4\) for r≤8 (since \(J_r^{all}>.8Q^{r-1}\)) or \(C_r=3/2\) thereafter (since \(J_r^{all}>.7Q^{r-1}\)).
* If the index sets differ, their symmetric difference has at least two elements, so freeze all but one such root other than x₁, and freeze increments. Its digit enters the X sum with unit slope times \(p^{16}\) modulo \(p^c\); one mod-\(p^{c-16}\) class is allowed. At most r−1 colors were excluded, so bad fraction at most \(p^{16-c}/[1-(r-1)/p]\).
* Union-charge the \(2^r\) matching possibilities and \(\binom{2r}r\) balanced subsets in absolute bath-weighted **crude** placement mass, not continuum mass. Primitive omission is charged \(C_r2^r/Q\), doubled for r4 as above. No independence with slow order is assumed.

For a good core unbalanced X,Y remain units. Good balanced subsets have effective exponent \(11\le q\le17\) in the early range and \(8\le q\le17\) in the later range, with one or both normalized coefficients unit. Thus use \(D_c\le2.22\cdot10^{-8}\) and \(D_c\le5.81\cdot10^{-6}\), respectively. Multiply crossed bath bounds by \(\mathcal M_r+(16r^2/P)\mathcal M_r^{cr}\); use crude masses only for bad and primitive omission events.

For the exact signed center, let \(G_r(t)\) sum the integral of \(\prod_i P_{a_i}(f_i)\) on \(\sum_i f_i=d,0\le f_i\le1\), tagged by \(t^{d+\sum a_i}\). The signed center is
\[
 (-1)^r D_r w^{2r}(r-1)!\, k e^{-k\beta}[t^k]G_r(t)^2.
\]
Compute each simplex by ordinary inclusion-exclusion of coordinates \(f_i>1\), substituting \(P_a(1+f)\) on shifted coordinates, and integrate each monomial by the exact factorial simplex formula. The nominal signed r4–13 sum belongs to (2.29019,2.29021). Exact crossing/sieve/grid aggregate bound is .00361 and the spare assembly bound is .0001 (including \(\delta=2\beta/P\)). With the literal finite absolute tail .00220 this gives \(2.284<\Re C<2.297\).


## 4. Three-chunk sectors at split depths 11–15

Finite zero-phase T22 effective trace, k=13, p=41,N=p^33,s=N·10^-80,T=5p^32,L=5p^21,P_s=p^11; designate Q=p^16. All words below are exact retained terms of the effective expansion at the literal s, with arbitrary locally balanced bath outside the six core residues. For each d=11,12,13,14,15 there is a separate selected nonpairable family with real contribution

    −3.843 R_d < J_d < −3.841 R_d,    R_d=p^(17−d)/(p−2).

In particular d=15 is between −165.7 and −165.5 and d=11 is below −4.678·10^8. Unlike the previous same-mod-p^16 hierarchy, these families have different actual Cartan root depths. They do not control the full trace; their magnitudes force equally substantial positive contributions somewhere in the complement. This extends the explicit cancellation diagnostics, not the desired lower bound on the unmodified rare trace.

### 4.1. Exact depth, irreducible unit lifts and sign

Fix the dominant native rail h(x) with split coordinates (x,C/x) up to the fixed invertible Weyl convention. For depth d use three positive coordinates x_i all congruent modulo p^d and pairwise distinct modulo p^(d+1). For their negatives take z_i=x_i+p^17 a_i, where a_i are units modulo Q. Let x_i=x_0(1+p^d u_i), so the u_i are distinct modulo p. A deep pair's net coordinates are proportional to p^17 a_i(−1,C/x_i²), since products of two p^17 corrections vanish. Expand x_i^−2 = x_0^−2(1−2p^d u_i) mod Q (2d>16). Hence exact closure is

    Σ a_i=0 mod Q,   Σ u_i a_i=0 mod p^(16−d).

For each unit a_1 the second congruence after eliminating a3 fixes a2 modulo p^(16−d), with p^d choices; a2 and a3 are both units as the three u_i are distinct mod p. Thus exact increments count (Q−Q/p)p^d. No pair sums close, because every a_i is a unit with sum zero. The roots count is T(p−1)(p−2)p^[2(32−d)], since modulo p^(d+1) a fixed native residue color has p^(32−d) full visits and three different colors are required. Divide their product by the ordered root/lift count D3 of the earlier common-p^16 family (T(p−1)(p−2)Q²(Q−Q/p)(Q−2Q/p)) to get exactly R_d above; no multiplicities or phases in that ratio.

The core pair matching is uniquely identified by the three deeper p^(d+1) colors and net signs. All six full Weyl labels are different up to opposite, so adding balanced raw-date bath pairs preserves exact nonpairability. A different d, the old p^16 common class, the 4-core positive class and the new 6-core class cannot overlap: the six global unbalanced dates determine d and the three pairs, or determine the different core cardinality. As before impose exactly one net insertion per specified raw date with six distinct effective slow residues; require cyclic alternating core sign; forbid bath at these six slow residues in every turn, and otherwise permit arbitrary locally balanced words date-by-date and rail-by-rail.

Write all six unsigned split coordinates as x_0(1+u), u divisible by p^d. Since 3d≥33, their bracket is exactly additive in the signed difference of 2u−u² modulo N. For every alternating cyclic core order the cumulative sign before a positive endpoint is 0 and before a negative is 1 (after rooting at a positive); hence complete phase is, up to convention sign, e_N(C Σ ε_i(2u_i−u_i²)/2). Simultaneous X and Y closure implies Σ ε_i u_i=Σ ε_i u_i²=0 by the same quadratic inverse expansion. Thus phase exactly 1 under all allowed alternating orders, and i^6 gives an unambiguous negative core.

### 4.2. Clock-Haar shape identical after finite conditioning

A root relative clock variable is T_d times a digit modulo p^(33−d). Distinct depths above are distinct residues of these digits modulo p. Condition on the u_i modulo p^(16−d), so the offset constraints below are fixed; the remaining root-clock digits have mesh p^−17. This uses the first nonzero Cartan lift, which identifies the fixed p-adic root digits with the corresponding clock digits. For matched shifts use clock h_i modulo Q, with a_i=x_i η h_i and λ^T17=1+p^17η mod N. The second exact closure condition is equivalent to Σu_i h_i=0 mod p^(16−d), because x_i/x0=1+p^d u_i≡1 at this modulus. The first then implies Σ h_i=0 EXACTLY mod Q, since modulo Q its extra term is p^dΣu_i h_i, already zero. Conversely these two conditions on h yield closed labels. Given the low residues modulo p^(16−d) satisfying the unit and linear restrictions, h1,h2 have independent higher digits, uniform on a mesh p^−d. The last h3 is exactly minus the sum of those two modulo Q. Therefore all free parameters after conditioning couple to independent Haar variables, with each unsigned endpoint fraction affected by at most 3/P_s (d≥11). For a wrap, use the nearest signed difference on the unit circle and reindex the corresponding turn modulo k, a bijection. Rooting the first positive at zero is done only after continuum clock coupling, not as an exact symmetry of the slow cut.

Thus the continuum shape is exactly the same rooted Haar 6-clock subgroup Σ positive fractions = Σ negative fractions mod1 as in Section 3. Pairwise distances on the continuum have uniform individual marginals (each difference is a primitive integer linear functional of the four independent variables). Adding floor-to-slow-residue error ≤1/P_s makes bad comparisons/collisions a subset of pairwise distances ≤8/P_s; union bound ≤15·16/P_s. Multiply this by the maximum six-mark placement mass times the bath exp α: after dividing by R_d that mass is <69.65 (same exact count-normalization as p16), so this chronology correction is <10^-11 uniformly. On good placements the raw and slow order agree, and the six slow fractional gap lengths differ from their continuum benchmarks by ≤8/P_s. The free moment step bound used in the previous proof makes this rounding negligible, after the same count normalization. Notably the additional lift condition does NOT introduce a different continuous simplex weight.

### 4.3. Uniform signed bath estimates and actual result

For a proper subset of the six core endpoints, a nonzero sign imbalance yields two unit split coordinates, since the base coordinates agree modulo p and the imbalance has magnitude at most 3. A balanced proper subset is an opposite pair or the negative of its complementary pair. A matched pair has exact valuation 17; an unmatched pair has exact valuation d by distinct p^(d+1) colors. Thus proper subset echoes have effective modulus q=33,16,or 33−d (between18 and22). For q=33 use the same direct geometric midpoint interval bound <1.36·10^-10. For q≤22 use full lower periods with stationary root bound (2p/5)/p^floor(q/2) and at most one lower-period remainder fraction T_q/T; the worst value at q16 is again smaller than 1.4·10^-10. This is the identical D_core guard used for the previous p16 proof. Crossing among bath chords, tie uniforms, at most 4m+21 chronology intervals for m bath chords, and the bad-neighbor residue mod p^6 argument remain unchanged: core labels are fixed there and do not enter the uniqueness of a selected bath neighbor's orbit residue. The normalized bound after dividing by R_d is hence <.000425, uniform across 11≤d≤15. Removing the bath in the six core residues, all excessive occupations, and replacing free slow gaps by the continuum marked moments with increment variance 2β/P_s costs <10^-6 after normalization just as in the previous six-core proof, plus the explicitly tiny mesh/slow-rounding error above. No summability argument for the entire unrelated complement is invoked.

In the 12 rooted alternating cycles the independent odd/even fractional gap triples each sum to 1 or 2, and the core sign remains negative. Therefore the exact same rational two-simplex model magnitude (3.84234833,3.84234835) applies after dividing J_d by R_d. Adding the crossed and assembly errors gives the displayed strict (−3.843,−3.841) times R_d. This huge selected sign holds after summing ALL degrees allowed by the bath marker; a sixth-order coefficient is not being interpreted as an all-order contribution.

Numerical scale of R_d times the model magnitude:

    d=11: 467988593.522…
    d=12: 11414355.939…
    d=13: 278398.925…
    d=14: 6790.21769…
    d=15: 165.6150656…

## 5. Four-chunk sectors at split depths 11–15

Use the same literal finite T22 model and depth notation as Section 4. For each d=11,…,15 consider FOUR marked deep chunks, with roots common mod p^d and pairwise distinct mod p^(d+1), shifts p^17 a_i, and exact rank-two closure of the deep nets. Alternate the eight core signs chronologically, use distinct slow residues, and allow arbitrary balanced raw-date bath at all other residues. The resulting selected real all-order contribution is strictly positive and larger than

    4.46 · D_(4,d)^all / D_(4,16)^primitive.

At d=11 this exceeds 5.97·10^16; at d=15 it exceeds 7480. These are unrelated to the earlier small r4 same-mod-p^16 hierarchy in scale, although the normalized free gap moment is the same. In particular strong positive terms exist in the same split-depth hierarchy as the new large negative triples, and are much LARGER than those triples. This is diagnostic of further cancellations, not a proof of full rare-clock dominance in either direction.

### 5.1. Rank-two exact counts

Set Q=p^16, t=16−d. Fix four roots x_i=x0(1+p^d u_i), with u_i distinct mod p. Exact closure is Σa_i=0 mod Q and Σu_i a_i=0 mod p^t. In mod p rank-two kernel of dimension 2, the four coordinate hyperplanes induce four distinct lines: if two coordinates vanish, the remaining two are zero by their distinct slopes. Thus nonzero-coordinate vectors count \((p−1)(p−3)\). Lifting both equations through t digits contributes p^[2(t−1)] by the unit minor in any two distinct columns; thereafter only the total sum survives and gives p^[3d]. Therefore

    D_(4,d)^all = T(p−1)(p−2)(p−3) p^[3(32−d)] · (p−1)(p−3) p^[2(t−1)+3d].

This counts ordered roots with all unit a, not just primitive. As reference D_(4,16)^primitive is the exact older common-mod-p^16 count T(p−1)(p−2)(p−3) Q³ J4 with J4=[U^4+(p−1)(Q/p)^4]/Q−3U²+3U and U=Q−Q/p. In the actual family exclude primitive failures (a proper deep subclosure). Every such failure is included in the sieve below; thus ideal reference can use D_(4,d)^all and charge its bad primitive events explicitly. Raw core colors fix pairing uniquely and the count divide by 4! is unchanged. Four-core means four chunks/eight unbalanced raw dates here, not the earlier one-defect four raw dates.

The alternating phase is exactly 1 because all eight unsigned X coordinates agree mod p^d, with 3d≥33, and exact reciprocal closure forces the additive bracket sum to vanish. i^8 has positive sign. For the physical high clock shifts a_i=x_iη h_i, the two constraints translate to Σh_i=0 EXACT mod Q and Σu_i h_i=0 mod p^t, since d≥t. Conditional on the admissible low residues mod p^t, the higher three h digits are independent uniform with mesh p^-d and the last determined, exactly as in the deeper triple proof. Freeze root residues modulo Q before coupling; the conditional root clock grids have mesh p^−17, and the independent offset grids have mesh p^−d. The last offset moves by at most 3/P, so with the slow floor an endpoint moves by at most 5/P. When a fractional endpoint wraps, reindex its turn modulo k, a bijection. A union bound over the Haar pair distances within 10/P gives a bad-order fraction <1000/P. Hence the same continuum two-group alternating eight-gap model as before, with nominal magnitude 4.4922804640… after normalizing by D_(4,d)^all / D_(4,16)^primitive. Finite grid/slow-rounding and arbitrary balanced bath are checked below; the model is not used as an uncontrolled approximation.

### 5.2. Balanced proper subset sieve at two separated congruence depths

Balanced proper subsets are opposite pairs, balanced four-endpoint subsets, or complements. For opposite pairs their valuations are exactly 17 for matched or d for unmatched, and unbalanced subsets have unit coordinates. For the four-endpoint balanced subsets (two positives and two negatives) reject X valuation ≥26. There are at most three matched choices up to complement and at most fifteen unmatched choices up to complement. Matched colors require a sum of two a_i to be divisible by p^9. Fix all low digits modulo p^t satisfying the rank-two constraints, then one high digit inside the two-set and one outside can be shifted by opposite multiples of p^t preserving total modulo Q. This circulates the partial sum uniformly over its p^t coset; bad fraction ≤p^(t−9)≤p^-4 even with unit constraints. Every nonprimitive event forces some matched proper subset to vanish and is included. For unmatched colors choose one root in the symmetric difference, not the fixed first anchor (there are at least two such). Freeze all roots modulo Q and all increments to retain rank-two conditions. Higher digits of the selected root vary freely; the X sum has coefficient ±1 on that root, hence valuation ≥26 requires one lift class modulo p^10 above Q, of fraction p^-10 (explicitly the λ^T16 clock is linear at this modulus). Thus bad fraction ≤3p^-4+15p^-10. Charge actual bad-word terms in absolute and also charge the corresponding removed nominal mask by the same uniform placement count; no independence with actual chronology is required.

For every good core, balanced subset phases have q=33−valuation between 8 and 22; the ordinary phase from an unbalanced subset has unit X,Y and q=33 as usual. Complete lower periods in q≤22 have stationary bound at most (2p/5)p^-floor(q/2) using simple quadratic critical roots and, when needed, the last Gauss digit; a one-unit/one-nonunit pair gives no stationary roots. At q=8 the bound is worst, <5.81·10^-6, and the arbitrary interval endpoint fraction ≤p^-11 is negligible. For unbalanced q=33 the old <1.4·10^-10 bound is better. Thus D_core<5.81·10^-6 applies uniformly after the sieve.

### 5.3. Quantitative normalized signed enclosure

Use the main T22 primitive alternating finite-family proof with j=4, retaining its exact tie and slow-order conventions. The core ratio cancels from all error budgets because the bath weight estimate depends solely on the placement count and the fixed shape of the core, not on the number of admissible color/lift choices. In units D_(4,d)^all / D_(4,16)^primitive, the valid upper envelopes are: Haar averaged no-bath mass <7.134, crude native placement mass per all bad events <29. With α=k²β<1.97, exp α<7.18, exp(3α)<369, the same bath-cross families give normalized bounds per core placement

    E_bb ≤ (4α³+37α²)·7.18·(3.453·10^-9) + α²·369/(5p^5),
    E_bc ≤ (4α²+33α)·7.18·(5.81·10^-6).

These constants count ≤4m+29 intervals for m bath chords, including all slow ties and forbidden residue cuts. The normalized sieve charge is at most 29(1+7.18)(3p^-4+15p^-10); this explicitly pays the physical bad terms and their originally admitted free model weights. The grid and turn-adjustment guards in Section 5.1, the per-date excess bath, and the free recursion errors total less than 10^-5 in these normalized units. For definiteness charge 10^-4; all previous Euler bounds on test words are deterministic and apply for every fixed core. Combining the two bath bounds times 7.134, the sieve charge and 10^-4 gives <.025. Thus 4.49228046...−.025>4.46. No information about the rest of the nonpairable expansion is needed to certify this selected positive contribution.

The enormous opposite signs of j=3 and j=4 within the very same depth hierarchy do not identify their precise compensation (j4 alone is often much larger than j3); any full approximation must sum more interactions or exploit another exact cancellation. They rebuff a finite argument based on retaining a few low j cores while bounding the remainder by absolute magnitudes.

## 6. Combined conclusion

For \(d=11,\ldots,15\) let \(D_d\) denote the six-date sector in Section 4
and \(E_d\) the eight-date sector in Section 5. These ten sectors and the
three initial sectors \(A,B,C\) are pairwise disjoint. The exact net raw
support identifies the number of core dates; the minimum valuation of
a difference of two unsigned core colors identifies \(d\) independently
of the balanced bath. All words in those sectors are nonpairable by
the full transported-label imbalance criterion.

The rational guards give
\[
  \sum_{d=11}^{15}\Re D_d<-4.79\cdot10^8,\qquad
  \Re E_d>0\quad(11\le d\le15),\qquad \Re E_{11}>5.975\cdot10^{16}.
\]
The lower bound on \(\sum \Re D_d\) from Section 4 is greater than
\(-4.798\cdot10^8\). Since \(\Re V_{13}\le1\) and
\(\Re J>-.026678319\), the real part of the uncounted nonpairable
complement after removing all thirteen sectors is strictly below
\[
1+.026678319-16.47+3.843-2.284
 +4.798\cdot10^8-5.975\cdot10^{16}<-5.97\cdot10^{16}.
\]
Thus the explicit positive and negative families cannot be taken
as a signed approximation to the effective trace: the omitted signed
terms still have a macroscopic contribution on the scale of these
families. The conclusion is purely finite and concerns selected
parts of an exactly ordered **effective** trace. Neither the full
effective trace nor the original physical form factor is evaluated
by these inequalities.

## 7. Verification boundary

The harmonic transport and native arithmetic inputs are TRACE-786
and TRACE-806. TRACE-809 controls the aggregate error of the
approximation and the full pairable sector. It makes no claim that
the effective retained words coincide individually with physical
trajectories. The accompanying rational verifier checks the signed
simplex evaluations, lift counts, crossing envelopes, and strict
guards in normal and optimized Python. The analytic ordering,
phase sums and free moment bounds are separate proof steps above.
No new Lean formalization is claimed for this proof.
