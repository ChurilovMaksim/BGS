# The nonalternating pure inverse pair at exact depth nine

**Companion to:** BGS-TRACE-1014.

See the [alternating proof and all-word synthesis](native_n34_sixth_parallel_pure7_depth9.md).

## 1. Statement

Use the raw modular Weyl convention of FM-001, §1 of [Fixed-model symmetry theorem](fixed_model_symmetry_theorem.md), and the sixth-coefficient normalization of TRACE-1008, Statement in [Native sixth date sectors](native_n34_sixth_date_sectors.md). Put \(m=5k\), \(A_j=M^jAM^{-j}\) for the \(m\) successive dates, and define, for real formal variables,
\[
K(t)=\prod_{j\ {\rm increasing}}\exp(i t_j A_j),\qquad
K_0(t)=\exp\!\left(i\sum_jt_jA_j\right),\qquad
\operatorname{tr}_N=N^{-1}\operatorname{Tr}.
\]
The datum is \([{\rm degree}\ 6]\operatorname{tr}_N((K-K_0)^*(K-K_0))=[{\rm degree}\ 6](2-2\operatorname{Re}\operatorname{tr}_N(K_0^*K))\). On a monomial at six distinct dates the prefix of \(K_0^*\) of length \(r\) contributes \((-i)^r/r!\) and the remaining increasing suffix of \(K\) contributes \(i^{6-r}\). Thus the outer real factor is \(-2i^6=+2\), with the prefix and suffix in precisely the order \(K_0^*K\). The raw modular operators satisfy \(T_N(a,b)T_N(c,d)=e_N((ad-bc)/2)T_N(a+c,b+d)\), and \(\operatorname{tr}_N T_N(v)\) is 1 at \(v=0\) and 0 otherwise. FM-001's symbol makes each pure modulation rail \((0,\pm7)\) coefficient \(1/2-1/20=9/20\); the remaining symbol terms do not contribute to these raw rails.

Let \(p=41\), \(N=p^{34}\), \(\beta=N10^{-80}\), and \(k=\lfloor(42000\beta^2)^{-1}\rfloor\). In the homogeneous sixth coefficient of the unweighted chronological-minus-unordered Hilbert–Schmidt comparison for the literal zero-character map, retain six distinct physical dates, three occurrences of the raw rail \((0,7)\) and three occurrences of the raw rail \((0,-7)\), exact common split-slope depth nine, and the nonalternating cyclic words. With all six formal times set to \(\beta\), the resulting real signed subtotal has absolute value less than \(3.0931\cdot10^{-13}\). The original words whose cumulative nodes have maximum collinear occupancy five contribute less than \(2.514\cdot10^{-13}\) in absolute value. Those with at most four contribute less than \(5.791\cdot10^{-14}\). These classes do not overlap. This is a finite bound on one specified Taylor sector, not on other rails or depths, the full sixth coefficient, an all-order loss, or a spectral limit.

## 2. Chronological variables and word coefficients

Fix the earliest high clock \(A_0\) and the common physical date residue. There are at most \(k\) choices of \(A_0\) and five common date residues. Subtract the earliest high clock and divide the high-clock increments by \(p^8\). The actual dates satisfy
\[
0=z_0<z_1<\cdots<z_5\le K_A,\qquad
K_A=\left\lfloor(k-1-A_0)/p^8\right\rfloor.
\]
Write \(K=\lfloor(k-1)/p^8\rfloor\), \(q=p^{16}\), and \(Q=p^{25}\). With chronological raw signs \(x_i=\pm1\), put \(S_j=\sum_i x_i z_i^j\). Choose \(\sqrt2\equiv17\pmod p\) and set
\[
\epsilon=\log((3+2\sqrt2)^5)/p,\qquad c=\epsilon^2/6,\qquad
g_W=49\epsilon/\sqrt2.
\]
In the split coordinates \(X=a+\sqrt2 b\), \(Y=a-\sqrt2 b\), the native one-step map acts by \(3+2\sqrt2\) and its inverse. Modulo 41 the first multiplier is \(37\), of order five, so its square has order five as well. Since the pure rail has two unit split coordinates, parallel slopes modulo 41 require a common physical date residue. Closure modulo 41 then forces \(\sum_i x_i=0\) as an integer, since its magnitude is at most six. The principal step has \(v_p(\log((3+2\sqrt2)^5))=1\); the split-slope congruence at depth nine therefore gives a common high-clock class modulo \(p^8\), and exactness of depth gives primitivity of the scaled differences. A common Cartan time preserves the wedge and can be removed from all rails. In the resulting coordinates the signed odd and even Taylor expansions of the principal units give the exact closure
\[
S_1=t p^{18},\qquad S_2\equiv0\pmod q,\qquad t+cS_3\equiv0\pmod {p^7}.
\tag{1}
\]
The odd cubic survives, whereas the even quartic is beyond the normalized even modulus. Higher odd terms vanish as well. Exact depth nine is primitivity of \((z_1,\ldots,z_5)\) modulo \(p\); we do not impose \(t=0\).

