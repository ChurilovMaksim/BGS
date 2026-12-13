# A strict global entropy gap beyond the square-root ranks

12 December 2026. **Working proof for independent audit.** Use D = **bgs_20261212_dense_phase_square_root_triples.md**, C,Q,H,N,F,E there. All radii below are fixed \(R/\sqrt N\), \(m\asymp N\), in the same literal physical model. The gap below is deliberately nonoptimized; the point is to pass the exponent \(1/3\) **strictly**.

## G1. Statement

There is a constant \(\eta>0\) such that, for all sufficiently large odd N and all
\(\sqrt m/(\log m)^5\le k\le m\),
\[
                   U_k\le m^{(1/3-\eta)k}.                  \tag{G1}
\]
As always \(U_k\) is the sum of absolute physical pair weights over the exact minimum k, counting each pair only once. The estimate in fact bounds the mass of distinct pairs admitting an alignment of k **maximal** consecutive strings (so its permutation has no fixed points). No cutoff on the individual lengths of strings is part of this assertion. Factors \(m^{O(1)}(C\log m)^{Ck}\) are \(m^{o(k)}\) uniformly throughout.

Suppose to the contrary that along a sequence
\[
          \log_m U_k\ge(1/3-o(1))k,\qquad
          \alpha=\log_m k\longrightarrow\alpha_*\in[1/2,1].
                                                               \tag{G2}
\]
Write \(D=\log m\), \(J=\lceil AD\rceil\), \(s=1-\alpha\). Use fixed-source weights \(\rho(x)=e^{-S_m\phi(x)}\). Throughout the range the aligned pair modulus is bounded by \(C^k\rho(x)\), and the aligned expansion totals on any individual string differ by \(O(1/\sqrt m)\), by H3. All actual geometric roots can be counted with the single-seam Gibbs bound of F §F3(3), without multiplying an additive coding error by an unrestricted number of layouts.

## G2. The intermediate ranks force \(\alpha_*\ge 2/3\)

Assume \(\alpha_*<2/3\); in particular \(kJ=o(m)\) and \(k\log m=o(m)\). Follow D2–D6, without requiring terminality or primitivity, with the following details of the normalization. Use the comparison scale \(m(m/k)^{k/2}\), replace all precise single-cycle volumes by the forest estimates, and allow \(C^k\) throughout. Ignore the connectivity requirement in the layout upper count, costing at most a polynomial. Indeed \(m\binom mk\) layouts and origins and the \(k!\) label assignments together cost at most \(m^{k+1}\). After normalization they supply at most \((km)^{k/2}\), as used in D2. For untouched cycles of total size L, the crude independent area factors \(C^z m^{1-z}\) per cycle and the cycle-count factorials thus give at most
\[
 C^L (k/m)^{L/2}
          \sum_{0\le r\le L/2}\frac{m^r}{r!}\le C'^k
\]
by the ordered composition bound and \(m^r/r!\le e^k(m/k)^r\). Keep the touched components as an ordered list, overcounting if necessary. Observation and expansion errors \(C^k\) and \(C^B\) are harmless, including the \(O(B/\sqrt m)\) additive discrepancy of the bridge expansion totals in D5; their exponentials cost only \(C^B\).

Write \(B,t,n,p,u,w,a\) as in D. Every touched component has weight at most \(m^{(\alpha-1/2+o(1))B}\). For \(B\le m^{.01}\), use D2; the residual after dividing by this power is at most
\[
               (CJ)^B m^{1-u-\alpha B/2}\,t!/p! .
\]
This is \(m^{o(B)}\) or smaller: for \(B=2,3\) we have \(u=1\), for \(B=4\) the factorials are bounded, and otherwise \(t!\le m^{.01 B}\). For larger B and \(p\ge t\) this same bound suffices. Otherwise the square of the smaller weight in D6, **before** replacing B by \(\sqrt m\), is at most
\[
 (CJ)^{4B}(k/m)^B\,B^{B-n+w-a-p}m^{(n+p)/2-w+a}
 \le (CJ)^{4B}m^{(2\alpha-1)B+(1/2-\alpha)(n+p)+(1-\alpha)(a-w)}.
\]
Here \(B\le k,\ B-n+w-a-p\ge0,\ a-w\le1\); since \(B>m^{.01}\), this is the required bound. The sum over size and index lists adds at most \(m^{o(k)}\) as in D. Consequently
\(\log_m U_k/k\le\alpha/2+o(1)\), contradicting G2. Thus \(\alpha_*\ge2/3\).

## G3. Charging a jump by the cheaper of degree and expansion

