# Actual short-track far cancellation by modular Fourier decoupling

**BGS-TRACE-1050.**

This theorem concerns the original literal fixed map \(U=KM\), \(\tau=10^{-80}\), zero character, \(N=41^n\). It estimates an explicit far sector of true fine tuple no-common pairs whose tracks have **fixed length 40**, so there is no long-core rank-one argument in this proof. No whole far residual, complete uncharged complement, or spectral limit is asserted.

Let \(b=40\), \(m=br\asymp N\), with even r and \(41\nmid m\), and take the original fine-\(b\) dictionary threshold \(L=\lceil .07r\rceil+O(1)\). Partition each rooted physical word into r ordered tuples of b original grades. Fix the lower root, and in the r-tuple sequence permit swaps within the disjoint consecutive pairs \((1,2),(3,4),\ldots,(r-1,r)\); choose any swap mask with no two cyclically consecutive unswapped pairs. In the upper word require that the two **literal tuples** in every such pair be distinct. Thus the raw map sends upper to lower by swapping some consecutive tuples, with no ambiguity. Within this family retain only actual pairs at physical fine-grade Hamming distance \(>\delta_\tau m\) from every original cyclic alignment (any fixed \(\delta_\tau<1/10\) works), and with **no shared fine-tuple word of length L** between the shores. The exact signed score of this actual once-counted family is
\[
  O_\tau(\exp(-cN\log N))
\]
uniformly on the indicated clocks, for some fixed \(c>0\). The canonical clock-summed score has the same qualitative bound. The proof uses the unmodified native grade coefficients, not an auxiliary random phase or noise model.

## 1. Native net-grade spreading in a fixed short block

Let \(p_v=|\kappa_v|^2\) be the actual normalized one-kick Weyl probabilities. In a raw permutation event the \(\kappa_v\) phases exactly cancel, since the identical fine tuple is moved forward without changing its interior order; hence the upper grades have iid p probabilities in the remaining amplitude. Each block's internal Weyl commutation phase also cancels between the shores. The independent resulting net grade law for one b-tuple, before imposing tuple distinctness, is
\[
 \mu_b=\mathcal L\!\left(\sum_{\ell=0}^{b-1}S^\ell v_\ell\right),\qquad v_\ell\text{ iid }p.
\]
The complete native Weyl deck bound gives \(|\widehat p(z)|\le C_\tau(1+d(z))^{-1/21}\), with d the centered maximum norm. For b fixed, \(d(S^\ell z)\ge c_b d(z)\) because the inverse integer matrices have bounded norm. The symplectic dual might replace \(S^\ell\) by its inverse, with the same bound. Therefore \(|\widehat\mu_b(z)|\le C_{\tau,b}(1+d(z))^{-b/21}\). Discrete Parseval and \(2b/21>2\) imply the actual bound
\[
 \|\mu_b\|_{\ell^2(G_N)}\le C_{\tau,b}/N.
 \tag{1}
\]
Transporting a net grade by any prescribed cat prefix permutes the deck and preserves (1). Notice that no single block mixes to uniform in total variation as \(N\to\infty\); the \(\ell^2\) estimate is what is used.

## 2. Cross-area rank on paired grade variables

Split \(S\) symplectically over \(\mathbf Z/41^n\), as in the modular arithmetic proof: eigenvalues \(\lambda,\lambda^{-1}\), with \(\lambda=3+2\sqrt2\) for the Hensel square root of 2. Set \(t=\lambda^m\) and \(t_i=\lambda^{d_i}\) for the relative physical-time displacement of block i after reordering, and denote the upper transported block grades by \(y_i=(a_i,b_i)\). Here \(b\) as block length is 40, while \(b_i\) is the second Weyl coordinate. Because \(5\mid m\), \(41\nmid m\), write \(t-1=41u\) with u a 41-adic unit (from \((S^5-I)/41\) invertible mod 41). All relative displacements are multiples of 40, so \(t_i\equiv1\bmod41\).

