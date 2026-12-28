# Actual arbitrary-date toral network cancellation, including all distinct primitive geometric orbits

**Registry:** BGS-TRACE-1899. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Fifth-wave native signed theorem.** The previous independently clocked marked-network estimate can be extended in two substantive directions: all endpoint time shifts may be chosen independently, including shifts of order the whole orbit or larger; and in the paired sparse incidence networks one may now impose that **all genuine primitive geometric orbits are different**, with the same power of N. In particular the previously open raw geometric-orbit subtraction in these selected sectors is controlled. This is not a statement about the general unmarked complement or the canonical pair scalar.

## 1. Native inputs and exact finite constraint calculus

Use the literal map at odd tower dimension \(N=41^n\), \(\tau=10^{-80}\), with the exact native W6 root arrays \(b_m\) in the invariant-character convention. Set \(L=S^{-1}\), \(H=\log(3+2\sqrt2)\), \(G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\), \(D_m=|G_m|=e^{Hm}+e^{-Hm}-2\le e^{Hm}\), \(\kappa=3\cdot10^{10}\tau<H/2\). For any fixed macroscopic band \(0<a_0<b_0\le5\) and \(a_0N\le m\le b_0N\), use the same actual full-root and primitive-root bounds as the preceding equal-sum and two-basis theorems:
\[
 \sup_{\chi\in\widehat G_m}|\widehat f_m(\chi)|\le N+C,\qquad
 \sum_{G_m}|f_m|^2\le C,\qquad
 |f_m(x)|\le C e^{-(H-\kappa)m/2}. \tag{1}
\]
Here \(f_m=b_m\) or its conjugate, possibly restricted to roots of **least period m** and set zero elsewhere. The physical trace signs are independent of any signs in the constraint coefficients. The full-root all-character cap is N; the additive C permits removing imprimitive roots by their absolute pressure bound. These are maintained inputs cited exactly in the preceding raw equal-sum theorem §1 (TRACE625, TRACE1249, TRACE1208/1312, TRACE1132). No new phase or spectral ensemble is used.

For each choice of independently selected positive periods \(\mathbf m=(m_1,\ldots,m_s)\), put \(M=\operatorname{lcm}_jm_j\), \(G=G_M\), and view each \(G_{m_j}\) inside G. Let \(C=(C_{ij})\) now be a matrix of integer toral endomorphisms commuting with L (e.g. integral Laurent polynomials in L), with r rows and s columns. Thus each block preserves every \(G_m\). The blocks, the affine offsets \(\eta\in G^r\), and the physical trace signs may all depend on the clock tuple and on N. The score is
\[
 A_{\mathbf m}=\sum_{\substack{x_j\in G_{m_j}\\ Cx=\eta}}\prod_j f_{m_j}(x_j). \tag{2}
\]
No dates or constraints in this formula are chosen *after* observing a root tuple.

For a set B of r columns, let \(I_B\) be the index of the image of the dual restriction map
\[
 \widehat G^r\longrightarrow \prod_{j\in B}\widehat G_{m_j},\qquad
 \gamma\longmapsto ((C_B^*\gamma)_j|_{G_{m_j}})_{j\in B}. \tag{3}
\]
A uniform input maps to uniform probability on its image. If the \(2r\times2r\) integer block matrix \(C_B\) is nondegenerate,
\[
  I_B\le [\widehat G^r:C_B^*\widehat G^r]
      =|\ker(C_B:G^r\to G^r)|\le |\det C_B|. \tag{4}
\]
The first inequality follows from the onto coordinatewise character restriction (all fibres equal); the finite-group kernel and cokernel sizes agree, and the last bound follows from the torus kernel cardinality of a nondegenerate integer matrix. In particular an integer unimodular block basis has index one: its integer inverse also commutes with the diagonal L-action and preserves \(G^r\).

If there are two disjoint r-column bases B1,B2 with nondegenerate block matrices, normalized finite dual Fourier inversion and Cauchy--Schwarz give, for arbitrary amplitudes on the carriers,
\[
 |A_{\mathbf m}|\le
 \sqrt{I_{B1}I_{B2}}\prod_{j\in B1\cup B2}\|f_{m_j}\|_{\ell^2}
                   \prod_{j\notin B1\cup B2}\|\widehat f_{m_j}\|_\infty . \tag{5}
\]
Indeed, use the probability-normalized dual of \(G^r\). The offset contributes a modulus-one factor. For either basis the expectation of the squared product of its transform factors is at most its image index times the product of their individual squared counting \(\ell^2\) norms, by positivity, full-product Plancherel and (3). Cauchy between the two basis products and sup on all other factors proves (5). In particular there is no lcm size factor. Put \(J_{\mathbf m}=\sqrt{I_{B1}I_{B2}}\), minimizing over available disjoint bases if desired.