For each source cut \(a_i\) with successor gap \(\ell_i\), let
\[
 \theta_i=D^{-1}S_{\ell_i}\phi(x_{a_i}),\quad
 M_i=\#\{j:d(x_{a_i},x_{a_j})\le 5R/\sqrt N\},\quad
 d_i=\log_m M_i,\qquad
 r_i=\min(\theta_i,d_i)+s\,1_{\{\theta_i\ge1\}}.
\]
Only **cut** positions enter \(M_i\). In particular \(0\le d_i\le\alpha\), \(0\le r_i\le 1\), \(r_i\le\theta_i\). Call strings with \(\theta_i\ge1\) long in this and the remaining sections. The layout count, at n long strings, is at most
\[
        m^C(CD)^k\,m^n/n!\le m^{sn+o(k)}.
\]
Specify all short lengths (at most \(D/\log5\)), their places, an initial cut, then compose the remaining time into n parts; the same estimate covers \(n=0\). We may fix the long flags, the integer bins of \(d_iD,\min(1,\theta_i)D\), and any one-bit choices below, at total cost \(m^{o(k)}\). In particular r is determined to error \(O(1/D)\) per index.

For each fixed source and layout the number of distinct targets is at most
\[
                   m^{\sum_i\min(d_i,\theta_i)+o(k)} .          \tag{G3}
\]
Retain a source string if \(d_i\le\theta_i\), omitting the others. If none is retained, the whole target has expansion \(\le D\sum_i\theta_i+Ck\) and F §F3(4) suffices. Otherwise prescribe one fixed retained string's target start, the degree bins of the retained starts in target order, and the lengths and integer expansion bins g of all bridges of consecutive omitted strings. The sums of these lengths and bins are \(O(kD)\), so weak composition and bin counts cost \(m^{o(k)}\). The total of their g's is at most \(D\sum_{\rm omitted}\theta_i+Ck\) by H3, irrespective of the omitted order.

From a known retained predecessor the bridge begins within \(C/\sqrt m\) of the corresponding source end, by one forward step. For fixed bridge length L and g, cover the possible target segments (including their final positions) by at most \(C e^g\) classes of diameter \(2R/\sqrt N\) in the maximum distance over dates \(0,\ldots,L\). Indeed take a maximal \(R/\sqrt N\)-separated set in that metric. The Bowen balls of half that radius are disjoint, each of area at least \(c m^{-1} e^{-g}\), and all lie in a single initial ball of area at most \(C/m\). The small-radius Bowen lower bound here follows just as in H §H2: take the local stable length \(c'/\sqrt m\) and unstable length \(c'e^{-g}/\sqrt m\), use uniform transversality, bounded distortion and the frame estimate in F §F3(2). Alternatively a coordinate parallelogram via the local bracket gives the same area. This includes L zero. Only genuine target segments need be covered.

In one such class all candidate next retained cut positions are at pairwise distance at most \(4R/\sqrt N\) by their initial hits. Thus their number is at most \(e^{d_i D+1}\) given the next degree bin. This argument codes the entire bridge to expansivity accuracy **and** identifies its following retained label. Continuing around the target and bounding the multiplicities by their products proves G3; extra choices for the initial label and the origin are at most polynomial. Two targets with the same record follow the same retained source strings and have close bridge segments at all other dates, so coincide by expansivity. There is no count of all permutations of the omitted strings.

## G4. Source occupancy with overlap

Call a label observable here if \(d_iD\ge\lceil\sqrt D\rceil\) (use the integer bin). For each observable degree bin, the positions of all its labels lie in a union of at most \(Ck e^{-d_iD}\) comparable grid cells of side \(\asymp1/\sqrt m\). Indeed one of the boundedly many neighboring cells has at least \(c e^{d_iD}\) cut positions in it; take all such crowded cells and their bounded neighbors. Enlarging by a fixed multiple of \(1/\sqrt m\) changes only constants. The number of possible lists of unions is
\[
                 \exp\!\big(O(D^2 k e^{-\sqrt D})\big)=m^{o(k)} .
\]
Each enlarged union has area \(\le C m^{-(s+d_i)}\).

