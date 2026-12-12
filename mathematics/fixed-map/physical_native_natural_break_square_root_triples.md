# A sharp triple crossover for the actual minimum, up to the square-root scale with logarithmic clearance

12 December 2026. **Working proof for independent audit.** Uses C = **bgs_20261212_dense_phase_critical_triples.md**, Q, N, H there and the elementary stopping comparisons in F = **bgs_20261212_dense_phase_all_run_fugacity.md**, §F3. The arithmetic replay **bgs_20261212_critical_run_replay.py** independently checks the finite connected-order formulas from C, not these asymptotic estimates.

## D1. Statement

At every fixed radius in C, allow **any growing** rank
\[
                  k\to\infty,\qquad k\le \sqrt m/(\log m)^5.
\]
The following assertions are uniform in this sense. With precisely the normalizations of C1,
\[
        U_k=(1+o(1))\,\mathcal B_k\,\mathcal E_h(\lambda_k).
                                                               \tag{D1}
\]
With conditional probability \(1-o(1)\) the ordered pair of roots admits a unique **terminal** rank-k alignment. Its cut cycles consist only of dimers and triples. The number q of triples has, up to \(o(1)\) in total variation, the Poisson law of mean \(\lambda_k\) conditioned to \(q\equiv h=-k\bmod4\). Assign any exceptional pairs a cemetery value. The physical pair angle becomes uniform and independent of this count in the discrepancy sense of C1. In particular \(|T_k|/U_k=o(1)\). All assertions hold also on distinct primitive orbits.

Thus \(q=h\) with probability tending to one for \(k=o(N^{1/3})\), the nondegenerate conditioned Poisson law occurs at \(k\asymp N^{1/3}\), and \((q-\lambda_k)/\sqrt{\lambda_k}\) tends to a standard normal when \(k/N^{1/3}\to\infty\) inside this range. This does not evaluate the signed integral on its own smaller scale.

## D2. Relative enumeration

Put \(D=\log m,\ J=\lceil A D\rceil\) as in C. For \(k\le m^{1/20}\), Q already gives the reduction to long layouts and profiles of excess h, with relative error tending to zero. In Q6, the profile of h triples dominates all others as \(k\to\infty\), since each other profile has at most \(h-1\) nondimers and hence loses at least one factor of k by the same factorial and integral comparison. Thus the reduction below is needed only for \(k\ge m^{1/20}\).

Follow C2–C3 through the enumeration of components, with their original threshold \(100J\) in ordinary time. To retain the exact constant on **all** untouched triples use
\[
 \frac{\Gamma(k/2+1)}{n_2!}\le C(k/2)^{k/2-n_2}
\]
by integer products and at most one half step. After dividing by \(\mathcal B_k\) the untouched-triple factors are then **at most** \(\lambda_k^q/q!\), with only the single overall constant and the common \(1+O(k/\sqrt m)\) error. There is no \(C^q\) here. Untouched z-cycles for \(z\ge4\) retain the factors in C3, with total of their bases \(O(k^2/m)\). This follows by a geometric sum since \(k/m=o(1)\).

For a touched component write \(B,t,n=B-t,p,u\) as in C3. We include constants \(C^B\) freely on **this component only**. Recall:
* the \(t\) prescribed short successor edges cost at most \(4^B t!\) choices, and their layout factor from C3 is \((CJ/m)^t\);
* label assignment contributes \(1/B!\) after cancelling the common \(k!\); comparison to the dimer normalization contributes at most \(C^B(km)^{B/2}\);
* a full internal permutation with p cycles has at most \(2^B B!/p!\) choices.

When some large components are covered by target records rather than full permutations, ignore connectivity in the layout bound, paying at most one extra factor \(Ck\) **globally**, as in C4. We will use this only for \(B>m^{.01}\), where it is negligible. All further counts can be made for fixed choices of the actual layouts before the uniform bound on their number. The initial padded clusters are disjoint and separated as in C3, with one relative comparison to stationary draws. We may work on distinct targets in our upper bounds, since an absolute sum on pairs is at issue.