For a cyclic word, set \(\ell_i=x_i(\sum_{\mathrm{after}\ i}x_j-\sum_{\mathrm{before}\ i}x_j)\) in a fixed cyclic representative. The literal half-wedge phase has linear part \(e_Q(g_W\sum_i\ell_i z_i)\) and a cubic character modulo \(p^7\), where \(e_m(v)=\exp(2\pi i v/m)\). Indeed the product of the two unrotated coordinates of \((0,7)\) is \(-98\), and the wedge in split coordinates is \((Y_i X_j-X_iY_j)/(2\sqrt2)\). The half-wedge of the scaled rails is therefore \((49/\sqrt2)x_ix_j\sinh(p^9\epsilon(z_i-z_j))\) in the convention used here. Summing its linear part gives the displayed \(\ell_i\), and its cubic part has modulus \(p^7\). The next term is beyond the original modulus. This cubic factor is retained throughout. The six chronological suffix nodes \((X_i,B_i)=(\sum_{j\ge i}x_j,\sum_{j\ge i}\ell_j)\), \(1\le i\le5\), and \((X_6,B_6)=(0,0)\) (census index 0 for the wrap outlier), are the coefficients of the five chronological gaps and their slack. Multiplicities count node positions, also when coordinates coincide.

A cyclic coefficient is an integer numerator over 720. For a full linear permutation with last descent at position \(d\), use the weight \(\sum_{r\ge d}(-1)^r720/r!\), taking \(d=0\) for the increasing permutation. The suffix after \(r\) must be increasing in the subset-permutation expansion. Sum over the six rotations to obtain the cyclic numerator. Each word has raw magnitude \((9/20)^6\). We enumerate with \(x_0=+1\); the opposite chronological raw signs contribute an additional factor of two, distinct from the original real trace factor of two. Hence full-sign absolute sums over normalized words use \(4|C_w|/720\), where \(C_w\) is the cyclic numerator. Global raw-sign reversal preserves the chronology, the exact-depth selection and the wedge.

All six nodes are collinear exactly when the cyclic raw signs alternate. A common line cannot be vertical, since any height occurs at most three times in the six-step closed sign walk. Its slope would make all \(\ell_i/x_i\) equal, and differences between consecutive cyclic ratios are, up to reversing the direction of subtraction, the sum of those two raw signs. If exactly five nodes are collinear, their line is unique: distinct lines containing five positions each would share at least four positions at their intersection. The two chronological marks bordering the outlier are the only exceptions to the common increment slope. In the cyclic word the other four marks cross one common edge of the closed sign walk. Each edge has even crossing multiplicity; consequently the remaining two crossings are the immediate inverse excursion to the adjacent outer edge. The two exceptional marks are opposite, and subtracting the common slope leaves residual linear phase \(\pm2g_Wg\), where \(g>0\) is their ordinary physical gap. For the wrap pair this is the ordinary span from first to last date.

The possible winding values have interval width at most \(wK/p^{18}\), where \(w=\max X_i-\min X_i\), including the slack. Indeed \(S_1\) is the sum of the signed suffix coefficients times the nonnegative chronological gaps. In particular \(|t|\le3K/p^{18}<p^3\). The five-collinear census for normalized chronological \(x_0=+1\) is as follows. There are 46 nonzero cyclic words in each row; the entries are sums of absolute cyclic numerators by winding width.

| Outlier position | Width 1 | Width 2 | Width 3 |
|---:|---:|---:|---:|
| 0 (wrap) | 840 | 2340 | 720 |
| 1 | 1020 | 3240 | 960 |
| 2 | 840 | 2580 | 1080 |
| 3 | 900 | 2520 | 960 |
| 4 | 840 | 2580 | 1080 |
| 5 | 1020 | 3240 | 960 |