Prescribe these unions and any subset I of observable labels. Write \(i'\) for the next selected index around the circle and \(g_i=\sum_{j=i}^{i'-1}\theta_j\) with cyclic convention. The source \(\rho\)-mass for this prescription and layout is at most
\[
                 m^{o(k)-\sum_{i\in I}(s+d_i)
                                +\sum_{i\in I}(1-g_i)_+}.        \tag{G4}
\]
For clarity, the empty set yields the trivial bound. For a nonempty set use H4's stopping words about the selected cuts of expansion \(D/2+O(1)\) on each side. Each independent word union pays its enlarged area since its center varies by \(O(m^{-1/2})\). Concatenate the words in order with the overlap multiplier in D4: a consecutive overlap has expansion at most \(D(1-g_i)_++O(1)\), and monotone stopping endpoints ensure no extra cost from multiple overlap. The prescribed bins suffice since the positive-part loss only uses \(\min(1,\theta_i)\); the total rounding error in the exponent is \(O(k)\). One can cut the period at a fixed seam and extend each geometric coding word by \(CD\) at both ends as in H4, costing \(m^C\) and dropping the seam overlap in the upper estimate. This avoids all additive errors even for k comparable to m. The disjoint variable stopping cylinders justify summation in this estimate as in D4.

There are only \(m^{o(k)}\) bin and union prescriptions. Along a sequence as in G2 take one carrying at least \(m^{(1/3-o(1))k}\) weight. Layouts can still vary with the fixed bins; summing their upper count already supplied \(sn\) in \(\sum_i r_i\). Equations G3–G4 and \(s+d_i\ge r_i\) imply for **every** such I
\[
 \begin{split}
 (1/3-o(1))k
   &\le \sum_i r_i-\sum_{i\in I}(s+d_i)
                              +\sum_{i\in I}(1-g_i)_+\\
   &\le \sum_i r_i-\sum_{i\in I}r_i
                       +\sum_{i\in I}(1-\sum_{j=i}^{i'-1}r_j)_+ .
 \end{split}                                                     \tag{G5}
\]
The inequality is uniform in subsets. If necessary choose any one realization of the bins to write its exact \(d_i,\theta_i,r_i\); replacing these by any other realization changes each displayed bound by \(O(k/D)\), since sums inside successive gaps are disjoint and only truncated expansions matter.

## G5. A cyclic inequality and its equality case

Call the rightmost expression in G5 the cost. We can leave some labels unselected and delete them from the circular list, paying at most their total r in addition to the cost on the shorter list: deletion only makes the positive parts larger. On the retained list partition into consecutive tiles, selecting the first index of each. The cost of a tile starting at i is exactly
\[
                       \max(1,\sum_{\rm tile}r)-r_i .
\]
One can always use the empty selection instead. In particular a singleton costs \(c_i=1-r_i\) and a doubleton \(i,i+1\) costs \(\max(c_i,1-c_{i+1})\).

For any circular list of length L with \(1/3\le r_i\le1\) one may achieve cost \(\le L/3+O(1)\). To verify this, start from singletons. Joining adjacent singletons with positive saving gives a possible saving on the edge \(i,i+1\) of
\[
      g(c_i,c_{i+1})=(c_{i+1}-(1-c_i-c_{i+1})_+)_+ .
\]
On cutting the circle at one edge and taking the better of the two alternating edge matchings we realize at least half the sum of g over all edges minus a constant. Thus an upper cost is
\[
 \frac12\sum_i\left[c_{i+1}+\min(c_{i+1},(1-c_i-c_{i+1})_+)\right]+O(1)
       =L/3-\frac12\sum_i f(c_i,c_{i+1})+O(1)
\]
where on \(0\le x,y\le2/3\)
\[
        f(x,y)=2/3-(2x+y)/3-\min(y,(1-x-y)_+)\ \ge 0.           \tag{G6}
\]
The inequality follows by splitting at \(x+y=1\) and \(x+2y=1\). Equality requires \(x+2y=1\) or \(x=y=2/3\).

Moreover, if \(L\le k\to\infty\) and every choice on this list has cost \(\ge L/3-o(k)\), then
\[
                        \sum_{i=1}^L |r_i-2/3|=o(k).           \tag{G7}
\]
For a proof one can pass to subsequences with \(L/k\) bounded below, the other case trivial. The average of f tends to zero. Any subsequential weak limit of the empirical consecutive-pair law has equal first and second marginals, and is supported on the equality set of G6. On the line \(x+2y=1\) one has \(|y-1/3|=|x-1/3|/2\), while at the other equality point these distances coincide. Equality of the integrals forces support on just the two points \((1/3,1/3),(2/3,2/3)\). Rounding every r to the nearer of \(1/3,2/3\) therefore incurs total error \(o(k)\), and the rounded list has only \(o(k)\) transitions. Any fixed tiling cost changes by at most twice that sum of rounding errors. Use triples on each run at \(1/3\), with at most two leftover singletons per run, and singletons at \(2/3\). Three entries at \(1/3\) cost only \(2/3\) together instead of one. The assumed lower bound thus forces only \(o(k)\) entries at \(1/3\), proving G7.

Apply this to G5. First delete all unobservable labels, and all observable ones with \(r_i<1/3\). The unobservable ones have \(r_i\le1/3+o(1)\) since \(\alpha_*\ge2/3\). The cost estimate on the remaining list and G5 then imply
\[
              \sum_{\rm deleted}(1/3-r_i)_+=o(k).
\]
Restore the observable deleted labels, clamping them up to \(1/3\). This changes every possible cost on the observable list by \(o(k)\), by the same disjoint-gap argument. Since the unobservable labels can still be deleted while paying at most \(1/3+o(1)\) each, G7 applies to the whole observable list. Hence
\[
 \sum_{\rm observable}|r_i-2/3|=o(k),\qquad
           \#\{i\text{ unobservable and short}\}=o(k).            \tag{G8}
\]

## G6. The remaining equality regime is impossible

Use H4 globally at \(T=D\), counting full alignments with multiplicity here. At p permutation cycles their number per layout apart from the origin is at most \(2^k k!/p!\). Thus summing over \(p\le k/2\), with the same fixed bins, gives
\[
          (1/3-o(1))k
          \le \alpha k+s(n+k/2)-\sum_i\min(1,\theta_i)+o(k).     \tag{G9}
\]
Indeed the layouts cost \(sn\), permutations at most \(\alpha(k-p)\), the root tilts pay p, and all cut tilts pay the subtracted sum, in logarithms to base m. G8 and \(\theta_i\ge r_i\) give
\[
 \sum_i\min(1,\theta_i)\ge n+\tfrac23(k-n)-o(k).
\]
Consequently the right side of G9 divided by k is at most
\[
          (\alpha-2/3)(1-n/k)+(1-\alpha)/2+o(1).
\]
For \(2/3\le\alpha_*\le1\) this reaches \(1/3\) only if \(\alpha_*=1\) and \(n=o(k)\). Equality also forces \(\sum_{\rm short} |\theta_i-2/3|=o(k)\), by the lower bound from G8 and the matching upper bound from G9. Finally all but \(o(k)\) labels have \(d_i\ge .65\) since \(d_i\ge r_i\) on short strings.

In this last regime there are \(m^{o(k)}\) layouts and lists of unions. All dates with \(d_i\ge .65\) lie in the same fixed enlarged union of cells of area \(\le m^{-.65+o(1)}\) for each such prescription, by G4; include the neighboring cells at a fixed multiple of the radius. The concentration holds at the corresponding **target** starts as well, since these are true hits. In each order, source and target, all but \(o(k)\) starts are in this union and are flanked on both sides by short strings of expansion at least \(.59D\). This is invariant under any reordering up to \(o(k)\) exceptions, by H3. In each order select \(k/2-o(k)\) such starts with no two adjacent in that order, for instance by using alternate indices and discarding failures and one wrap-around index. Their stopping windows with pads \(D/2+O(1)\) are disjoint and avoid the long intervals. In fact each pad fits strictly inside its adjacent string; at nonadjacent selected starts no string need carry two pads. The source \(\rho\)-mass is thus at most
\[
                         m^{-.325k+o(k)}                         \tag{G10}
\]
by G4.

For fixed x and layout prescribe the placements of the long strings on the target, at most \(m^{O(n)}=m^{o(k)}\) choices. Also prescribe the **set of dates** selected in the target order, not their labels, at cost at most \(\binom m j=m^{o(k)}\) for \(j=k/2-o(k)\), since \(\log_m k\to1\). The \(\rho(y)\)-mass of such targets is at most
\[
   m^{-.325 k+o(k)}\exp\left[-\sum_{\rm long}D\theta_i\right].
\]
Indeed a disjoint stopping window pays the area of its enlarged union. On each long interval y tracks a fixed source segment to \(O(1/\sqrt m)\); summing the Markov words meeting that test bounds its independent area mass by \(C e^{-D\theta_i}\) using the fixed-small-tolerance Bowen estimate of H. Multiply these disjoint interval bounds via F §F3(3), with the same stopping-cylinder argument as in D4. No precision in the target on any leftover dates is required. All coverings and codings can be made for the actual periodic roots including geometric boundary cases.

Now \(S_m\phi(y)\le\sum_{\rm long}D\theta_i+(2/3+o(1))kD\) by H3 and the short-sum identity. Thus the total **number** of possible targets for each source and fixed layout is at most \(m^{(2/3-.325+o(1))k}\). Combining with G10 gives exponent at most \(2/3-.65+o(1)\), strictly below \(1/3\). This contradicts G2 and proves the uniform strict gap G1.

The proof gives existence of a gap without assigning it a numerical size. G1 is an absolute bound at high minimum rank; it is not a statement about the phase of those ranks or the signed unit-fugacity sum.