Set
\[
                 W_0=(CJ)^t C^B (k/m)^{B/2}t! .
\]
The ordinary forest estimate C4 after normalization is
\[
                    W_{\rm f}\le W_0\,m^{1-u}/p! .            \tag{D2}
\]
For \(B\le m^{.01}\) the sum of these weights is \(o(1)\). In fact \(B=2,3\) force \(u=1\); \(B=4\) costs at most \(C J^4 k^2/m=o(1)\); for \(B\ge5\), \(t!\le m^{.01 B}\) gives \(m^{1-.24 B}(CJ)^B\). For \(B>m^{.01}\) and \(p\ge t\), D2 alone again suffices, with bound \(m^{-cB}\). We treat all remaining large components below.

## D3. A second cut into clusters

For fixed component data allow the source itself to classify its strings by the actual expansion \(\Phi\) of H3. Retain all strings with \(\Phi\ge D/2\); call the others omitted. Every time-long string is retained. There are \(w\le t\) additional retained strings among the t initially short gaps. Split each original cluster at every such additional retained string, giving \(l=n+w\) refined source clusters. A refined cluster consists of an incoming retained end, the possibly empty list of omitted strings, and an outgoing retained start. Thus each has one incoming and one outgoing retained connection. Write \(G\) for the integer part of the sum of \(\Phi\) over the omitted strings of this component only. We can fix which strings are omitted and fix G, at cost at most \(C^B\) for \(B>m^{.01}\), since \(G=O(BD)\).

Joining by the original permutation edges and **only** the omitted successor edges now gives \(a\) connected subcomponents, with
\[
                              1\le a\le w+1.                  \tag{D3}
\]
The upper bound holds because only w edges were deleted from one connected component. Each subcomponent consists of whole refined clusters. Fix a also. These classifications may depend on the roots and alignment; all counts below are covers of the resulting classes, not independence assumptions.

For the chronological estimate use H4 with \(T=D/2\) inside the n independent original cluster draws as in C4. Unlike C6, include a tilt \(e^T\) **at every cluster's first label**. This does not cost an extra power: if that label is not first processed in its cycle, test against the fixed representative of its nearest earlier processed cycle label, with ball radius \(Cd e^{-T/2}\). There is no prefix in this fresh cluster yet, so its stationary probability is at most \(C d^2 e^{-T}\). Otherwise the tilt is paid as one of the p first occurrences. At every later cut in the cluster use exactly H4's overlap comparison with the gap just passed. The internal tilts supply \(e^{G}m^{w/2}\) up to factors \(C^B\), since replacing the true symbols by any stationary extensions changes each string sum by \(O(1)\). The first-label tilts supply \(m^{n/2}\). Therefore the necessary-test probability is at most \(C^B m^{(p-l)/2}e^{-G}\). With the full-permutation count, the component weight is at most
\[
              W_{\rm ch}\le W_0\,m^{(n-w+p)/2}e^{-G}/p! .     \tag{D4}
\]

## D4. Independent refined clusters, allowing overlap

For the alternative estimate, replace each original stationary cluster by independent draws on its refined clusters, padding the first and last cut of each refined cluster by expansion \(D/2\) on either side. This costs at most
\[
                              C^B m^{w/2}.                    \tag{D5}
\]
To see this use H4's stopping words, ending when the infimum of the potential sum reaches \(D/2\). Each pad has expansion \(D/2+O(1)\) on every realization, and fits inside the original J padding at the exterior ends. Consecutive refined clusters within an original one have adjacent cuts separated by \(\Phi\ge D/2\) on the true word, hence at least \(D/2-O(1)\) on any stationary extension. The overlap of their padded words thus has expansion at most \(D/2+O(1)\). Both left and right stopping endpoints are nondecreasing by positivity under extension. Joining the words in order, the new overlap with the union is therefore no larger than this consecutive overlap, even if several words meet. Gibbs concatenation at a gap costs a constant, and at an overlap costs at most a constant times the exponential of its expansion by cancellation of the common prefix. This proves D5 for a tuple. For each refined cluster separately the variable-endpoint cylinders being summed are disjoint by the stopping rule, so the estimate passes to unions and their independent product with no extra choices of lengths.

