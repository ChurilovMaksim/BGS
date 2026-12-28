# Raw all-clock signed cancellation on general two-basis toral constraint networks

**Companion to BGS-TRACE-1897.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Companion to the actual equal-sum all-clock theorem and the finite-abelian network estimate. This extends the direct raw cancellation from the two-slot common-sum star to a family of fixed integer constraint matrices, including trees and sparse Kirchhoff graphs, with bridges permitted. It is an actual marked factorial-trace sector deletion, not a phase-annealed estimate.

Fix a nonzero integer matrix \(C\in\mathbb Z^{r\times s}\). Assume every column is nonzero, and there exist two disjoint unimodular \(r\)-column minors. In particular \(s\ge 2r\); the minors need not avoid any specified column. Retain the literal native map and any fixed positive compact macroscopic band \(a_0N\le m_j\le b_0N\), \(b_0\le5\). For each tuple of independently chosen positive integer clocks \(\mathbf m\), set \(M=\operatorname{lcm}_jm_j\), \(G=G_M\). Let \(f_j\) be the actual full or primitive-root W6 amplitude at period \(m_j\), or its conjugate, supported on \(G_{m_j}\subset G\). The choice of signs and primitive restrictions may vary with the clock tuple. Let \(\eta(\mathbf m,N)\in G^r\) be one arbitrary affine offset per tuple, and put
\[
 A_{\mathbf m,\eta}=\sum_{\substack{x_j\in G_{m_j}\\ Cx=\eta}}\prod_{j=1}^s f_j(x_j).
\]
Using the same actual caps, diagonal energy, and pressure modulus upper bound as the equal-sum theorem, the following holds:
\[
 \boxed{
 N^{-s}\sum_{\mathbf m}|A_{\mathbf m,\eta}|
 \le C_{C,a_0,b_0}\left(
   N^{\lfloor s/2\rfloor-2r}
   +N^{s-2r}e^{-cN}\right).
 }\tag{1}
\]
Consequently, whenever \(\lfloor s/2\rfloor<2r\), the actual normalized marked contribution vanishes, even after the absolute value of each exactly summed root sector and without using the physical sum-zero clock relation. This applies to bounded Fourier tests of the singleton trace product at the corresponding order \(s\). No power improvement on the full unmarked factorial sum, or on arbitrary distinct-geometric-orbit subtractions inside this selected sector, is asserted.

**Two-basis bound on heterogeneous carriers.** Fourier inversion over the normalized dual of \(G^r\) gives the product of the extended transforms at characters \((C^T\gamma)_j\), with a modulus-one offset multiplier. Each unimodular minor induces an automorphism of that dual product, so its factors are independent uniform characters on \(G\); each restricts uniformly to its designated subgroup \(G_{m_j}\). Plancherel and Cauchy between the two basis products give the raw estimate of the finite-abelian network theorem without requiring equal periods. There is no LCM determinant factor. Bound all \(s-2r\) remaining transform factors by \(O(N)\) to obtain \(|A_{\mathbf m,\eta}|\le C N^{s-2r}\) on every clock tuple.

**Clock isolation for an arbitrary nonzero column.** Let \(H\) and \(\kappa\) be the actual bare entropy and modulus constant as in the equal-sum theorem, and take \(\delta=a_0(H-\kappa)/(4H(s-1))\). Link slots whose period gcd is at least \(\delta N\). If slot \(j\) has no link, choose a row with \(c=C_{ij}\ne0\). Its exact affine equation reads \(c x_j=\eta_i-\sum_{u\ne j}C_{iu}x_u\). The commuting toral endomorphism \(B_j=\prod_{u\ne j}(L^{m_u}-I)\) kills every other root. Hence \(c B_j x_j=B_j\eta_i\) is fixed. On \(x_j\in G_{m_j}\) replace each factor in \(B_j\) by its gcd factor using exactly the integer polynomial Euclidean identity of the equal-sum theorem:
\[
 B'_j x_j=\Big(\prod_{u\ne j} Q_{ju}(L)\Big)B_jx_j,\qquad
 B'_j=\prod_{u\ne j}(L^{\gcd(m_u,m_j)}-I).
\]
It follows that \(c B'_j x_j\) is fixed, so the possible labels lie in one coset of the kernel of \(c B'_j\) (or the set is empty). The endomorphism is nondegenerate, and the number of labels in that fibre is bounded by
\[
 |\det(c B'_j)|=|c|^2\prod_{u\ne j}D_{\gcd(m_u,m_j)}
 \le |c|^2 e^{H(s-1)\delta N}.
\]
Restrict the actual \(f_j\) to this single fibre; the signed root score is unchanged. Its absolute \(L^1\) mass, hence both its root counting \(L^2\) norm and every transform in supremum norm, is at most \(C e^{-a_0(H-\kappa)N/4}\). Keep the original two disjoint minors. If slot \(j\) belongs to one of them, its exponentially small \(L^2\) norm improves the corresponding independent-basis product estimate; all \(s-2r\) sup factors remain \(O(N)\). If slot \(j\) is outside the minors, its exponentially small transform supremum improves that factor instead. Thus in either case the isolated tuple is \(O(N^{s-2r}e^{-cN})\), without needing any basis that avoids the isolated slot.

All remaining period graphs have no isolated vertex and at most \(\lfloor s/2\rfloor\) connected components. Each edge fixes a rational period ratio of bounded numerator and denominator, exactly as in the common-sum proof. The spanning-tree parameterization thus gives only \(O(N^{\lfloor s/2\rfloor})\) such tuples, even allowing repeated periods. Use the universal raw two-basis bound on these and the exponential isolated bound on the others, and divide by \(N^s\). This proves (1).

**Kirchhoff example.** For any fixed loopless connected multigraph, with bridges allowed, with \(v=r+1\) vertices and \(e\) unoriented edges, take both signed copies of its reduced incidence matrix (so \(s=2e\)). Every column is nonzero. Any spanning tree gives the two disjoint unimodular minors by taking both signed copies of the tree edges separately (successively delete leaves to verify determinant \(\pm1\)). A tree itself has \(s=2r\), all coordinates in the two minors, so the isolated-clock argument still works by the exponentially small \(L^2\) norm. Therefore if \(e<2(v-1)\) the actual independently clocked marked Kirchhoff constraint yields a raw signed deletion with order \(O(N^{e-2(v-1)})\). Every tree has order \(O(N^{-(v-1)})\); every single cycle with \(v\ge3\) has order \(O(N^{2-v})\). Self-loops are excluded since their corresponding zero columns would not control an isolated period. This raw theorem allows bridges even though the separate normalized angular theorem can require a basis that avoids a charged edge. Multiple fixed affine offset vectors can be summed with their explicit cardinality cost as in the equal-sum theorem. These constraints are genuine exact root-group networks in the factorized W6 trace sums; they are not claimed to exhaust the physically relevant graph decomposition.

**Scope.** The proof is internal except for the previously reviewed exact W6 full-character cap, periodic diagonal and modulus pressure bounds, and the elementary finite-abelian character extension and toral integer-kernel facts already used in the equal-sum proof. It yields a new general *raw signed* family at the microscopic normalization, not merely conditional Haar phases. It does not estimate the full unmarked canonical pair statistic or the complement of the constraint sectors.
