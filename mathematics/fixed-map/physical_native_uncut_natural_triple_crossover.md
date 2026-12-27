# The uncut triple crossover for the physical minimum

Registry: **BGS-TRACE-658**. Independently checked internally; no external refereeing.

> Independent 27 December audit restoration: the missing historical input has been replaced by a [complete reconstruction](physical_native_positive_compound_run_reconstruction.md), independently reviewed in the [second proof audit](../../record/audits/legacy_batch95_20261227/trace658-second-review.md). The earlier [partial disposition](../../record/audits/legacy_batch38_20261227/trace655661.md) is preserved for provenance. The proof is restored only in its registered scope; the canonical unmarked statistic remains open.

12 December 2026. **Scoped project proof**, contingent on the strict global entropy gap G = **bgs_20261212_dense_phase_global_entropy_gap.md**, the square-root comparison D = **bgs_20261212_dense_phase_square_root_triples.md**, and the critical-triple companion C, with all missing Q interfaces supplied by [physical_native_positive_compound_run_reconstruction.md](physical_native_positive_compound_run_reconstruction.md). For upper bounds on original minimal schedules the short-gap cutoff is 101J, while canonical terminal lower layouts have gaps at least 100J; fixed forest constants are enlarged accordingly. This concerns the actual positive ensemble and its relative signed cancellation, not a relative formula for a signed main term.

## P1. Statement

Let \(b(E)\) denote the minimum cyclic break count over perfect matchings of the labelled metric incidence matrix, with infinity when none exists. Let \(T_k=\sum_{b(E)=k}\overline{\beta(x)}\beta(y)\) and \(U_k=\sum_{b(E)=k}|\beta(x)\beta(y)|\), over all rooted ordered pairs. Use these on the literal fixed-coupling map at any fixed \(R>0\), odd \(N\to\infty,\ m\asymp N\). For real \(t>0\) put
\[
 z=t\sqrt N/m,\qquad w=V_2 t^2/2,\qquad \mu=V_3 t^3/(3\sqrt N).
\]
Set \(z^\infty=0\), i.e. omit only pairs without a perfect alignment at all. For some \(\sigma>0\), uniformly along **every** sequence \(t\to\infty,\ t\le N^{1/6+\sigma}\), the full absolute partition function satisfies
\[
     \boxed{\qquad
       \frac1m\sum_{k=0}^{m} U_k z^k
                       =(1+o(1))\,\frac{\sinh w}{w}\,e^\mu .
                        \qquad}                                \tag{P1}
\]
For each residue \(k\equiv-h\bmod4\), \(0\le h\le3\), replace \(e^\mu\) on the right by \(\mathcal E_h(\mu)=\sum_{q\equiv h\bmod4}\mu^q/q!\), still with **relative** error \(o(1)\), even if \(\mu\to0\). At fixed \(t/N^{1/6}\) in any compact subset of \(0<t/N^{1/6}<\infty\), the errors here are \(O(N^{-1/6})\).

Give actual rooted pairs probability proportional to \(|\beta(x)\beta(y)|z^{b(E)}\), optionally restricted to a specified finite residue. With probability \(1-o(1)\) they have a unique **terminal** minimum alignment, and all of its cut cycles are dimers or triples. The counts p and q of these cycles, with a cemetery symbol on exceptions, have the following law up to \(o(1)\) in total variation:
\[
      p+1\sim{\rm Poisson}(w)\mid(p+1\ \text{odd}),\qquad
      q\sim{\rm Poisson}(\mu),\qquad \text{independently}.        \tag{P2}
\]
In the residue version condition q to \(q\equiv h\bmod4\). In particular k itself is obtained by \(2p+3q\), outside the exceptional event. The true angle \(\arg(\overline{\beta(x)}\beta(y))\) becomes uniform and independent of the counts in discrepancy over arbitrary sets of counts and arcs on the circle. Both total variation for the counts and joint arc discrepancy have error \(O(N^{-1/6})\) in the compact critical band above. The conclusions imply, on each such residue or in the full ensemble,
\[
  \sup_{\gamma\in\mathbb R}
       \frac{|\sum_k T_k (ze^{i\gamma})^k|}{\sum_k U_k z^k}
              \ \le\ \frac{\sum_k |T_k| z^k}{\sum_k U_k z^k}
               =o(1),                                         \tag{P3}
\]
again \(O(N^{-1/6})\) in the critical band. All assertions hold also on distinct primitive orbits.

Thus at \(t=uN^{1/6}\) the **full** partition divided by \(m\sinh(w)/w\) tends to \(\exp(V_3 u^3/3)\), not one; a Poisson number of triple cycles survives independently of the bulk dimer count. For the full ensemble the triple count vanishes in probability below this scale and has a centered normal limit after division of \(q-\mu\) by \(\sqrt\mu\) above it within the range. The centered bulk rank \((k-2w-3\mu)/(2\sqrt w)\) tends to a standard normal, since \(\mu/w\to0\). These distributional claims follow from the Poisson characteristic function, with the usual finite root-of-unity projection for the parity of \(p+1\). They do not require convergence of unbounded moments from a total variation estimate.

## P2. Summation of the actual leading profiles

Take \(\sigma<\min(\eta/2,1/96)\) with \(\eta\) from G1 and \(K=\sqrt m/(\log m)^5\). For \(k\ge K\) the full positive tail after weighting by \(z^k\) costs at most \(\sum_{k\ge K}m^{-\eta k/3}\), since \(m\asymp N\). This is negligible also relative to the smallest displayed residue scale, which is bounded below by a fixed negative power of N.