In each refined cluster the cut positions on any stationary extension are within \(C/\sqrt m\) of their true positions, by the two-sided expansion diameter estimate of H and F. It suffices below to impose enlarged necessary tests on those independent extensions. In particular every original permutation edge between refined clusters entails a source-only distance test at its marked cuts of radius \(C/\sqrt m\), by N5. The sum over all schedules of the initial geometric coding error remains exponentially small because \(k\log m=o(m)\).

## D5. Contracted target records

Omit the internal permutations of this component, contracting in the target every bridge of consecutive omitted strings between two retained strings, including length-zero bridges. This gives a bijection on its l refined clusters, mapping the incoming end of one retained string to the outgoing start after the bridge. Indeed, at a join the next starting label is obtained by applying the original permutation, and across an omitted string by applying a retained-in-the-graph short successor edge. These steps stay inside a single subcomponent; a closed all-omitted circuit is impossible by target connectivity. For each subcomponent \(i=1,\dots,a\), let \(B_i,l_i,r_i\) denote respectively its number of cut labels, refined clusters, and cycles of this contracted bijection.

The number of assignments of the l labelled clusters to an unordered partition into a such groups, with internal contracted permutations, can be counted by ordering the groups and dividing by \(a!\). For fixed sizes the assignment count is \(l!/\prod l_i!\), and the permutations cost at most \(\prod 2^{l_i}l_i!/r_i!\) by the ordered cycle count, allowing fixed points. For each group retain one less than \(r_i\) **original** spatial edges joining the contracted cycles into a tree. Such edges exist because the graph of original permutation edges on the refined clusters is connected in that group; the omitted successor edges are internal to these clusters. The number of choices of the extra spatial edges in group i is at most
\[
           \binom{B_i^2}{r_i-1}\le C^{B_i} B_i^{r_i-1}.
\]
Here \((B_i/(r_i-1))^{r_i-1}\le e^{B_i}\), with the zero case separate. Since \(B_i^{r_i}/r_i!\le e^{B_i}\), these choices cancel against the cycle factorials. Size lists and cycle counts add at most \(C^B\). Thus the enumerative factor is
\[
                            C^B\,l!/a! .                      \tag{D6}
\]
There is no hidden assignment cost for the original marked labels: all the refined clusters, with their entire lists of such labels, were fixed before this partition. Equivalently, an ordered enumeration including its choices of trees counts each unordered record at least \(a!\) times.

For each of the l target bridges record its integer length L and the integer part g of its target expansion sum. The sum of these lengths over the component is \(O(BD)\) and
\[
                             \sum g\le G+C
\]
since by H3 the sum of target expansions differs from the sum on omitted source strings by \(O(B/\sqrt m)\), and only the source sum was rounded down on the right. The number of possible lists is at most \(C^B J^{2l}\) by the two weak composition counts, since \((B/l)^l\le e^B\). No omitted-string order is recorded.

Here are the simultaneous coding and necessary-test bounds for one such bridge. At its start the target is within \(C/\sqrt m\) of the incoming cut position on the source (one forward step after the last hit), and at its end within that radius of the outgoing source cut. For fixed true source, take a forward pad from the first cut and a backward pad from the second, stopping at expansion \(D/2-C_0\) for a sufficiently large fixed \(C_0\), truncated at L. On those pads all possible targets track the given source segments at a fixed small tolerance by F §F3(2). If any dates are left between the pads, their expansion sum is at most \(g-D+C\); both pads reached the threshold and distortion is bounded. Record the intervening small Markov word. Its length is fixed by the source, L and the endpoint labels; its number of choices is at most
\[
                            C\exp((g-D)_+)
\]
by the Gibbs lower probability for each such word. This argument includes overlapping pads and empty bridges. Together with the retained strings themselves these records distinguish all genuine targets by expansivity. They work for several components simultaneously with the single global choice of target origin at a distinguished non-omitted string. The uncontracted transitions in the other components and the contracted bridge orders specify the order of all surviving strings, since every omitted string has both endpoint labels inside its own component.