There are 786 normalized words with at most four collinear nodes, and their total absolute numerator is 70020. The companion verifies these enumerations from the subset/permutation expansion and the actual suffix nodes.

## 3. Five collinear nodes: geometric sums on true chronological intervals

Orient the earlier exceptional sign positively and write its pair of dates as \(r,r+g\). Write the other two plus times \(a<b\) and the other minus times \(c'<d'\), without permuting their positions in the six-date chronology. Set
\[
A=a-b,\quad C=c'-d',\quad U=a+b-c'-d'=g+t p^{18},\quad
Y=(c'+d')/2,
\quad \alpha=(A+C)/2,\quad \eta=(A-C)/2,\quad
M=Y+U/4,\quad m=r+g/2.
\]
Thus \(c',d'=Y\pm C/2\), and \(a,b=Y+U/2\pm A/2\). Fix the class \(g_0\bmod2q\), the actual integer winding \(t\), and the shape coordinates, and vary \(g=g_0+2qj\) and \(U\) together. The original integrality conditions give exactly two parity patterns \(A-C\equiv U\pmod2\), with \(Y\equiv-C/2\pmod1\). Partition each shape progression into full \(q\)-point cells. Since \(A,C\in[-K,0]\), there are at most \((K/(2q)+2)^2\) cell pairs.