For growing \(k<K\), D2–D8 give a reduction on the positive scale to the all-separated, good-source dimer/triple profiles, with relative error \(o(1)\) per rank, uniformly in this sense. More precisely each such ideal term after multiplying by \(z^k/m\) is
\[
  \frac{(m)_k}{m^k}\,
        \frac{w^p}{p!}\frac{\mu^q}{q!}
        \int_0^1 x^p\left(\frac{1+3x^2}{4}\right)^q dx ,
           \quad 2p+3q=k,\qquad p\ge0\text{ even},\quad q\ge0 . \tag{P4}
\]
This follows by C9 before its Gamma normalization. One may put the numerical zero-break term \(p=q=0\) into this ideal measure; it is not counted as a canonical positive-break schedule in the proof. For the true contribution in any **fixed finite** set of ranks use Q1 and the zero-break bound of N to get, in residue h, at most \(C_K' N^{-h/2}(1+t)^{K'}\) for a constant depending only on a fixed upper rank \(K'\). This is \(o((\sinh w/w)\mathcal E_h(\mu))\) as \(t\to\infty\), since \(\mathcal E_h(\mu)\ge\mu^h/h!\). This treatment also absorbs zero-break changes on distinct primitive orbits. Thus the per-rank comparison suffices by first taking the lower cutoff on growing ranks large. The positive comparison applies to the whole sum of absolute errors of profile masses plus the exceptional mass, not merely to the difference of the two totals; this follows from the disjoint good schedules and upper/lower comparisons in D and Q4.

Ignore \((m)_k/m^k\) and replace the integral in P4 by \(1/(p+1)\). The resulting nonnegative measure summed over all p even and q arbitrary has exactly the mass and normalized law on the right of P1–P2, with the same identity on each residue. The deleted factors are between zero and one, including a zero convention at \(k\ge K\). On \(k<K\) their total loss at \((p,q)\) is at most
\[
                         C k^2/m+3q/(2(p+3)),
\]
by the elementary product inequality and D8. Under the independent probability P2, \(p/w\to1\), \(k=o_{\Pr}(K)\), \(q=o_{\Pr}(p+1)\), since \(w=O(N^{1/3+2\sigma})\), \(\mu=o(w)\), and the conditioned q has mean \(O(1+\mu)\) uniformly. These bounds follow by the exponential Markov inequality for p before conditioning and the elementary four residue series for q. Consequently the relative loss is \(o(1)\) by bounded convergence in probability. This proves P1 and P2.

Use D8's angle coupling on the good profiles; here \(p\to\infty\) in probability and the independent dimer sum tends to Haar in uniform density by Q5. The error estimates are uniform over all sets of profile counts, by summing the per-profile positive error measures. This gives the joint discrepancy. Alternatively the signed ratio for each k tends to zero by D1, which gives P3 immediately by positive summation and disregard of the negligible bounded ranks.

## P3. Error at the critical point

Suppose \(t/N^{1/6}\) stays in a fixed compact subinterval of \((0,\infty)\). Then \(w\asymp N^{1/3}\) and \(\mu\) is bounded above and away from zero. In each residue the P2 mass outside \(w\le k\le 4w\) is exponentially small in w by elementary Poisson tails. The true total outside this range is \(O(N^{-A})\) **relative** for every fixed A: the high ranks use G1, the bounded ones use Q1, and for all \(k<K\) beyond a fixed lower cutoff the per-rank D comparison costs at most a fixed factor on the sum of the P4 weights. This last assertion follows from the uniform \(o(1)\) comparison along all growing k; failure of a fixed bound would yield a violating sequence.

For \(w\le k\le4w\), the error in the reduction to P4 is \(O(N^{-1/6})\) relative to its rank total. Indeed D2 at this scale costs \(O(J^4 k^2/m)+O(m^{-1/3})\) for all small touched components together: \(B=2,3\) have \(u=1\), \(B=4\) has the stated first bound, and \(B\ge5\) is summable by \(t!\le m^{.01B}\). Large components in D8 are superpolynomially small and untouched cycles of size \(\ge4\) cost \(O(k^2/m)\). Here \(\lambda_k\) is bounded above and below, so the uniform lower comparison to each full P4 rank requires no loss. In Q4 and C5 the total errors \(O(k/\sqrt m+k^2J/m+m^{-10})\) are \(O(N^{-1/6})\); the fixed-width bands and all primitive and coding exceptions are covered there. The replacement of the P4 factors under P2 costs only \(O(1/w+w^2/m)\) by restricting first to \(w/2\le p\le2w\) and using the bounded second moment of q. For angles the true-to-independent perturbation is \(O(k/\sqrt m)\) off exceptions, and when \(p\ge w/2\) the independent density differs from Haar by \(O(e^{-c w})\) by Q5. The small-p tail is negligible. This gives the stated quantitative errors. For the middle ratio in P3 one can sum the absolute errors of the signed profile averages, since each corresponding independent angular first moment is exponentially small on that same bulk range.

**Scope.** The weights are small (\(z\asymp N^{-1/3}\) at the crossover), and the number of runs is not cut off or selected in P1. Neither P1 nor P3 evaluates the physical signed numerator relative to an exponentially small independent-phase product, nor does it control the unweighted matching event or pinned form factor.