When \(g<D\) one also has a necessary test with either-end conditional probability at most \(C e^{g-D}\) under D5's independent area. In fact split the target bridge at the first date at which its expansion reaches \(g/2\), or at zero if \(g=0\). Both halves have expansion \(g/2+O(1)\). Apply F §F3(2) from the endpoints, using the independent source representatives within \(C/\sqrt m\) of those endpoints. At the split the two corresponding source dates are within \(C e^{(g-D)/2}\), and their forward and backward half-expansions respectively are \(g/2+O(1)\). This is a source-only test: existence of such a split suffices. For either fixed endpoint there are at most a bounded number of possible split times by strict growth of its expansion sums, and L fixes the remaining time. For each such choice the other stationary cluster pays the stated area of a ball at a fixed date. This applies to nonloop edges; no loop test will be needed.

Inside each contracted cycle keep a spanning tree, omitting one edge. Across all cycles of group i, add the \(r_i-1\) original edges retained in D6. This is a tree on the \(l_i\) refined clusters. A retained bridge with \(g<D\) costs \(C e^g/m\) by the preceding test and the bounded word multiplicity. A retained bridge with \(g\ge D\) costs the same upper bound by word count alone. An omitted tree edge (one per contracted cycle) costs at most \(C e^g\) by its word count; the \(r_i-1\) added spatial edges each cost \(C/m\). We may integrate successively from leaves since every nontrivial test admits the bound in either orientation; when a high-g edge needs no test its word bound is scalar. The total, over all groups after fixing the discrete lists, is therefore at most
\[
                         C^B e^G m^{-l+a}.
\]
Crucially, a separate unconstrained factor per contracted cycle has been replaced by one per **connected subcomponent**.

Together with D5, D6, the length lists and the original \(1/B!\), the resulting weight is bounded by
\[
           W_{\rm tar}\le W_0\, C^B J^{2l}
                         \frac{l!}{B!\,a!}\,
                            m^{a-w/2}e^G .                    \tag{D7}
\]
When several components are present one can use the smaller of D4 and D7 separately for each. Indeed choose that method in advance for each fixed set of indices, including \(G,p,w,a\), using full permutations where D4 is used and target records where D7 is used. The independent original draws are on disjoint clusters, and the total test count is bounded by the product with one global target origin. Conditions involving any unknown internal permutation not encoded by a retained test can be dropped. The common layout upper bound without connectivity costs at most the one factor k already allowed.

## D6. Cancellation of the entropy and factorial losses

The square of the smaller weight is bounded by the product of D4 and D7, hence by
\[
 C^B J^{2(t+l)}(k/m)^B
       B^{B-n+w-a-p}\,m^{(n+p)/2-w+a}.
\]
Here \(t!^2 l!/(B! a! p!)\le C^B B^{2t+l-B-a-p}\) by Stirling. Since \(p<t\), D3 gives \(B-n+w-a-p=t-p+w-a\ge0\). Replace its base B by \(\sqrt m\). Using D3 again, \(t+l=B+w\le2B\), we obtain
\[
        \min(W_{\rm ch},W_{\rm tar})^2
                      \le m^{1/2}\left(CJ^4 k/\sqrt m\right)^B . \tag{D8}
\]
This is superpolynomially small for \(B>m^{.01}\) in the asserted range. The factor k for the whole layout, if needed, can be absorbed by any one such component. The integer indices not yet summed cost at most \(C^B\) per component, already allowed. Thus the total upper weight of a single touched component is \(o(1)\); an ordered nonempty list costs \(o(1)\) by the geometric series. The argument allowed every possible alignment, without sampling one representative uniformly.

