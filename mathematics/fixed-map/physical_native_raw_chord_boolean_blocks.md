# All block permutations at logarithmic resolution in the native unweighted square

12 December 2026. Proof for independent audit. Continue I = **raw_boolean_interval_exchange**, S = **raw_dihedral_second_moment**, G = **raw_uniform_chord_gap**. This result removes any restriction on the number of rearranged arcs, down to block length \(C\log N\), in exchange for a **predetermined partition**. It also computes a genuine nonzero correction, rather than merely bounding by the limiting value. There is no smoothing, change in dynamics, or averaging over any phase of the physical operator. The auxiliary circle variables below implement a finite combinatorial identity.

## B1. A signed Boolean theorem

Keep the nonzero Weyl transfer \(Q'\), label count \(n=N^2-1\), uniform constants \(\delta,\gamma<1\) in (I1) and native weights
\[
        |\operatorname{Tr} U_N^m|^2=1+\sum_{u\in D_N^m} A(u),\qquad
                    A(u)=\prod_{j\bmod m}Q'_{u_{j+1},u_j}.
\]
Take any predetermined partition of the cyclic m dates into \(R=2H\) consecutive, nonoverlapping blocks of lengths \(\ell_i\) and denote the corresponding **ordered words** of u by \(w_i\). The sign on a word negates each letter without reversing its order. Define
\[
 \mathcal B=\{u:\text{some permutation }\alpha\text{ on the blocks has }
                                  w_{\alpha(i)}=-w_i\ \text{for all i}\},
 \qquad B=\sum_{u\in\mathcal B} A(u).
\]
Equality requires the same length. This is a Boolean union over **all** such permutations, not a count of decompositions. There is no requirement that blocks be distinct or that the rearrangement be an involution. An odd number of blocks cannot match, and more generally the number at each length must be even. All sums below exclude the separately isolated zero chord.

Let \(\sigma(i)=i+1\bmod R\). For a perfect matching \(\pi\) (a fixed-point-free involution of the R blocks) pairing only equal lengths, put
\[
 \rho=\sigma\pi\sigma^{-1},\qquad
 c(\pi)=\#\{\text{components of the graph of }\pi\cup\rho\},
 \qquad \mathcal Z=\sum_{\pi} n^{c(\pi)-H}.
\]
For any fixed \(A_0>0\), uniformly for \(m\asymp N\) and **all** partitions with minimum length \(L\ge C_{A_0}\log N\),
\[
              \boxed{\quad |B-\mathcal Z|\le N^{-A_0}\mathcal Z .\quad}     \tag{B1}
\]
In particular if all R lengths are equal,
\[
      \boxed{\displaystyle
        B=1+\frac{H(H-1)}n+
                  O\left(\frac{H^4}{n^2}+N^{-A_0}\right).}                \tag{B2}
\]
More generally replace 1 by \({\bf1}_{\{\ell_{i+H}=\ell_i\ \forall i\}}\) and \(H(H-1)\) by the number of admissible four-arc pairings specified in §B4, at most \(H(H-1)\). Thus on **every** even clock one can take two identical half-partitions with \(R\asymp m/\log N\); then \(B=1+O((\log N)^{-2})\). The uniform-length correction in (B2) has relative error \(O(H^2/n+nN^{-A_0}/H^2)\), tending to zero for \(H\ge2,\ A_0>2\), in particular for \(H\asymp N/\log N\). Section B5 gives the whole product to arbitrary algebraic accuracy. With the same precision it is the nonzero mass **outside the global half-turn** within this Boolean sector: the half-turn subtotal itself is \(1+O(n\delta^{m/2})\).

The difference from I3 is essential. Here cuts are pinned to the partition. The one-site backward moves that cancel a polynomial contribution in that theorem are generally not in the present family.

## B2. The exact multiplicity correction

For every unordered sign pair \(\{w,-w\}\) at each length, use an independent uniform unit-circle variable \(\xi\). Attach \(\xi\) to one orientation and \(\bar\xi\) to its negative, by any fixed rule, calling the result \(z_w\). The defining indicator of \(\mathcal B\) is exactly
\[
                          \mathbb E\prod_i z_{w_i},
\]
since matching means that the multiplicities at w and \(-w\) are equal for every class. In particular repeated blocks must be handled even if they are not typical in absolute probability.

Expand this moment by set partitions of the R positions. A part of size \(2q\) contributes zero unless its words are all the same up to sign and the orientations are balanced. In the balanced case its factor is a number \(\kappa_q\) depending only on q; in particular \(\kappa_1=1\) and
\[
                                 |\kappa_q|\le(2q)^{4q}.                   \tag{B3}
\]
For a self-contained verification, give each position a commuting variable \(x_i\) with \(x_i^2=0\). In \(\log\mathbb E\prod_i(1+x_i z_{w_i})\), a coefficient involving multiple independent sign pairs vanishes by additivity of the logarithm. Every nonzero term of the logarithmic expansion uses only balanced subproducts. The coefficient on \(2q\) distinct positions is the sum over their partitions with factors \((-1)^{d-1}(d-1)!\) for d parts and the product of the moments on the parts. There are at most \((2q)^{2q}\) partitions, proving (B3). Exponentiating again gives exactly the stated expansion into partitions, without requiring different parts to correspond to distinct words.

Thus we may enumerate each part by assigning signs to its positions, half of each kind, with its first position declared positive. Sum one arbitrary word for the positive orientation of this part; all other words in the part are determined. This prescription is unique because **no** nonzero-alphabet word is its own negative. Distinct parts are now summed independently. Restrict to parts of equal-length positions internally, writing \(\ell\) for this common length.

## B3. Comparing repeated and mixed blocks with the leading pairing sum

Write \(a_i,b_i\) for the first letter of block i and the last letter of block \(i-1\), respectively. Keep the seam factors \(Q'_{a_i,b_i}\). In a part of size \(2q\) the q copies of each internal transition multiply their q complex conjugates. Summing the strict interior of its one free word gives exactly
\[
                         \big[(P^{\circ q})^{\ell-1}\big]_{b_{i+1},a_i},
               \qquad P^{\circ q}_{x,y}=P_{x,y}^{q},                      \tag{B4}
\]
where i is the part's chosen positive position and \(P=|Q'|^2\) entrywise. If \(q\ge2\), this entry is at most \(\gamma^{(q-1)(L-1)}\) by (I1) and the row sums. If \(q=1\) split its matrix into \({\bf1}{\bf1}^*/n\) and an error of norm \(\le\delta^{L-1}\).

In each resulting term, parts of size two taking the uniform matrix are called good. Call all the other parts bad. Complete this term to a perfect matching \(\pi\) canonically by pairing the ordered list of positive positions to the ordered list of negative positions within each part. Let D be the **number of pairs** in bad parts. Thus \(H-D\) uniform factors give \(n^{-(H-D)}\). The product of the other matrix entries has modulus bounded by
\[
                    \eta^{D(L-1)},\qquad \eta=\max(\delta,\sqrt\gamma)<1,  \tag{B5}
\]
since \(q-1\ge q/2\) at every higher part.

The end letters always satisfy \(b_{\rho i}=-b_i\). For a good pair \(\{i,\pi i\}\), its start letter is entirely free after the replacement: it occurs in no internal matrix. Sum the two seam entries exactly as in I3:
\[
           \sum_a Q'_{a,b_i}Q'_{-a,b_{\pi i}}={\bf1}_{\{b_{\pi i}=-b_i\}}.
\]
For end letters this imposes every \(\pi\)-edge except possibly D, in addition to all \(\rho\)-edges. The number of components increases by at most D on deleting D edges. Consequently there are at most \(n^{c(\pi)+D}\) choices for the end letters and \(n^D\) for the remaining starts. Extra identifications from higher parts can only decrease these counts. Bound all remaining seam entries by one. The term before its partition coefficients is now bounded by
\[
                      n^{c(\pi)-H+3D}\eta^{D(L-1)}.                        \tag{B6}
\]
When \(D=0\) the answer is **exactly** \(n^{c(\pi)-H}\): every alternating cycle of \(\pi\cup\rho\) supports n independent choices, and all factors are positive after the seam summations.

For fixed \(\pi,D\ge1\) the absolute multiplicity including partition coefficients is at most \((C R)^{C D}\). Indeed choose the D bad pairs, partition their \(2D\) positions, assign signs there and multiply (B3) on their parts. All remaining pairs have both their part and signs fixed. This overcounts harmlessly. Since \(R\le m\), summing (B6) over \(D\ge1\) costs, relative to each leading \(n^{c(\pi)-H}\), at most
\[
                       \sum_{D\ge1}
                       \big[(CR)^C n^3\eta^{L-1}\big]^D\le N^{-A_0}
\]
for sufficiently large \(C_{A_0}\). This proves (B1). If no permitted matching exists then both sums are identically zero.

## B4. Counting the first correction

Ignore the length restrictions initially, since every term in \(\mathcal Z\) is nonnegative. A constant offset pairing of block indices is necessarily the unique half-turn \(\sigma^H\), with \(c=H\). Otherwise compress each maximal arc of the offset list on the **block circle** to one position. There are \(2h\) such arcs, paired by a fixed-point-free involution \(\pi_0\) on them, as in I2–I3. Within each pair of arcs the numbers of blocks agree. Each adjacency interior to an arc gives a doubled matching edge on the two corresponding noninitial positions. There are \(H-h\) such components; on the initial positions exactly the two matchings of I3 remain. Therefore
\[
                         c(\pi)=H-h+c(\pi_0),\qquad
                           c(\pi_0)\le\lfloor h/2\rfloor .                 \tag{B7}
\]
In particular \(h\ge2\), since maximality prohibits even one doubled edge in the compressed graph.

For a prescribed h the number of these pairings is at most
\[
       \frac{2H}{2h}\,(2h-1)!!\,\binom{H-1}{h-1}\le (2H)^h.               \tag{B8}
\]
Choose a first arc start, a matching of the indexed arcs, and the positive number of blocks on each matched pair summing to H, assigning the counts in order of the earlier index of each pair. Every valid pairing arises \(2h\) times, once for each choice of first arc. The inequality uses \((2h-1)!!\le 2^h h!\). For \(h=2\) there are exactly two admissible pairings of the four arc indices (both adjacent-pair patterns); both are maximal for all positive counts and have \(c(\pi_0)=1\). Thus the exact count is \(H(H-1)\), contributing \(H(H-1)/n\). For \(h=3\) use \(c(\pi_0)\le1\), giving \(O(H^3/n^2)\). For \(h\ge4\) the bound is the geometric tail of ratio \(2H/\sqrt n=o(1)\), costing \(O(H^4/n^2)\). Restoring length restrictions keeps precisely the admissible half-turn and four-arc counts and can only decrease the tail. This proves (B2).

Adding the isolated zero history when included costs its single unit contribution; it is never included in (B1)–(B2). No conclusion about words outside this Boolean block family or the full unweighted second moment follows by summing further sectors without an independent bound.


## B5. Exact product for equal lengths

In the equal-length case the polynomial in (B1) has a simple **exact** value at every positive integer H:
\[
      \boxed{\displaystyle
               \mathcal Z=\prod_{j=0}^{H-1}\left(1+\frac{2j}{n}\right).}     \tag{B9}
\]
Thus \(B\) equals this product with relative error at most \(N^{-A_0}\) under the length hypothesis of (B1). There is no fixed-H restriction. We include an elementary counting proof; (B7)–(B8) remain useful for the length-restricted case.

Fix a perfect matching \(\tau_0\) on \(2H\) indices. A uniform random matching \(\pi\) has the law \(g\tau_0g^{-1}\) for a uniform permutation g. Conjugating both matchings in \(c(\pi)\) by \(g^{-1}\) shows that the distribution to be counted is that of the number of components of
\[
                   \tau_0\cup(s\tau_0s^{-1})
\]
for a uniform full cycle \(s=g^{-1}\sigma g\). We claim \(s\tau_0s^{-1}\) is itself uniform among perfect matchings even with the full-cycle restriction.

To verify the claim, let s first be uniform among **all** permutations and condition on \(s\tau_0s^{-1}=\tau_1\), for any fixed matching \(\tau_1\). Under this conditioning its law is invariant by right multiplication by the stabilizer of \(\tau_0\). Writing \(P_s\) for the permutation matrix, one has
\[
              \mathbb E[\det(I-zP_s)\mid s\tau_0s^{-1}=\tau_1]=1-z .         \tag{B10}
\]
Indeed, the stabilizer acts transitively on the indices, so the expected number of fixed points is one. Each principal minor on a subset E of size at least two has zero expectation. If E contains a matched pair, transpose those two columns; otherwise choose two elements of E and interchange their entire pairs, swapping those elements with each other and their partners with each other. In both cases right multiplication preserves the conditional law and reverses the sign of the minor, since the chosen permutation preserves E and induces an odd permutation there. Expanding the determinant proves (B10).

The derivative at one of \(\det(I-zP_s)\) is \(-2H\) for a full cycle and zero otherwise, by its factorization into \(1-z^d\) over cycle lengths d. Hence the conditional probability of a full cycle is \(1/(2H)\), independently of \(\tau_1\). Since \(\tau_1\) was uniform before this restriction, the claim follows.

It remains to sum \(n^{\#\text{components}}\) over all matchings against the fixed \(\tau_0\). Remove one designated \(\tau_0\)-pair. If matched to itself, its removal costs one component. Otherwise join its two partners by a new edge; this preserves the component count. Each matching on the smaller set has precisely \(2(H-1)\) preimages of the latter kind, by choosing and orienting an edge to splice. The unnormalized polynomial is therefore multiplied at stage H by \(n+2(H-1)\), starting with 1 at the empty matching. Division by \(n^H\) proves (B9).


## B6. Colored real Ginibre words and arbitrarily many clock cycles

The value in (B9) is a **known real Ginibre moment**, not a new evaluation of that moment. See S.-S. Byun and P. J. Forrester, [*Spectral moments of the real Ginibre ensemble*, §1.2, equation (1.7)](https://link.springer.com/article/10.1007/s11139-024-00879-6), *Ramanujan Journal* **64** (2024), 1497–1519, which credits Forrester–Rains and Sommers–Khoruzhenko (both 2009). Divide their variance-one matrix by \(\sqrt n\) to obtain (B9). Section B5 supplies a direct determinant-and-pairing argument here. The point of (B1) is the identification, including a relative error uniform in the order, of a **Boolean selected sector of a deterministic unitary dynamics** with Gaussian moments. No claim that the physical operator is Ginibre is intended.

In fact the comparison needs neither equal lengths nor a single clock. Let \(\sigma\) be any permutation on the R blocks, describing their cyclic succession on a collection of disjoint clocks. Give each block a color \(c_i\), requiring equal colors to have equal lengths (for instance use the lengths themselves). Require the rearrangement \(\alpha\) in B1 to preserve colors but permit it to move between clocks. The selected sum \(B_\sigma\) is defined in the product
\[
              \prod_{C\ {\rm cycle\ of}\ \sigma}
                    \left(|\operatorname{Tr}U_N^{m_C}|^2-1\right),
              \qquad m_C=\sum_{i\in C}\ell_i ,
\]
by summing the product of the native nonzero-word weights only once when such an \(\alpha\) exists. For each color independently take a real \(n\times n\) matrix \(G_c\) of independent centered Gaussian entries of variance \(1/n\). Put
\[
 \mathcal Z_\sigma =
     \mathbb E\prod_{C\ {\rm cycle\ of}\ \sigma}
                           \operatorname{Tr}\!\prod_{i\in C}^{\to}G_{c_i}
      =\sum_{\substack{\pi\ {\rm perfect\ matching}\\ c_{\pi i}=c_i}}
           n^{\#\operatorname{components}(\pi\cup\sigma\pi\sigma^{-1})-R/2}.
                                                                         \tag{B11}
\]
The order in each trace follows \(\sigma\). For any fixed \(K,A_0>0\), if \(R\le N^K\) and \(L\ge C_{K,A_0}\log N\), then
\[
                \boxed{\quad |B_\sigma-\mathcal Z_\sigma|
                                 \le N^{-A_0}\mathcal Z_\sigma .\quad}    \tag{B12}
\]
No further assumption on the individual clock lengths is needed for this comparison. For odd R or impossible color multiplicities both sides vanish.

Indeed use separate auxiliary sign-pair variables for distinct colors. In (B4) replace \(b_{i+1}\) by \(b_{\sigma i}\); each b now denotes the preceding end letter on its own clock. The good starts can still be summed independently by column unitarity, even on single-block cycles: the minimum lengths are at least two and the two endpoint positions are distinct. Thus (B5)–(B6) hold literally with the new \(\sigma\). The multiplicity estimate uses only \(R\le N^K\), so summing it proves (B12) for the displayed matching sum. To identify (B11), expand the traces with one index \(x_i\) per position: the i-th entry has ordered indices \((x_i,x_{\sigma i})\). The Gaussian product formula pairs equal-colored entries with covariance
\[
 n^{-1}\mathbf1_{\{x_i=x_{\pi i}\}}
         \mathbf1_{\{x_{\sigma i}=x_{\sigma\pi i}\}},
\]
by expanding the Gaussian generating function \(\exp(\tfrac12\sum_{ij}\operatorname{Cov}(Y_i,Y_j)t_it_j)\) at the product of the distinct formal variables. Thus the two endpoint matchings contribute exactly the same number of choices as in the sign-constrained problem: equality replaces sign reversal without changing the n choices per even cycle. This proves (B11) and the assertion.