On trace support, the ordinary matrix trace magnitudes on both shores are 41. Their support is precisely that both components of the corresponding total Weyl grades vanish modulo 41. This follows either from exact zero-character covariance or the dilation trace formula. In the split coordinates the full relative phase on that support has bilinear coefficient
\[
  a^T (C+R)b,\qquad
 C_{ij}=\tfrac12\bigl(\epsilon_\alpha(i,j)-\epsilon_\beta(i,j)t_i/t_j\bigr),
 \quad R_{ij}=\tfrac{t+1}{2u}\,\frac{1-t_i/t_j}{41}.
 \tag{2}
\]
Here \(\epsilon_{\alpha/\beta}=+1,-1,0\) according to the ordered positions on the relevant shore; \(\alpha\) is upper chronological order, \(\beta\) is lower swapped order. All entries of R are integral in the 41-adic ring, not an illegal modular inverse: the numerator differences are divisible by 41. The decomposition
\[
  \frac{1-t_i/t_j}{41}
          =\frac{1-t_i}{41}+t_i\frac{1-t_j^{-1}}{41}
\]
gives rank at most two on every rectangle, also after reduction modulo 41. The trace-phase coefficient (2) follows by adding \((t+1)AB/(2(t-1))\) for the upper net \(A=\sum a_i,B=\sum b_i\), and subtracting the analogous lower net term. The expression is valid on support irrespective of chosen lifts of the divided net grades.

Take any set of \(j'\) active disjoint swaps and split their first/second endpoints into active sets \(A,B\). After fixing other block grades, \(\bar C_{A,B}\) modulo 41 is diagonal with entries +1, and \(\bar C_{B,A}\) diagonal with entries -1. In fact mod 41 the coefficient C marks exactly the inversions of the lower permutation, and the only inversions for disjoint adjacent swaps are the individual swapped pairs. Thus each of \((C+R)_{A,B}\) and \((C+R)_{B,A}\) has rank at least \(j'-2\) mod 41. The bilinear coupling between entire Weyl grades on the two active sets has cross rank at least \(2j'-4\): its two off-diagonal grade subblocks are the first matrix and the transpose of the second, and the equal-coordinate subblocks are zero.

## 3. Absolute residue treatment and bilinear Fourier gain

Condition active grade vectors on residues mod 41, **using their unnormalized probability weights**. On a given residue configuration the trace-support predicate is fixed, because it concerns only those residues and the frozen other grades. Write each active coordinate as its fixed representative plus \(41\) times a high digit in \(\mathbf Z/(N/41)\). The cross term between high digits therefore lives at modulus \(Q=N/41^2\), with precisely the matrix (2) modulo Q. Other terms are linear or are entirely internal to one of A or B, so they can be absorbed as unit-modulus phases into that group's weight. Push the high digit weights with their phases down from \(N/41\) to Q; each grade projection has at most \(41^2\) elements per fiber. For a group of \(j'\) grades the \(\ell^2\) norm increases by at most \(41^{j'}\) (Cauchy fiberwise). Its original \(\ell^2\) norm is at most \((C_{\tau,b}/N)^{j'}\) by independence and (1), with no division by the mass of a residue class.