## D7. Comparing all missing mass to the correct residue

For \(\lambda_k\ge1\), \(\mathcal E_h(\lambda_k)\asymp e^{\lambda_k}\) by the elementary four-root filter, uniformly in h. Thus the untouched triple sum in D2 is harmless **relative** to this denominator. D2–D8 and the \(O(k^2/m)\) sum for larger untouched cycles prove the required error estimate.

If \(0<\lambda_k\le1\), we have \(k\le C m^{1/3}\) and \(\mathcal E_h(\lambda_k)\asymp\lambda_k^h\). Large touched components remain negligible even after dividing by this polynomially small quantity. For each remaining touched component give it grade \(B-2+2u\), and each untouched cycle of size z grade \(z-2\). The total grade is \(k-2a'+2u_{\rm tot}\), where \(a'\) is the number of initial components of both kinds and \(u_{\rm tot}\) counts repeated ones. This is at least \(k-2r\ge h\) by connectivity of the actual permutation, r its number of cycles. Allocate h units, each to a component up to its grade. This is needed only for genuine schedules, before the upper count; allowing every such allocation overcounts harmlessly. A unit assigned to a triple cancels one \(\lambda_k\) from its factor. With arbitrary numbers of triples the remaining sum is bounded by \(\sum_q (q+1)^3/q!\).

If j units are assigned to an exceptional component of size B (touched, or an untouched cycle of size at least four with \(u=0,t=0\)), its upper weight after division by \(\lambda_k^j\) is at most
\[
              (CJ)^B t!\, k^{(B-3j)/2} m^{1-u-(B-j)/2}.
\]
If \(B\ge3j\), use \(k\le C m^{1/3}\) to get \((C'J)^B t!\,m^{1-u-B/3}\), summable with total \(o(1)\) as in C3. For \(B<3j\le9\) the exponent of m is nonpositive by the grade limit, and \(k^{(B-3j)/2}\le m^{-1/40}\) wins against the fixed polylogarithms. There are at most four allocation choices per exceptional component. This proves the relative error on all residues, even when their unconditioned probabilities tend to zero.

## D8. Main profiles and limits

Only the all-separated dimer/triple layouts remain, which are evaluated by C5 and Q4 since \(k^2J/m+k/\sqrt m=o(1)\). These are disjoint and force exact minimality on good sources. A rank-k competitor has precisely one join within J of each distinct original target join, hence long gaps and the same offsets on the intervening common interiors. Common slides on each cycle preserve those offsets, and if the two descriptions are terminal any nonzero slide would violate the first extra-date miss of the earlier one. Uniqueness asserted here is for terminal descriptions, not all descriptions.

Use exactly C9. For q under the indicated conditioned Poisson law, \(q^2/k=o_{\Pr}(1)\) uniformly: its second moment is bounded for \(\lambda_k\le1\) and \(O(1+\lambda_k^2)\) otherwise, and \(\lambda_k^2/k=O(k^2/m)\). Therefore \(3q\le k\) with high probability. The C9 Gamma ratio tends to 1 in probability by the product formula (log error \(O((1+q^2)/k)\)); the integral factor tends to 1 as well, since \(p=(k-3q)/2\) and under density \((p+1)x^p\) the mean of \(1-((1+3x^2)/4)^q\) is at most \(3q/(2(p+3))\). Both ratios are uniformly bounded by C9. Extend their product by zero on \(3q>k\). This proves D1 and total variation by bounded convergence in probability. Since \(p\to\infty\) in probability, Q5 and the uniform small-error angle coupling yield the joint discrepancy statement. When \(\lambda_k\to\infty\), applying the four-root filter to the characteristic function at argument \(t/\sqrt{\lambda_k}\) leaves only its unshifted term after normalization, giving the asserted conditional normal limit.

No signed relative comparison, unit-weight matching sum, or full form factor follows from this conclusion.