The even closure is \(g(m-M)\equiv\alpha\eta\pmod q\). For \(a_0=v_p(g)<16\) this requires \(\alpha\eta\in p^{a_0}\) and pins \(m-M\) modulo \(q_a=p^{16-a_0}\). If \(r=0\) because the exceptional pair contains the earliest time (including wrap), pin \(Y\) in each full \(q_a\)-point cell. Otherwise the earliest remaining time is \(c'=0\) or \(a=0\). Set \(Y=-C/2\) or \(Y=-(U+A)/2\), respectively, and pin the integer \(r\) in each full \(q_a\)-point cell. At a fixed shape point exactly one member of each full cell solves the congruence, and that member is unchanged as \(j\) varies. These statements use the divided modulus, not division by a nonunit modulo \(q\). In the grouped class \(g\equiv0\pmod q\), there is no pin: use \(q_a=1\) and keep all midpoint/start values. In all cases there are at most \(K/q_a+2\) cells.

For each fixed shape point and selected midpoint/start, all original inequalities, including the actual horizon \(K_A\), are affine in \(j\). The admissible indices are one true finite consecutive interval or empty. Its endpoints may vary with the shape point. The low phase and closure conditions are invariant along that interval. Taking its exact geometric sum before any absolute value gives
\[
\left|\sum_{j\ \mathrm{admissible}}e_{p^9}(\pm4g_W j)\right|
 \le2/|1-e_{p^9}(4g_W)|<33/20 .
\tag{2}
\]
The companion evaluates \(g_W\) by Hensel square-root lifting and the principal logarithm. The centered digit is \(99364283178239\) modulo \(327381934393961\); the chord lower bound \(4|u|_P/P\) proves (2). Both actual endpoints are included. No smoothing, common endpoint approximation or box replacement occurs.

## 4. Low residue counts for the true geometric sums

For \(a_0<16\), multiplying the actual cubic relation by \(g\) gives the necessary equation
\[
F=(\alpha^2-g^2/4)(\eta^2-g^2/4)\equiv tg/(3c)\pmod{p^{7+a_0}} .
\tag{3}
\]
Indeed translate \(M\) to zero and use \(U=g\) in the low expansion, which is legitimate by (1). The resulting cube sum is \(3g(\alpha^2+\eta^2)/4-3g^3/16-3g(m-M)^2\). Multiply by the actual \(g\) and use the even congruence for the square of \(g(m-M)\). This obtains the stated precision without dividing a low-modulus equation by a nonunit. The dyadic shape map to \((\alpha,\eta)\) is invertible modulo \(p\), so low counts are densities in the full shape cells. They are applied after (2), and require no signed cancellation.

**Unit gap.** A regular target in (3) has at most \(2p\) smooth seeds at \(p\) and \(2p^7\) lifts at \(p^7\). The exceptional target classes are 0 and \(g^4/16\). At zero there are \(4p-8\) smooth seeds and four corner disks. At \(g^4/16\) there are at most \(2p-1\) smooth seeds and one origin disk. On each corner the coordinate square maps give the exact product on \(p\mathbb Z/p^7\) in each variable. At the origin, with \(h=g^2/4\), the identity \(F-h^2=-h[\alpha^2+(\eta\sqrt{1-\alpha^2/h})^2]\) and the square root of \(-1\) modulo 41 give the same split product. A disk has at most \((6p-5)p^6\) points at a fixed target: the six finite valuations of the first factor contribute at most \((p-1)p^6\) each and the zero factor contributes at most \(p^6\). The singular counts are thus bounded by \((28p-28)p^6\) and \((8p-6)p^6\). Each exceptional winding class has at most \(T/p+1\) points when \(T=wK/p^{18}+2\). Use \(2q\) as an upper count of gap classes.

**Valuation one.** Both shapes cannot be nonunits: their midpoint would agree with the remaining four clocks modulo \(p\), contrary to exact depth. If \(\alpha=pz\) and \(\eta\) is a unit, then \(p\mid t\) and division by \(p^2\) reduces (3) to \((z^2-g_1^2/4)(\eta^2-p^2g_1^2/4)=\text{target}\) modulo \(p^6\), where \(g_1=g/p\). Every solution is smooth: use the derivative in \(z\) if it is a unit, otherwise the derivative in \(\eta\). At most two \(z\)'s occur per \(\eta\) modulo \(p\). The density is at most \(2/p^7\) per orientation and \(4/p^7\) together, with winding count \(T/p+1\).

**Higher valuations below sixteen.** The quadratic condition gives \(\alpha\eta\in p^{a_0}\), hence \(F\in p^{2a_0}\) and \(t\in p^{a_0}\). If both shape variables are nonunits, exact depth requires their valuations to sum to precisely \(a_0\); otherwise the midpoint again agrees modulo \(p\). In that primitive case \(v_p(F)=2a_0\). At \(a_0=2\), a singly nonunit orientation reduces after division by \(p^4\) to a smooth equation modulo \(p^5\), with density at most \(2/p^7\). The doubly nonunit primitive case has both valuations one; after division by \(p^4\) its unit shape variables likewise solve a smooth equation modulo \(p^5\) and have density at most \(2/p^7\). Total density is at most \(6/p^7\), with winding count \(wK/p^{20}+2\). For \(3\le a_0\le6\), one has \(t=0\) and the doubly nonunit primitive case is impossible, since \(2a_0<a_0+7\). With the other shape a unit, division leaves two simple roots modulo \(p^{7-a_0}\) for the normalized nonunit shape, giving density at most \(4/p^7\) including both orientations. For \(7\le a_0\le15\), still \(t=0\), and only the necessary condition \(\alpha\eta\in p^{a_0}\) is charged, of density at most \((a_0+1)p^{-a_0}\). The exact count of gap classes for \(1\le a_0<16\) is \(2q(p-1)/p^{a_0+1}\).

**Grouped large valuations.** If \(g\equiv0\pmod q\) then \(\alpha\eta\equiv0\pmod q\) and the cube sum before division by \(g\) vanishes modulo \(p^7\), so \(t=0\). There are two gap classes; retain all midpoint choices, with density at most \(17/p^{16}\). No finer valuation restriction is imposed inside this geometric interval.

Multiply the shape/master cell counts, the two parity choices, the preceding low counts, (2), and the full physical normalization in Section 2. The companion uses \(k/p^8\) in place of \(K\) for these upper counts. Its asserted upper bounds, including both sign orientations, are \(2.424\cdot10^{-13}\), \(8.380\cdot10^{-15}\), and \(5.644\cdot10^{-16}\) for unit, valuation-one, and higher valuations. The exact rational total is less than \(2.514\cdot10^{-13}\).

## 5. At most four collinear nodes: weighted primitive-cone completion

Complete the strict chronology indicator on \((\mathbb Z/Q)^5\). Solve one unanchored clock with sign \(\pm1\) in the odd congruence. Its unique solution is the linear solution plus \(p^{18}\) times a function of the free residues modulo \(p^7\). This follows because the coefficient of the clock in the original linear equation is a unit, and in the low correction one may substitute the linear solution itself. The quadratic condition is unchanged modulo \(q\). Thus the completed operator on four free variables consists of a primitive nondegenerate quadratic cone over \(\mathbb Z/q\), four high multiplicities \(p^{36}\), and a multiplier \(b\) modulo \(p^7\), of absolute value one. The multiplier includes the original cubic character and the correction in substituting the dependent clock into the full linear Fourier phase. It may depend on the Fourier frequency; the bounds below are pointwise in that frequency. Completion imposes equivalence to the original closure only on the support of the actual chronology indicator.

Nondegeneracy follows by restricting the signed diagonal form to the linear closure hyperplane: the orthogonal complement is the all-ones vector in the five relative variables, of norm \(-x_0\), which is a unit. The restricted rank-four form has square determinant class. For its primitive Fourier transform \(S(\eta)\), put \(s'=\min(16,v_p(\eta))\), with vector valuation. Additive orthogonality and four Gauss sums give
\[
|S(\eta)|\le2p^{32+s'},\qquad S(\eta)=0
\quad\text{unless}\quad Q^\vee(\eta)\equiv0\pmod{p^{15}},
\tag{4}
\]
where \(Q^\vee\) is the corresponding dual quadratic form. For completeness, on the full cone group the additive multiplier by valuation \(j<16\). The Gauss groups vanish unless \(p^j\mid\eta\); after division by \(p^j\), completion yields a scalar times the Ramanujan sum at modulus \(p^{16-j}\), evaluated at the dual form of \(\eta/p^j\). The four unit Gaussian scalar factors are independent of the reduced unit (their product has even quadratic-character exponent). This gives the full-cone support condition in (4). The nonprimitive part is \(p^4\) times the full transform at exponent 14 and frequency \(\eta/p\), conditional on \(p\mid\eta\), and its Ramanujan support requires valuation at least 15 for the original dual expression as well. In both computations the zero-multiplier terms satisfy the same condition. Summing the Gaussian magnitudes in their valuation groups bounds the full cone by \(\frac p{p-1}p^{32+s'}\), and the subtracted part by one factor \(p\) less. Their sum is bounded by the right side of (4), including at zero.

Extracting the four free high multiplicities forces restriction of the physical frequency to the closure hyperplane to be divisible by \(p^9\). Let \(\eta\) denote its quotient. Expanding \(b\) in normalized low Fourier modes replaces \(S(\eta)\) by a weighted sum of \(S(\eta+p^9z)\), \(z\bmod p^7\), with multiplier coefficient \(\ell^2\) mass one. At original \(s=v_p(\eta)<9\), the shifts preserve \(s\). When \(s\le5\), (4) imposes one primitive affine restriction modulo \(p^{6-s}\) on \(z\), since the second-order term in the dual quadratic expansion vanishes modulo \(p^{15}\) and its normalized first derivative is primitive. Cauchy–Schwarz bounds the weighted transform by
\[
2p^{46+s-(6-s)_+/2}.
\tag{5}
\]
For original \(\eta\in p^9\), take the \(\ell^2\) estimate on the full subgroup before further valuation decomposition:
\[
\left(\sum_{z\bmod p^7}|S(p^9z)|^2\right)^{1/2}<3p^{55}.
\tag{6}
\]
At valuation \(j\) in \(z\), (4) gives \(2p^{41+j}\), and there are at most \(p^{4(7-j)}\) vectors. Thus the squared sum is bounded by \(4p^{110}\sum_{j=0}^7p^{-2j}\). In (6) only original congruence modulo \(p^{18}\) may be imposed on the physical frequencies: the shifted high valuations cannot be fed back into a stronger original congruence.

## 6. The actual simplex and two forced harmonic differences

Subtract one from each strict positive gap and introduce a slack for the actual upper bound \(K_A\). The Fourier sum is the complete homogeneous polynomial of degree \(K_A-5\) in six unit nodes. Its normalized absolute value is bounded by
\[
e\sum_{i_*}\prod_{i\ne i_*}w(h_i-h_{i_*}),\qquad
w(u)=\frac{1}{Q\max((K+5)^{-1},|1-e_Q(u)|-(K+5)^{-1})}.
\tag{7}
\]
Here \(h_i\) are the suffix Fourier frequencies, including the zero slack. For (7), write the polynomial as the contour integral of \(\zeta^{K_A}/\prod_i(\zeta-z_i)\) divided by \(2\pi i\), and use the outer boundary of the union of radius \(1/(K+5)\) disks centered at the unit nodes \(z_i\). The numerator is at most \(e\). On an arc centered at a node its own denominator cancels against the arc-length radius. Each other factor is at least the radius and at least the center-to-center chord minus that radius. The total arc length for any center is at most one circumference, including coincident centers. An empty simplex contributes zero. This proves (7) for the actual chronological window.

Put \(\mu=(K+5)/Q<1/32000000\). The full weight sum is less than 36. For example, on centered \(1/\mu\le |u|\le Q/4\) use \(a=28/5<4\sqrt2\) and
\[
\frac{1}{a|u|-1/\mu}
 \le\frac{1}{a|u|}+\frac{1}{\mu a(a-1)|u|^2}.
\]
Reciprocal summation bounds this segment by \(2(1+\log(K+5))/a+4/[a(a-1)]\). The small segment costs at most \(2+3\mu\) and the segment above \(Q/4\) at most \(4/3\), by the elementary chord lower bound \(4|u|/Q\). The exact scale guard \(K+5<2^{110}\) and \(\log 2<0.7\) give \(\log(K+5)<77\), which suffices. For a progression of spacing \(P_0\ge p^9\), all but its nearest point cost at most \(42/P_0\): remaining centered distances on each side are at least \((j-1/2)P_0\), and \(w(u)\le1/(3|u|)\) applies there. The bound follows from \((2/3)(2+\log(Q/P_0+2))<42\), since \(Q/P_0\le p^{16}\). An ordinary progression costs at most \(\mu+42/P_0\).

On the original frequency shell in (5), the physical clock-frequency congruence after restriction to the closure hyperplane reads \(h_i^{\mathrm{clock}}+g_W\ell_i\equiv\Lambda x_i\pmod{P_0}\), with \(P_0=p^{9+s}\). This statement also holds at the anchor if its clock frequency is defined by the zero total sum. For (6) use only \(P_0=p^{18}\). At a pole in (7) the resulting progression centers are \(\Lambda(X_i-X_*)-g_W(B_i-B_*)\). For any four of the other five differences, the four nodes and the pole are not collinear in the present class. A nonzero integer determinant
\[
D=(X_j-X_*)(B_l-B_*)-(X_l-X_*)(B_j-B_*)
\]
eliminates \(\Lambda\). Its centered residue \(|g_WD|_{P_0}\) divided by \(|X_j-X_*|+|X_l-X_*|\) bounds the maximum of the two centered differences below. The companion enumerates the maximum such obstruction in every four-subset and the worst case over positions and words. It gives \(\delta(P_0)>1/100\), so at least two of the five differences exceed or equal \(\delta(P_0)P_0\). The directed integers \(42+\lceil1/(3\delta(P_0))\rceil\) for \(P_0=p^9,\ldots,p^{18}\) are
\[
46,\ 46,\ 46,\ 50,\ 47,\ 49,\ 47,\ 48,\ 73,\ 54.
\]
At each of the two forced progressions the nearest-point chord bound is legitimate since \(\mu p^9>1000\). Charge that integer over \(P_0\) instead of the ordinary progression bound.

There are at least three true differences with nonzero unit height coefficient, since a height occurs at most three times and a nonzero height difference has absolute value at most three. After choosing the two forced indices, at least one such coefficient remains. Use its full frequency as an injective parameter for \(\Lambda\bmod P_0\), with unrestricted summed weight at most 36. The five pole differences are genuine independent lattice coordinates before the scalar congruence: passage to suffix coordinates and reanchoring at the pole are unimodular. Therefore the two forced progression costs, two ordinary progression costs and the one unrestricted weight are jointly valid; ten choices of forced pair suffice. This argument uses the actual simplex throughout.

Finally multiply (5) or (6) by \(p^{36}\), the two forced factors, the two ordinary factors, 36, ten, \(6e<408/25\), and \(k\cdot5(9/20)^6\beta^6\cdot4\cdot70020/720\). Sum the nine low shells and one high subgroup. The arithmetic uses \(1/\sqrt{41}<5/32\) for odd half exponents and yields an upper less than \(5.791\cdot10^{-14}\). The exact rational sum of the two disjoint sectors is below \(3.0931\cdot10^{-13}\). Thus the estimate uses all true physical windows in this sector and does not infer a sign of the unrestricted sixth coefficient.