**Stability under arbitrarily many additional exact constraints.** Formula (5) remains valid if any further affine homomorphism equalities \(T(x)=\zeta\) into any finite abelian carrier are included in (2). Fourier-invert their deltas too, and condition on their dual characters. The resulting original root transforms are evaluated at a translate of the respective characters in (3) (the translates are arbitrary, possibly different for every slot). Uniform image probability is merely translated, so the same positive index bound and Plancherel estimates apply. This argument needs no assumption of independence between the two bases or between the added constraints, no bound on the number of added constraints, and no small-index property for their maps. It applies also to the restrictions of amplitudes below.

## 2. Clock isolation with commuting endomorphisms

Assume every column has some nondegenerate coefficient \(D_j=C_{ij}\), and write \(K_{\mathbf m}=\max_j|\det D_j|\), using the best such row per column. For fixed r,s with \(s\ge2r\ge2\), choose
\[
  \delta=\frac{a_0(H-\kappa)}{4H(s-1)} .
\]
Link slots u,v whenever \(\gcd(m_u,m_v)\ge\delta N\). If slot j is isolated, use its chosen row of (2) and apply \(B_j=\prod_{u\ne j}(L^{m_u}-I)\). All other terms are killed by commutation, even if a coefficient involves arbitrarily large positive or negative time shifts. Thus \(D_j B_j x_j=B_j\eta_i\) is fixed. Exactly as in the previous raw equal-sum theorem, the integer polynomial Euclidean identities
\[
 t^{\gcd(m_u,m_j)}-1=P_{ju}(t)(t^{m_j}-1)+Q_{ju}(t)(t^{m_u}-1)
\]
show on \(G_{m_j}\) that
\[
 D_j B'_j x_j=\Big(\prod_{u\ne j}Q_{ju}(L)\Big)D_jB_jx_j,\qquad
 B'_j=\prod_{u\ne j}(L^{\gcd(m_u,m_j)}-I).
\]
Every contributing x_j belongs to one fixed affine fibre of the nondegenerate toral map \(D_jB'_j\), of cardinality at most
\[
  |\det D_j|\prod_{u\ne j}D_{\gcd(m_u,m_j)}
  \le |\det D_j|e^{H(s-1)\delta N}. \tag{6}
\]
Restrict f_j to this fibre without changing the score. Its counting \(\ell^1\) mass, hence also its counting \(\ell^2\) norm and transform sup, is at most \(C K_{\mathbf m}e^{-a_0(H-\kappa)N/4}\). Formula (5) then gives
\[
 |A_{\mathbf m}|\le C_s N^{s-2r}J_{\mathbf m}
       \min\{1,K_{\mathbf m}e^{-c_0N}\},\qquad c_0=a_0(H-\kappa)/4, \tag{7}
\]
on isolated tuples; the factor min follows by taking also the unconditional two-basis estimate. No new basis avoiding the isolated slot is needed.

If there is no isolated slot, the gcd graph has at most \(\lfloor s/2\rfloor\) components. Each edge determines a rational period ratio with numerator and denominator at most \(b_0/\delta\). Enumerate the finite set of labeled graphs and spanning forests, choose these finitely many edge ratios, and choose one root clock per component in O(N) ways. Thus the locked set \(\mathcal L_N\) of all such tuples has size \(O_s(N^{\lfloor s/2\rfloor})\), regardless of the coefficient choice.

Consequently the uniform **weighted block-index bound** is
\[
 \begin{split}
 N^{-s}\sum_{\mathbf m}|A_{\mathbf m}|\le C_s\bigg(&
       N^{-2r}\sum_{\mathbf m\in\mathcal L_N}J_{\mathbf m}\\
       &+N^{-2r}\sum_{\mathbf m\notin\mathcal L_N}
                        J_{\mathbf m}\min\{1,K_{\mathbf m}e^{-c_0N}\}\bigg).
 \end{split} \tag{8}
\]
Constants depend on the fixed band/order and the uniform native constants, not on the time shifts or matrix entries. In particular if \(J=1\) and \(K=1\), (8) is
\[
 O(N^{\lfloor s/2\rfloor-2r})+O(N^{s-2r}e^{-c_0N}). \tag{9}
\]
The generalization to nondegenerate commuting polynomial-block coefficients with \(\log K=o(N)\) and \(\sup\log J=o(N)\) retains exponential deletion of the isolated sector, and retains full deletion if \(\sum_{\mathcal L_N}J=o(N^{2r})\). For example it suffices that \(J=O(N^\gamma)\) with \(\gamma<2r-\lfloor s/2\rfloor\). The coefficient and basis determinants play different roles: arbitrary \(\exp(o(N))\) row-coefficient determinants are harmless with index-one bases, but arbitrary \(\exp(o(N))\) basis determinants alone do **not** make the polynomial locked bound in (8) tend to zero. This last assertion concerns the bound, not a purported counterexample in the physical family. The actual relevant indices in (3) can be much smaller than the full determinants.

## 3. Arbitrarily time-dated paired incidence graphs

Take any fixed loopless connected multigraph on v vertices and e unoriented edges. Orient each edge arbitrarily. Make two signed copies of **every** edge; their usual incidence signs are opposite, and each copy is one slot. Remove one vertex row, leaving \(r=v-1\), \(s=2e\). At every retained endpoint independently replace its nonzero sign by \(\pm L^{t_{ij}}\), preserving that sign, with **any integer dates** \(t_{ij}\), including negative dates and dates depending on N and all clocks. Each coefficient of a nonzero column is unimodular. Take both copies separately of any spanning tree to get two disjoint block bases. Indeed, expand a tree basis by successively removing a non-root leaf row: its unique incident edge column has invertible block \(\pm L^t\); solving that row and then the smaller tree is an integer inverse commuting with diagonal L. Thus each block determinant is \(\pm1\), independent of how all endpoint dates differ. This gives (9) with exponent \(e-2(v-1)\). In particular every tree (even bridges) and every single cycle with \(v\ge3\) have deletion at raw factorial normalization. The same proof works if singleton copies of parallel edges are matched into positive/negative pairs arbitrarily; their endpoint dates need not match.

For any finite added family of affine homomorphism equations, the same bound follows from (5)--(8). The analogous forest version, in which vertices and edges need not form a connected graph and one row per component is omitted, has exponent \(e-2(v-c)\) with c components (including isolated vertices). If more rows are already present, view the others as additional affine equations. In particular isolated vertices with no slots impose at most offset conditions.

## 4. Primitive geometric-orbit exclusion at raw scale (new)

Here require every slot to use the **primitive least-period** W6 amplitude (or its conjugate), not the all-root amplitude. For any of the paired arbitrary-date incidence networks of §3, arbitrary offsets, and arbitrary further affine homomorphism constraints as above, let \(A^{\rm dist}_{\mathbf m}\) be (2) with the additional condition that all slots x_j lie in mutually different geometric L-orbits. Then the same raw estimate holds:
\[
  \boxed{
      N^{-2e}\sum_{\mathbf m}|A^{\rm dist}_{\mathbf m}|
         \le C\big(N^{e-2(v-1)}+e^{-cN}\big).
      } \tag{10}
\]
In particular this deletes the all-distinct primitive signed sector of every sparse graph \(e<2(v-1)\), including trees and cycles. It also deletes any one specified set of geometric-orbit equalities inside such a network, or any finite Boolean selection of equalities between slots, with the same power bound. This is the actual raw, not probability-normalized, orbit subtraction.

**Exact fusion of all independent reroot lags.** Apply finite inclusion--exclusion to the events that any fixed pair of slots lies in the same primitive geometric orbit. An intersection of chosen events is equivalently a partition of the remaining slot labels into groups with all members of each group in one orbit; different groups need not be distinct. The same partition description handles any conjunction of same-orbit equalities. Within a group B of size k every period must be the same, say m (least periods agree). Choose a representative. Every other slot has a **unique** reroot lag \(t_j\in\{0,\ldots,m-1\}\) relative to it, by primitivity, and we take representative lag 0. For a fixed lag choice replace the group by a single variable x and amplitude
\[
       g_B(x)=\prod_{j\in B}f_{m_j}(L^{t_j}x),
       \qquad \widetilde C_{iB}=\sum_{j\in B} C_{ij}L^{t_j}. \tag{11}
\]
Summing over every allowed lag choice is exact, with no counting of a primitive tuple twice in a fixed partition. Products retain their actual phases; no cyclic invariance of the amplitudes is needed. The additional equations likewise substitute the fusion variables, yielding again homomorphism constraints. For k=1 retain (1). For k\(\ge2\), (1), Cauchy and the permutation property of \(L^{t_j}\) on \(G_m\) imply
\[
 \|g_B\|_1\le C_k e^{-(k-2)(H-\kappa)m/2},\qquad
 \|g_B\|_2\le C_k e^{-(k-1)(H-\kappa)m/2}. \tag{12}
\]
For the second inequality bound k-1 factors pointwise and use the counting L² norm of one. If any fused group has k\(\ge3\), Fourier-invert all affine constraints and bound every transform by its sup: that group's L¹ mass is exponentially small, and all other transform suprema are at most \(N+C\) (singletons) or bounded (fused groups). There are at most polynomially many clocks and lag choices at fixed s, so such groups cost \(O(e^{-cN})\) after normalization.

It remains to consider singleton and doublet groups only. For each doublet the combined coefficient at any row is zero, one monomial \(\pm L^a\), or two monomials \(\epsilon L^a+\epsilon' L^b\). Suppose at least one combined coefficient is not the zero map on \(G_m\). Its toral-group endomorphism \(D:G_m\to G_m\) has kernel size at most
\[
                         |\ker D|\le 4e^{Hm/2} \tag{13}
\]
for all sufficiently large m, uniformly in both dates. To see this, one monomial is invertible. For two monomials factor the invertible power and sign, reducing to \(1\pm L^d\) with \(0\le d<m\) since \(L^m=I\) on \(G_m\). For the minus sign and \(d\ne0\), the kernel is exactly \(G_{\gcd(m,d)}\) within \(G_m\), by the integer polynomial identity or the periodicity gcd, and \(\gcd(m,d)\le m/2\). For the plus sign the kernel is contained in \(G_{\gcd(m,2d)}\) if \(2d\not\equiv0\pmod m\). Otherwise either \(d=0\) (kernel of 2 on \(\mathbb T^2\) has size 4) or \(m\) is even and \(d=m/2\) (the full toral kernel size is \(e^{Hm/2}+e^{-Hm/2}+2\le4 e^{Hm/2}\)). This exhausts the possibilities. Since \(D_m/e^{Hm/2}\to\infty\), the only two-monomial zero map on \(G_m\) at large m is opposite signs with dates congruent modulo m.

In the Fourier inversion of the fused score, fix every dual character except that chosen original incidence row. Its resulting character on the doublet's carrier is uniform on a translate of the image of \(D^*\) on \(\widehat G_m\), which has index \(|\ker D|\). (First restrict the uniform \(\widehat G\) character to \(\widehat G_m\), which is onto.) By Cauchy and full Plancherel, this single factor's average absolute transform is at most
\[
 \sqrt{|\ker D|}\,\|g_B\|_2
       \le C e^{Hm/4-(H-\kappa)m/2}
       = C e^{-(H/4-\kappa/2)m}. \tag{14}
\]
Take sup on all other factors exactly as above, even if they depend on the chosen character. Extra constraint dual variables are kept fixed during this averaging. All clock and lag sums over these terms are polynomial in N and hence again cost \(O(e^{-cN})\). The positivity of the exponent in (14) uses the **literal** small \(\kappa<H/2\), not an asymptotic retuning.

**The exceptional zero-column doublets.** The only contributions left are partitions with q doublets, every doublet having combined column identically zero on its own \(G_m\). For large m, (13) and its proof show the two original columns must have exactly the same nonzero row support, opposite signs in every supported row, and dates matched modulo m after fusion. Because the graph is loopless and at most one vertex row was omitted, equal nonzero row supports imply the same unordered endpoint pair (for support size one the missing endpoint is the omitted vertex). Opposite signs follow even on one-row support. For a fixed pair and clock m, any one supported row determines the fusion lag **uniquely modulo m**; the other row, if present, only tests its consistency. Thus this exceptional doublet makes no lag multiplicity cost. The original columns in each unordered edge class came in equally many opposite orientations. Removing these q disjoint opposite-incidence doublets leaves \(\ell=2(e-q)\) singleton columns, still with balanced orientations within each parallel-edge class. Pair them arbitrarily into a residual multigraph of \(e'=e-q\) edges, on the same v vertices, with arbitrary endpoint dates; there is no need to identify the original pairing. This residual graph is obtained from the original graph by reducing parallel multiplicities by in total q edges. If it has c components, including isolated vertices, then \(c-1\le q\). Put \(r'=v-c\).

The doublets now disappear from every original incidence row, including when their zero coefficient is only as a map on their actual period carrier, so the original equations involve singleton variables alone. In Fourier inversion of any extra constraints their transforms have sup at most \(C\) by (12), also when extra constraint characters depend on these doublets. Choose forest rows by omitting one vertex per residual component (in the component containing the originally deleted row, keep that row omitted); all these rows are among the original retained rows. Form two disjoint twisted spanning-forest bases for the singleton columns. Apply (8)--(9) to the singleton constraints, conditioning on the extra characters and treating any remaining original rows as extra exact equations. Their coefficient shifts and offsets can depend on all doublet clocks and lags without altering the uniform estimate. If \(\ell>0\), every singleton column has at least one retained nondegenerate forest-row coefficient; the isolated-period argument therefore applies to the singleton clock graph, **without** using the doublet periods. If \(\ell=0\), simply use the bounded doublet transforms and absolute probability-normalized Fourier inversion; the empty singleton normalized score is bounded by 1. Thus the normalized sum over singleton clocks is at most \(C(N^{e'-2r'}+N^{\ell-2r'}e^{-cN})\) (with the empty case interpreted as 1).

There are O(\(N^q\)) possible independent common doublet clocks, since all periods in each doublet agree, and at most one allowed exceptional lag per doublet for each choice of all clocks. Normalizing the original sum by \(N^{-2e}=N^{-\ell-2q}\) yields
\[
     O(N^{-q+e'-2r'})+O(e^{-c'N})
       = O(N^{e-2(v-1)+2(c-1-q)})+O(e^{-c'N})
       \ \,\le O(N^{e-2(v-1)})+O(e^{-c'N}). \tag{15}
\]
A single normalized doublet factor in this calculation costs the bounded actual quadratic energy, not the unnormalized positive half-density pressure. Importantly, the exponential smallness of noncancelled doublet columns handled *all* the other independent lags, while the exceptional lag set is a singleton (or empty) per doublet. All estimates are uniform over the finitely many partitions, and inclusion--exclusion gives (10), and the stated fixed Boolean variants. This argument uses true primitive groups; applying it without primitivity would falsely turn many lag representations of one shorter-period root into distinct fusion tuples.

## 5. Exact marked unions, physical use and scope

The estimates are uniform over every determination of endpoint dates, affine offsets and extra equations from the clock tuple (including independently rerooted arguments at different endpoints of the same column). They also give constructive bounds for finite collections of such marked sectors. For disjoint alternatives, e.g. distinct affine offset vectors for a fixed equation matrix, the bound is multiplied by the number of alternatives. For a weighted *sum* of marked indicators, it is multiplied by the uniform sum of absolute coefficients; in particular a probability-normalized average over arbitrarily many time marks has no cardinality loss. Such an average is a genuine bounded fractional selector on root tuples. For the actual **once-counted existential union** of K alternatives, even if not disjoint, use inclusion--exclusion. Each intersection is one qualified incidence system with the rest added as affine equations, so §1 (also §4 when required) proves the same estimate per intersection. The cost is at most \(2^K-1\), or the actual sum of coefficients of a smaller exact intersection representation. For a raw decay exponent \(\alpha=2(v-1)-e>0\), this still deletes a union with \(2^K=o(N^\alpha)\), whereas disjoint unions can allow \(K=o(N^\alpha)\). No unjustified estimate of an arbitrary union by a sum of signed scores is made. The all-lag orbit-identification union in §4 is special: uniqueness of primitive pair lags and (12)--(15) give the full power bound for the actual once-counted equality/exclusion, with no exponential-in-N inclusion--exclusion over dates.

In structural coordinates the actual periodic points are indexed by \(G_m\), with nonlinear dynamics conjugate to L; a dated slot is its actual orbit position at the specified time pulled back to the bare torus. Thus balances of dated structural positions, including independently shifted incoming/outgoing positions at each retained vertex, are precisely these finite marked constraints in the actual W6 trace products. Equation (10) permits them to be combined with the physically important selection of different primitive geometric orbits. This is an exact algebraic structural-coordinate condition, **not** an identification of all nonlinear physical close encounters, reconnections or near-balance apertures with an exact affine network. As in the previous signed factorial bridge, the order \(s=2e\) singleton-partition product has normalization \(N^{-s}\) and bounded Fourier testing on the compact macroscopic band. Its time-sum-zero hyperplane can be imposed after the per-clock absolute score estimate, so (9)--(10) apply to the actual normalized marked sector of that product without any extra ensemble. No assertion is made for arbitrary dense networks, the full unmarked pair scalar, or the complementary unconstrained higher-order interference. The result strengthens the raw geometric-orbit scope of the previous fixed-coefficient two-basis theorem and its equal-sum special case; it is not merely a conditional phase law.

All ingredients other than the maintained native bounds (1), exact W6 placement and structural labeling are derived above. The finite-group arguments use the same normalized Fourier convention and torus integer-kernel facts as the preceding equal-sum and raw two-basis proofs; there are no new external analytic dependencies.
