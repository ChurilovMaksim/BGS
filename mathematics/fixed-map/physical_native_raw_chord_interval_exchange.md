# Boolean interval exchanges in the native second moment: seam cancellation

12 December 2026. Proof for independent audit. Use S = **raw_dihedral_second_moment** (especially S3's doubled forest), G = **raw_uniform_chord_gap**. The result below is on the *unweighted* original trace square, without any boundary or phase average. It is a selected-sector result. Multiplicity at the cuts is important: adding individual signed asymptotics does **not** prove the Boolean theorem.

## I1. Result

Let \(Q'\) be the unitary Weyl transfer restricted to the \(n=N^2-1\) nonzero labels \(D_N\), as in S. Put \(P=|Q'|^2\) entrywise. We use only
\[
 Q'_{-r,-s}=\overline{Q'_{r,s}},\qquad
 \|P-{\bf1}{\bf1}^*/n\|\le\delta<1,\qquad
                  \max_{r,s}P_{r,s}\le\gamma<1.                    \tag{I1}
\]
The first identity is exact in the centered odd Weyl convention; the two uniform gaps are G1 and Y3. Thus the proof also works for any alphabet with a fixed-point-free sign involution and (I1). For rooted words write
\[
 A(u)=\prod_{j\bmod m}Q'_{u_{j+1},u_j},\qquad
                  |\operatorname{Tr}U_N^m|^2=1+\sum_{u\in D_N^m} A(u).
\]
The isolated zero chord is **not** in any sum below.