A bilinear character matrix \(e_Q(x^T B y)\) on \(Q^{2j'}\) rows and \(Q^{2j'}\) columns has \(\ell^2\) operator norm at most \(Q^{2j'-s/2}\) if B has a unit minor of size s. To see this, multiply by its adjoint: the entry is \(Q^{2j'}\) precisely on cosets of \(\ker B^T\), whose size is at most \(Q^{2j'-s}\), and zero otherwise. Use \(s\ge2j'-4\) and Cauchy. Summing residue choices costs at most \(41^{4j'}\), and support trace magnitudes cost \(41^2\). Consequently the coherent sum over the active swapped pairs, in the presence of arbitrary fixed inactive tuples, is bounded by
\[
 C_{\tau,b}^{\,r} N^{-j'+2}. \tag{3}
\]
This deliberately loose constant covers also \(j'\le2\). It remains valid for any phases depending solely on the frozen tuple grades. Complex linear and same-group quadratic phases have already been absorbed, not replaced by absolute values before the bilinear sum.

## 4. Exact tuple distinctness and the real pair selection

For a fixed swap mask with j active pairs, expand the literal predicate that the two upper b-tuples are distinct in every designated pair as
\(\prod_{\rm pairs}(1-{\bf1}_{\{\rm identical\ tuples\}})\).
In a term where some pairs are forced identical, hold those two identical tuples fixed together. Their probability after summing the common tuple is \(\gamma_1^b\) per imposed pair, with \(\gamma_1=\sum p_v^2\); the remaining unconditioned inactive tuples may be frozen then summed with total probability one. At most one active swap per imposed pair is lost in (3). Thus the signed distinctness-restricted event of the fixed mask is bounded by
\[
 C_{\tau,b}^{\,r} N^{-j+2}(1+N\gamma_1^b)^{r/2}.
 \tag{4}
\]
The sharp native one-kick purity \(\gamma_1=O_\tau(N^{-3/2})\) is more than enough (the older column estimate \(\gamma_1\le p_*=O_\tau(\log N/N)\) also suffices). Every admissible mask swaps at least \(r/4=m/160\) pairs. There are at most \(2^{r/2}\) masks. Different masks are **disjoint** on the exact distinctness condition, because reversing any unequal literal tuple pair changes its two lower entries at the fixed root. Therefore (4) sums to a signed bound \(\exp(-cN\log N)\) without a signed union inequality or any near-intersection approximation.

It remains to impose the true no-common and true far predicates. A raw map's physical shifts are 0 and \(\pm b\); on every swapped pair its two b-blocks have distinct shifts. Among full designated pairs in any macroscopic length-\(bL\) interval at least half are swapped up to endpoint constants. Hence a prescribed fine alignment shift disagrees with that raw map on at least \(bL/4-O(b)\) fine dates inside the interval. Any actual common tuple string of length L imposes grade equalities inside the iid p upper word at all those disagreement dates. The equality graph of a partial permutation has rank at least half its nonloop directed edges, so its absolute probability is \(p_*^{\Omega(m)}\). Similarly any full physical alignment shift disagrees on at least \(m/4-O(b)\) dates; allowing at most \(\delta_\tau m\) holes still leaves rank \(\Omega(m)\). The placement/shift counts are polynomial, the hole masks at most \(2^m\), and there are at most \(2^{r/2}\) raw masks. The two traces cost at most \(N^2\) in absolute value (or 41² here). Therefore all these deletions have total absolute signed cost \(\exp(-c' N\log N)\). One may drop the tuple distinctness restriction only inside these absolute upper estimates. Applying these deletions to (4) proves the stated true far, true fine no-common result.

## 5. More general short-track cross minors, with separate once-count hypothesis

For any raw permutation of equal b-blocks and 40-divisible physical displacements, the inversion form \(\bar C\) of (2) reduced mod 41 is skew-symmetric. Let \(c\) be the number of cycles of \(\pi=\alpha^{-1}\beta\) and \(j=k-c\) for k blocks. The predecessor Green operators of the generic area proof give
\((P_\alpha-I)(C+R)(P'_\beta-I)=P'_\beta-P_\alpha\)
over the fraction field, and (2) is integral at 41. Its reduction has rank at least j, since a common prefix gauge makes \(P'_\beta-P_\alpha=(R_\beta-R_\alpha)\operatorname{diag}(\lambda^{\ell_i})\) with rank j. As \(\bar R\) has rank at most two, \(\operatorname{rank}\bar C\ge j-2\).

If a skew-symmetric matrix over \(\mathbf F_{41}\) has rank \(2h\), a nonzero skew pivot and Schur complement induction yield a principal nonsingular \(2h\times2h\) submatrix. Some balanced cut of that submatrix into A and B has \(\det C_{A,B}\ne0\): expand the Pfaffian as a sum over matchings. The restricted Pfaffian for matchings crossing A/B is the determinant of \(C_{A,B}\) times the fixed shuffle sign and \((-1)^{h(h-1)/2}\). Summing those restricted Pfaffians over all balanced cuts counts each perfect matching \(2^h\) times, which is a unit in \(\mathbf F_{41}\). Thus the original nonzero Pfaffian forces a cross minor of rank h. Use this A/B split of entire physical grades, freeze remaining grades, and repeat the Fourier proof; the two grade subblocks after the terminal correction each have rank at least h−2. This gives per raw map \(C_{\tau,b}^{\,k}N^{-h+2}\).

When \(j\ge ck\), the estimate beats any \(\exp(O(k))\) family count. To transfer an arbitrary family count to an actual **union**, require a separate once-count criterion such as raw maps at pairwise Hamming distance \(\ge c'm\) (then iid equality rank gives absolute negligible intersections even after the family count), or an exact distinguishing predicate as in the adjacent-swap theorem. Distinct short-track permutations alone are not separated. Similarly an actual far/no-common restriction needs a quantitative displacement disparity sufficient for the absolute deletion step; it cannot be imposed on a signed error. No bound for all \(k!\) orders at k of order \(N\), for the 41-divisible clock strata, or for arbitrary fine histories with different tuple multisets is claimed.

## 6. General fixed-root permutation libraries

There is a stronger once-counting argument with neither a tuple-distinctness nor a pairwise separation hypothesis. In the same short-block setting, let the deterministic library \(\mathcal F_N\) contain at most \(N^{(1/4-\varepsilon)r}\) distinct rooted forward permutations, for fixed \(\varepsilon>0\), and require \(\alpha^{-1}\beta\) fixed-point-free for each. The chronological lower root is part of every map. The entire signed true far/no-common Boolean union has size \(O(e^{-cN\log N})\). This statement permits repeated fine tuples.

The Green and Pfaffian rank argument of Section 5 gives a balanced cut with rank
\[
 h\ge \tfrac12(k-c(\alpha^{-1}\beta)-2)\ge r/4-1
\]
for each map; here \(k=r\). Assign any unused blocks to either side. The two grade-coordinate cross subblocks have total rank at least \(2h-4\) after the terminal correction. The residue treatment in Section 3 and the \(\ell^2\) estimate on \(\mu_b\) give the bound \(C_\tau^rN^{-h+2}\) per unrestricted raw map.

For an exact equality constraint on the upper original fine tuples, let \(\sigma\) be the partition of the \(r\) labels whose within-part tuples must agree, and \(t=r-|\sigma|\) its rank. At most \(2t\) original blocks belong to nonsingleton parts. Condition on the common tuple in every such part, fixing its grade and within-block phase. A part of size \(s\) has absolute sum
\[
 \sum_a p_a^s\le p_{*,b}^{s-1},\qquad p_{*,b}=p_*^b ,
\]
so the total conditioned absolute cost is at most \(p_{*,b}^t\). The identical upper and lower fine multisets ensure cancellation of the within-block scalar phases. Singleton blocks still have independent law \(\mu_b\). In each coordinate cross subblock removing rows or columns of the at most \(2t\) fixed blocks loses at most \(2t\) rank. Their cross rank is consequently at least \(2h-4-4t\) in total. The support after fixing values still depends only on first digits of the unfixed grades. The Fourier proof gives the uniform bound
\[
 |\nu_{\beta,\ge\sigma}|\le C_\tau^rN^{-h+2+2t}p_{*,b}^{t}
 \tag{6}
\]
after integrating the conditioned common tuples. If the exponent in the power of \(N\) is positive, the trivial constant bound on the conditional two-trace factor also fits (6).

To count the union exactly, let \(\pi\) be the *full* equality partition of upper fine tuples. Two rooted maps produce the same lower word if and only if their assignments agree modulo \(\pi\). Choose one deterministic representative from each equivalence class of \(\mathcal F_N\) for that partition, before choosing actual tuple values. Partition-lattice inversion gives
\[
 \nu_{\beta,=\pi}
  =\sum_{\sigma\ge\pi}\mu(\pi,\sigma)\nu_{\beta,\ge\sigma}.
\]
This identity is signed and holds without a positivity assumption. The exact Boolean union is the sum of these quantities over \(\pi\) and its representatives.

For a partition \(\sigma\) of rank \(t\), there are at most \(r^{2t}\) choices of \(\sigma\) (encode a canonical forest with \(t\) edges), at most \(r^{2t}\) refinements \(\pi\le\sigma\) (only the at most \(2t\) labels in nonsingleton parts may be refined), and \(|\mu(\pi,\sigma)|\le r^t\) by the product formula for the interval Möbius function. The number of representatives is at most \(|\mathcal F_N|\). Inserting (6), the whole raw union is consequently bounded in complex modulus by
\[
 |\mathcal F_N|C_\tau^r N^{-h_{\min}+2}
       \sum_{t=0}^{r-1}(r^5N^2p_{*,b})^t .
\]
Since \(b=40\), the native \(p_*\le CN^{-1/2}\) eventually gives a geometric ratio \(O(N^{-13})\), while \(h_{\min}\ge r/4-1\). The library cardinality bound gives the required \(\exp(-cN\log N)\) estimate.

It remains to impose the true far and no-common events, rather than restrict a signed estimate. Within each prescribed raw map, no two consecutive upper blocks have equal temporal displacement, also across the circular seam. A fixed competing translation therefore disagrees on at least half the complete blocks in any long interval. In a length-\(L\) fine-tuple comparison there are at least \(bL/2-O(b)=(1.4+o(1))r\) such fine dates. The partial permutation equality graph on iid upper fine grades has rank at least half the nonloop count. Even the coarser one-quarter rank bound and \(p_*\le N^{-3/4}\) (from the actual logarithmic-over-\(N\) column bound) give exponent \((.2625+o(1))r\log N\), strictly beating the library-count exponent \(1/4\). Competing near rotations with fixed \(\delta_\tau<.1\) impose many more equalities after their omitted dates; polynomial root/start counts and exponentially many omission masks are harmless. These are absolute bounds for the unwanted events on individual original raw maps, so the union can be restricted with the same exponential estimate.

An individual fine word is typically tuple-distinct under the separate normalized absolute law; the event that the lower word is a permutation of the upper word is atypical. No result here covers arbitrary pairs with different fine tuple histograms, 41-divisible clocks, or the full \(r!\) permutation library. The latter count beats the available Fourier rank gain.
