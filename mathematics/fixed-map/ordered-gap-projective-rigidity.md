# Two-transitive secular monodromy and exact ordered-gap rigidity of the literal spectrum

**Registry:** BGS-TRACE-1742. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**New scoped theorem.** This uses the native wall-character/residue result TRACE-1005, not a full symmetric-group assertion and not an additional semiclassical approximation. It gives a one-gap inverse theorem in the actual algebraic symbol class. No metric lower bound, quantitative late-time rate, or fixed-coupling BGS/Sine2 limit follows from these exact identities.

Let \(N=41^n,n\ge1\) be in the actual native toric certificate range, \(A=A_N\), \(M=M_N\), \(U(s)=e^{isA}M\), \(s_*=N10^{-80}\). On any joint phase torus formed from rationally independent kick frequencies of the original and an arbitrary algebraic Hermitian alternate \(A'\), write the literal secular branches \(\lambda_i(X)\) as in TRACE-1097.

**Theorem A (two-transitivity).** The native complex secular monodromy on its \(N\) eigenvalue branches is two-transitive: it has a single orbit of ordered pairs of distinct labels. Consequently the nontrivial ordered-gap polynomial
\[
 Q_U(X,z)=\prod_{i\ne j}\big(z-\lambda_i(X)/\lambda_j(X)\big)
\tag{1}
\]
is irreducible of degree \(N(N-1)\) over the complex rational function field of the joint phase torus.

This assertion is stronger than transitivity of the literal secular roots, but does not assert isolated single transpositions or full symmetric monodromy.

**Theorem B (one-gap rigidity).** Let \(V(s)=e^{isA'}M'\) with arbitrary algebraic Hermitian \(A'\), algebraic unitary \(M'\) of the same size, and take any nonzero real algebraic \(s_0\). Suppose one ordered distinct-label reference gap \(d=\lambda_i(s_0)/\lambda_j(s_0)\), \(i\ne j\), and one alternate gap \(d'=\mu_a(s_0)/\mu_b(s_0)\), \(a\ne b\), obey \(d'=\omega d\) for some nonzero algebraic \(\omega\). Then the full analytic ordered-gap multiset of \(V\) equals \(\omega\) times that of \(U\), for all auxiliary \(s\), and in fact \(\omega=1\), for arbitrary algebraic unitary \(M'\). Thus the two analytic intensity functions agree at every clock. Moreover the analytic projective spectra agree or are inverted: locally there is a common nonzero scalar factor \(c(X)\) such that the unordered alternative roots are \(c(X)\lambda_i(X)\) or \(c(X)/\lambda_i(X)\). If \(A'\) is centered like \(A\), the scalar specializes to a constant on the auxiliary \(s\)-curve (and can be determined from the bare determinant and trace).

**Actual application.** Let \(g\in(\mathbb Z/N)^\times\) be any cyclotomic substitution of the literal model as in TRACE-1516, with a genuine one-step half-boundary translation \(a\in(\frac12\mathbb Z/\mathbb Z)^2\). There are \(4\varphi(N)\) combined choices, including the original \(g=1,a=0\). At every nonzero algebraic \(s\) and for each other choice, **every ratio of one original nontrivial ordered spectral gap to one ordered gap of that alternative is transcendental**. In particular these ordered-gap multisets have no coincident powered gap at any nonzero clock decimation. For each fixed \(N\), late time cross-covariance of their centered trace intensities is exactly zero in Cesàro mean. This gives exact pair-spectral separation between the original and even its four compatible-character law-indistinguishable alternatives, not an assertion that their approximate microscopic statistics differ.

## 1. Two-transitivity from the native distinct wall characters

Use the generic wall construction, scale-group separation, and chamber reversal of [TRACE-826 §§3–5](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_native_41_late_clock_gaussian_plateau.md) and [TRACE-1005 §§1–3](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_projective_phase_independence.md). In a generic chamber, at sufficiently large complex toric scale, distinct frequency rows give separated branch scales and hence ordered ranks \(1,\ldots,N\). A generic wall has disjoint tied scale groups of size two (no rationally collinear triples). Each tied pair is adjacent in the rank ordering; at each crossing the rank assignment changes only within the tied pairs. The local branchpoint loops act by products of the tied-pair transpositions and fix unpaired branches. The induced finite abelian wall group \(G_W\) has for each tied pair \(e\) a nontrivial swap character \(\chi_e:G_W\to\{\pm1\}\), and distinct pairs have distinct characters. This last assertion is exactly the residue injectivity and close-doublet argument of TRACE-1005. Extending the phase basis or common finite étale power pullback preserves these wall loops and their distinct swap characters as stated there.

Color each **ordered** pair of distinct secular branches by its orbit under the full complex monodromy group. The resulting color matrix in a generic rank-ordered chamber is independent of the path used to compare that chamber to the basepoint: two paths differ by a monodromy permutation, which preserves orbit colors. We show that for each tied pair \(e=\{r,r+1\}\) the color matrix is invariant under the individual simultaneous rank transposition \((r,r+1)\) on both coordinates, even if the corresponding isolated permutation does not occur in the full monodromy group:

- If neither coordinate is in \(e\), there is no change.
- If both are in \(e\), any loop with \(\chi_e=-1\) reverses precisely these two entries of the ordered pair.
- If exactly one coordinate is in \(e\) and the other is unpaired on that wall, any loop with \(\chi_e=-1\) fixes the other.
- If the other belongs to a different tied pair \(f\), the distinct nontrivial order-two characters \(\chi_e,\chi_f\) are independent as \(\mathbb F_2\)-valued characters. Hence the map \(G_W\to\{\pm1\}^2\) is onto and there is a loop with \(\chi_e=-1,\chi_f=+1\). It swaps the first coordinate in \(e\) while fixing the other. The same applies with coordinates reversed.

In every case a genuine wall loop realizes the individual transposition's action on the chosen ordered pair, possibly also permuting branches irrelevant to that pair. Therefore its action on the ordered-pair color matrix is trivial.

Follow the generic weight path from a chamber to its opposite, as in TRACE-1097 and TRACE-1005. Crossing a wall can exchange branch ranks only within its disjoint two-branch scale groups, by their scale separation and the local wall continuation. Whichever of the two branches is continued to either rank, the color matrix is unchanged by the resulting product of tied-group exchanges, by the preceding argument for individual transpositions. The same matrix is thus present in every consecutive chamber on the path. Since the initial top \(k\) frequency-row set and final reversed top \(k\) set differ for every \(1\le k<N\), every adjacent rank cut \(k,k+1\) encounters a tied exchange on at least one wall along the path. The common initial color matrix is therefore invariant under every simultaneous adjacent rank transposition. Adjacent transpositions generate \(S_N\), whose action on distinct ordered pairs is transitive, so all ordered pairs have the same monodromy orbit. This proves Theorem A's monodromy assertion using only pairwise independence of distinct order-two characters, not an unjustified assertion of their full joint independence.

For the polynomial assertion, the native projective phase independence theorem TRACE-1005 at \(s_*\) implies that all \(\lambda_i(s_*)/\lambda_j(s_*)\), \(i\ne j\), are distinct and none is one. Indeed equality of two distinct ordered-gap charges would be a nontrivial algebraic phase product, with zero sum of its integer charges. Hence the ordered-gap branches are distinct generically on the torus. The polynomial (1) is Laurent-polynomial in the torus variables over \(\overline{\mathbb Q}\), since
\[
 Q_U(X,z)=\det(zI-\operatorname{Ad}_{{\cal U}(X)})/(z-1)^N,
 \qquad \operatorname{Ad}_{{\cal U}}(Y)={\cal U}Y{\cal U}^{-1}.
\tag{2}
\]
Here \({\cal U}(X)=(\sum_i X^{\nu_i}P_i)M\) and \({\cal U}(X)^{-1}=M^{-1}\sum_i X^{-\nu_i}P_i\); the monic constant-coefficient division in (2) is exact since it is exact at generic diagonalizable points. The monodromy action on (1)'s distinct roots is precisely the transitive ordered-pair action just proved. Any nontrivial factor over the rational function field would yield a proper invariant subset of these roots on the regular locus. Thus (1) is irreducible, with degree \(N(N-1)\).

## 2. Resultant and inverse symmetry

Let \(Q_V(X,z)\) be defined by (2) for the alternative, including all ordered distinct-label ratios, even if an alternate generator or Floquet matrix has a repeated eigenvalue. It is also monic of degree \(D=N(N-1)\) with Laurent-polynomial coefficients. In the joint frequency basis, evaluations \(X_b=e^{is_0 b_b}\) are algebraically independent over \(\overline{\mathbb Q}\), by the same direct use of [Lindemann–Weierstrass](https://arxiv.org/abs/2306.14352) as in TRACE-1097. The hypothesized gap relation makes the resultant of \(Q_U(X,z)\) and \(\omega^{-D}Q_V(X,\omega z)\) vanish at the specialization. It must vanish identically, since the nonzero scalar is algebraic. By Theorem A irreducibility, equal degree and monicity,
\[
                 Q_V(X,z)=\omega^D Q_U(X,z/\omega)
\tag{3}
\]
identically. A simpler and stronger scalar exclusion follows by specializing (3) at the literal \(s_*\) and choosing three distinct alternate labels \(a,b,c\). For some original ordered gaps \(d_1,d_2,d_3\), the three alternate quotients are \(\mu_a/\mu_b=\omega d_1\), \(\mu_b/\mu_c=\omega d_2\), \(\mu_a/\mu_c=\omega d_3\). Their exact path identity implies \(\omega=d_3/(d_1d_2)\). This is an original integer charge product with sum of charges zero. Since \(\omega\) is algebraic, the native projective independence theorem TRACE-1005 forces its charge vector to be zero, and hence **\(\omega=1\)**. This works for arbitrary \(M'\), without any same-bare phase or inversion assumption. (This strengthening was identified in independent analytic review.)

When \(\omega=1\), summing every ordered-gap power gives, for every real \(s\) and every \(m\ge1\),
\[
 I_{V,m}(s)-N
    =\sum_{a\ne b}(\mu_a(s)/\mu_b(s))^m
    =\sum_{i\ne j}(\lambda_i(s)/\lambda_j(s))^m=I_{U,m}(s)-N.
\tag{4}
\]
The two full trace-intensity functions coincide exactly.

## 3. Homometric inverse rigidity from charge independence

For generic \(X\) the alternative has simple spectrum as well: otherwise its \(Q_V\) would have a root \(1\), impossible because \(Q_U\) has none generically when \(\omega=1\). Work with local analytic branch germs and normalize by any alternate root \(\mu_N\). Every one of the \(N-1\) quotients \(\mu_k/\mu_N\), \(k<N\), must equal a unique original gap branch \(\lambda_{a_k}/\lambda_{b_k}\). Also every ratio of distinct such quotients is an original gap branch, by (3). These identities of branch functions imply identities of their integer exponent vectors: an unequal exponent vector would give a nontrivial algebraic multiplicative relation at the actual \(s_*\) by continuation and specialization, contrary to TRACE-1005 (the exponent sums are zero). Thus
\[
 (e_{a_k}-e_{b_k})-(e_{a_\ell}-e_{b_\ell})
     =e_c-e_d\quad (k\ne\ell,\ c\ne d).
\]
For two distinct oriented nonloop edges this is possible exactly when they share their first endpoint or share their second endpoint: in either case the common coordinate cancels; if neither agrees, no positive-negative cancellation is possible in \(e_{a_k}+e_{b_\ell}-e_{b_k}-e_{a_\ell}\), so it cannot be a unit charge difference. If two chosen edges share a first endpoint with different second endpoints, every other chosen edge must share that first endpoint or else share both distinct second endpoints, impossible. The same argument applies when the first two share a second endpoint. Since there are \(N-1\) distinct edges, they form a full star with a common first endpoint or a common second endpoint. In the latter case the normalized alternate roots exactly equal the original roots normalized by the common first-reference denominator; in the former they equal their reciprocals normalized by that root. In either case
\[
 \operatorname{spec}{\cal V}(X)
            =c(X)\operatorname{spec}{\cal U}(X)^{\sigma},
          \qquad \sigma=+1\ \text{or}\ -1 ,
\tag{5}
\]
as local branch functions. The sign cannot vary within this analytic germ. Analytic continuation gives the same formula as an unordered characteristic identity along each nonsingular continuation; no root labelling or phase matching at a singular toric point is needed. The scalar satisfies
\(c(X)^N=\det{\cal V}(X)/(\det{\cal U}(X))^\sigma\).
Along the auxiliary physical curve, \(c(s)=c_0\exp(is(\operatorname{Tr}A'-\sigma\operatorname{Tr}A)/N)\) on a local germ and hence the characteristic identity with that entire scalar extends to every \(s\) by analyticity. If the generators are centered, \(c\) is constant and evaluating at \(s=0\) determines the determinant and trace constraints. This elementary homometric argument does not assert quantitative reconstruction stability.

## 4. Separation of the actual combined family

Use the exact formula from half-character-deck-rigidity.md §§2–3. For each \(5\nmid m\), the slope of the combined cyclotomic twist \(g\) and half translation with signs \(\epsilon,\eta\) is
\[
 I'_{g,\epsilon,\eta,m}(0)
   =im\sum_{j\in E}d_j(\epsilon,\eta)
     (\zeta^{g\kappa_mj}-\zeta^{-g\kappa_mj}),
\quad
 \begin{array}{c|rrrrrrrr}
 j&1&2&71&72&97&98&127&128\\ \hline
 1000d_j&6(1-\epsilon)\eta&100\epsilon&3\eta&-50&6\epsilon\eta&900\epsilon&3\eta&-50 .
 \end{array}
\]
Here \(\kappa_m\) is the native Cayley unit. All signed displayed indices are distinct modulo 41. The difference of two coefficient arrays has support at most 32, less than 41, so vanishing on a primitive \(41^n\)-th root would force equality in the rational group algebra by the prime-power cyclotomic polynomial. The unique magnitude-900 coefficient at \(\pm98g\kappa_m\) forces relative scalar twist \(+1\) or \(-1\) and matching or opposite \(\epsilon\), respectively. The negative alternative is impossible by the unchanged coefficient \(-50\) at \(72g\kappa_m\), which would flip sign. In the positive case the coefficient \(3\eta\) at \(127g\kappa_m\) forces the same \(\eta\). Therefore the genuine literal choice \((1,1,1)\) has a different analytic intensity slope from every other one of the \(4\varphi(N)\) choices. This holds even for \(N=41\). If a gap algebraic-ratio relation were present at any nonzero algebraic coupling, §2 would give (4), a contradiction. This proves the claimed exact gap separation. The argument does not require the nonoriginal secular polynomials to be irreducible, or their eigenvalues to be projectively independent.

At any such fixed physical \(s_0,N\), for every positive integer decimation \(q\),
\[
 \lim_{L\to\infty}\frac1L\sum_{m=1}^L
  \big(I_{U,qm}(s_0)-N\big)\big(I_{V,qm}(s_0)-N\big)=0 .
\tag{6}
\]
Expand this finite-dimensional expression into powers of products of one literal ordered gap and one alternate ordered gap. None is a root of unity, because the inverse of an alternate gap is among the same multiset, and all their ratios to the literal gap are transcendental. The finite geometric-series limit gives (6) exactly. The literal centered intensity has zero Cesàro mean, so this is also a zero late-clock cross-covariance. There is no uniform \(N\) or Heisenberg-clock onset estimate.

## 5. Precise dependencies and scope

The new monodromy argument uses the actual wall-character conclusion of TRACE-1005, which proved exact projective independence by orthogonal character projection; it did not conclude two-transitivity or ordered-gap irreducibility. TRACE-1097 gives transitivity of the one-step secular roots and projective power-lift rigidity, not irreducibility on ordered distinct pairs. The present proof uses only their already established native geometric/scalar hypotheses. It is a scoped analytic consequence, not a new verification of all underlying toric wall certificates. The finite parity arithmetic and actual raw-response table in §4 are independently guarded in half-character-deck-replay.py and HalfCharacterDeckFinite.lean. ordered-gap-wall-replay.py passes 15,552 dependent-character pair orbit checks (including an explicit triple-isolation failure), 5,663 exact integer charge pairs, 84 maximal star cliques, and all 160 combined signed arrays at N=41. OrderedGapWallFinite.lean compiles the general pair-flip lemma using only propext, the first-star lemma using standard Lean axioms, and the signed-support guard without axioms. External input is exactly the algebraic linear independence of exponentials in Lindemann–Weierstrass; no newer external monodromy theorem is invoked.

No conclusion is made about approximate coincidences of ordered gaps, the actual microscopic point process, uniform logarithmic/Heisenberg times, the limit of nontrivial dyadic parity sums, or fixed-\(\tau\) BGS failure. In particular, two spectra may have completely disjoint exact gap sets and still share the same limiting local law.