Use arbitrary permutations \(\alpha\) of the m cyclic dates. An arc means a maximal run of a constant offset \(d(j)=\alpha(j)-j\bmod m\). With nonconstant offset, the images of these half-open arcs tile the circle in some order by translations. Let \(\mathcal P_{B,L}\) consist of **all** nonconstant-offset permutations with at most B arcs and each arc of length at least L. A match means
\[
                    u_{\alpha(j)}=-u_j\quad\text{at every date}.             \tag{I2}
\]
Impose this requirement for *at least one* permutation, counting each word once. Uniformly for \(m\asymp N,\ 2\le B\le m,\ 10\le L\le m\),
\[
 \boxed{\displaystyle
 \left|\sum_{u:\ \exists\alpha\in\mathcal P_{B,L}\ {\rm matching}} A(u)\right|
                    \le N^{C B} e^{-c L}.}                                 \tag{I3}
\]
Constants depend on the gap and the fixed clock band. In particular the right side is \(O(e^{-c'L})\) for \(L\ge C_0 B\log N\) with \(C_0\) sufficiently large. The bound holds unchanged if **only involutions** are permitted. One may also restrict to any set of allowed nonconstant cyclic offset lists \((d_1,\ldots,d_k)\) independent of the cut positions and lengths (always using maximal arcs).

If all constant offsets other than zero are admitted too, the signed value becomes
\(\mathbf1_{\{2\mid m\}}+O(N^{CB} e^{-cL})\).
With the zero chord also restored the full selected sector therefore gives
\(1+\mathbf1_{\{2\mid m\}}+O(N^{CB} e^{-cL})\).
In particular one can include **all** interval exchanges with minimum arc length \(L\ge C_1\sqrt{m\log N}\), with no count cutoff beyond the automatic \(B\le m/L\). This leaves unconstrained histories outside the selection; it does not evaluate their contribution or imply any spacing law.

## I2. Distant overlaps and close exchanges

Use Hamming distance \(d_H(\alpha,\beta)\) on the time maps. A match excludes every fixed date because the letters are nonzero and the sign involution is free. In fact all time cycles in a match have even length.

For any pair of matching maps at distance D, the graph of mandatory links has at most \(v\le m/2-D/4\) components: each component has at least two dates, each is a union of even cycles of the first permutation, and at each disagreement the component has at least four dates (two distinct neighbors). Except at the at most B arc ends, the unit step \(j\to j+1\) has a distinct partner \(\alpha(j)\to\alpha(j+1)\) between the same quotient vertices. S3 therefore bounds the **absolute** mass of this overlap by
\[
                         n^{1+B}\gamma^{D/4}.                              \tag{I4}
\]
This argument includes constant-offset maps and is valid with \(\beta=\alpha^{-1}\). The inverse of any permitted exchange has the same arc count and minimum length, since its offsets on the image intervals are the negatives of the original ones. Adjacent image arcs cannot have the same inverse offset, or their original arcs would also have been adjacent with equal offset.

Here is an elementary matching of seams. Suppose two maps have maximal arcs of lengths \(\ge L\) and \(D<L/10\). Take one agreeing date in each arc of the first. Consecutive chosen dates carry distinct offsets, so the second map has at least as many arcs, hence the same number by symmetry. There is exactly one boundary between each consecutive pair in both lists. Thus the two offset lists agree cyclically, and if the first starts its arcs at \(s_i\), the second starts at \(t_i=s_i+\Delta_i\), with
\(\sum_i|\Delta_i|=D\): the disagreement in each gap is exactly the interval between the two boundaries. These comparisons use the short integer lifts of the shifts, with indices cyclic. If just one map is constant the distance is at least L.

We can now reduce the full union to involutions up to absolute error \(N^{CB}e^{-cL}\). If \(d_H(\alpha,\alpha^{-1})\ge L/10\), use (I4), since (I2) automatically holds for the inverse too. Otherwise apply the matching of seams to \(\alpha\) and \(\alpha^{-1}\). For a nonconstant offset list \(d_i\) and starts \(s_i,t_i\) as above, \(\alpha\) sends arc i onto arc \(\pi i\) of its inverse; thus
\[
 s_i+d_i=t_{\pi i},\qquad s_{i+1}+d_i=t_{\pi i+1},\qquad
                       d_{\pi i}=-d_i \pmod m .
\]
Here and below \(\pi i+1\) means \((\pi i)+1\). In fact \(\pi^2=1\): applying the start equation twice makes \(s_{\pi^2 i}\) lie within \(2D\) of \(s_i\), hence they coincide. A fixed arc would have \(2d_i=0\) and \(d_i=\Delta_i\) of magnitude \(<L/10\), forcing a fixed date, excluded above. The same equations now yield \(\Delta_{\pi i}=-\Delta_i,\ \Delta_{\pi i+1}=-\Delta_{i+1}\). Replace the starts by
\[
                      s_i'=s_i+\lfloor\Delta_i/2\rfloor .
\]
All intervening lengths are still at least L since the midpoint differences were, and L is integral. Both new endpoints translate exactly to those of the paired arc: for example
\(\lfloor\Delta_i/2\rfloor+\Delta_{\pi i}=\lfloor\Delta_{\pi i}/2\rfloor\).
The new map is an involution with the same offset list, and at each date equals either \(\alpha\) or \(\alpha^{-1}\). It therefore matches the very same word. This proves the reduction since the total number of maps is at most \(m^{2B+2}\), by specifying cuts and offsets.

## I3. The seam identity for an individual involution

For a nonconstant involutive exchange without fixed dates, each arc is translated onto its paired arc; this follows as above with \(\alpha=\alpha^{-1}\). Denote its fixed-point-free arc involution by \(\pi\), let there be \(2h\) arcs and let \(\sigma(i)=i+1\) on them. The involution \(\rho=\sigma\pi\sigma^{-1}\) describes the pairing of **ends**, indexed at the following seam. Write
\[
 a_i=u_{s_i},\qquad b_i=u_{s_i-1},\qquad
               a_{\pi i}=-a_i,\qquad b_{\rho i}=-b_i .
\]
Internal transitions on each arc multiply their complex conjugates on the partner, so summing the strict interiors gives the exact identity, for every test \(F(b)\),
\[
 \sum_{u:\,\alpha\ {\rm matches}} A(u)F(b)
 = \sum_{\substack{a_{\pi i}=-a_i\\ b_{\rho i}=-b_i}}
       F(b)\prod_i Q'_{a_i,b_i}
       \prod_{\{i,\pi i\}} (P^{\ell_i-1})_{b_{i+1},a_i}.                  \tag{I5}
\]
Here \(\ell_i=s_{i+1}-s_i\) in positive cyclic length; either representative of each pair can be used. If \(|F|\le1\), replacing each power by the rank-one uniform matrix costs at most \(h n^{2h}\delta^{L-1}\) by telescoping and trivial summation over the \(n^{2h}\) endpoint choices. In the leading term sum the start letters first. By (I1) and column unitarity,
\[
 \sum_a Q'_{a,b_i} Q'_{-a,b_{\pi i}}=
                    {\bf1}_{\{b_{\pi i}=-b_i\}} .
\]
Consequently the leading term is exactly
\[
                     n^{-h}\!\!
       \sum_{\substack{b_{\rho i}=-b_i\\ b_{\pi i}=-b_i}}F(b).             \tag{I6}
\]
For \(F=1\) this is \(n^{c(\pi)-h}\) where \(c(\pi)\) counts connected components of the two perfect matchings \(\rho,\pi\): their union consists of even alternating cycles, counting doubled edges. In the maximal-arc convention a doubled edge is impossible, since \(\pi(i+1)=\pi(i)+1\) would give equal offsets on two consecutive arcs. Thus \(c(\pi)\le h/2\). Individual schemes generally have a nonzero polynomial main term.

## I4. Canonical witnesses, without overcounting

For a matching involution of I3, a downward move is the following operation. Choose a nonzero list \(e_i\in\{0,1\}\), constant on every connected component of \(\pi\cup\rho\), and replace
\[
                    s_i\longmapsto s_i-e_i .
\]
Allow the move geometrically if every new length \(\ell_i+e_i-e_{i+1}\) is at least L. Indeed translating each arc by its same offset still maps both endpoints to those of its paired arc, so this is again a permitted involution with the same maximal offset list. The all-ones move is always allowed geometrically. A move preserves the match on the given word **exactly** if
\[
                     b_{\pi i}=-b_i\quad\text{whenever }e_i=1.             \tag{I7}
\]
In fact the changed positions are precisely \(s_i-1\) with \(e_i=1\), newly translated to \(s_{\pi i}-1\). No condition at any other letter is needed.

Call a matching involution a *canonical witness* if no geometrically allowed downward move preserves the match. The indicator of this extra condition is a function F of **b alone**. In (I6) every term now vanishes, because the all-ones move succeeds whenever all the displayed end-letter equations there hold. The signed mass of the canonical witnesses for this particular map thus costs at most \(h n^{2h}\delta^{L-1}\). This exact zero of the leading term is the mechanism of Boolean cancellation.

Two different canonical witnesses for one word must be at Hamming distance at least \(L/10\). Otherwise match their seams as in I2. Their pairing \(\pi\) is identical: for example, the image of a middle date in arc i is the corresponding middle date in arc \(\pi i\), strictly inside the same arcs for the second map. Thus \(\Delta_i\) is constant on each component of \(\pi\cup\rho\), by the start and end equations. If some \(\Delta_i<0\), take \(e_i={\bf1}_{\{\Delta_i<0\}}\). This is a geometrically allowed move from the first map: on a tight arc \(\ell_i=L\) the length bound of the second requires \(\Delta_{i+1}\ge\Delta_i\), so \(e_{i+1}\le e_i\). On every shifted seam the second map performs the new match at \(s_i-1\), giving (I7). This contradicts canonicity. If a shift is positive, reverse the two witnesses.

Finally, a word admitting a nonconstant matching involution but no canonical witness must admit two such involutions at distance \(\ge L/10\). Otherwise follow successive successful downward moves starting from any one of them. All starts stay within distance \(<L/10\) of the corresponding initial seams, by I2 and the assumption. These correspondences cannot switch during a one-site move since the initial seams are at least L apart. In the resulting fixed short lifts the sum of all shifts strictly decreases at each step and is bounded below. Thus the process stops, a contradiction. There is no choice of a preferred cyclic origin in this argument.

Outside the distant-pair exception, the Boolean indicator is therefore exactly the sum of canonical-witness indicators. The exception has absolute mass bounded by \(N^{CB} e^{-cL}\) by (I4) and the map count in I2. Even multiplying this by the total number of maps to cover multiplicities preserves a bound of this form. Sum the canonical estimates of I3–I4 and use the preceding reduction to obtain (I3).

## I5. Global rotations

For a constant offset \(\ell\ne0\), if its order exceeds two then all components have size at least three and S3 gives exponential suppression in m. The order-two match, available for m even, contributes
\(\sum_r(P^{m/2})_{-r,r}=1+O(n\delta^{m/2})\).
Any overlap with a nonconstant exchange costs (I4) with \(D\ge L\), by I2. This proves the assertion with rotations included. The same argument at odd m is vacuous on the nonzero labels since (I2) has only even cycles.

**Scope.** The sign translation in (I2) is imposed exactly at every date. The proof uses maximal constant-offset arcs of the *time map*, not maximal matching runs of a fixed word against a chosen shift. No sum of overlapping schemes is substituted for their union. There is no estimate on the histories that admit no such exchange, or on those requiring arbitrarily short arcs.
