# Full-alphabet repeated-marker itinerary deletion for the unchanged native corrected trace

Use the explicit TRACE-765 corrected native weight \(\beta_{m,x}(N)\), the actual moving-aperture nuclear theorem and the time-dependent uncorrected multiplicative parity/outer-complement transfer. Fix a finite alphabet \(\mathcal A\), with one distinguished marker symbol \(M\). Choose a fixed family of Gevrey local physical apertures \(\chi_a\), \(a\in\mathcal A\), of sufficiently small support diameter, with \(0\le\chi_a\le1\), \(\sum_a\chi_a\le1\), and Fourier decay \(Ce^{-c|d|^{9/10}}\) uniformly. They may, for example, be placed in pairwise disjoint small boxes with a plateau one in each inner box. Adjoin a null alphabet symbol \(0\) of probability \(1-\sum_a\chi_a\); it will not be used in patterns. This is a fixed collection independent of \(N\) and of the orbit.

For an integer word length \(r\), choose any set \(\mathcal P_r\) of distinct words of length \(r\) over \(\mathcal A\), every word starting with \(M\) and having no \(M\) among its other \(r-1\) positions. No smaller entropy assumption is imposed: one may take **all** such words. For the rooted orbit \(F^m x=x\), independently label the cyclic dates by categorical probabilities \(\chi_a(F^j x)\) and the null probability. For each \(p\in\mathcal P_r\), let \(L_p\) count its exact occurrences as a cyclic consecutive word. Define the finite polynomial
\[
        R_{m,r,k}(x)=\mathbb P(\exists p\in\mathcal P_r:L_p\ge k).  \tag{1}
\]
This is merely a smooth function of deterministic orbit coordinates, not an ensemble averaging of the physical map. Its values lie in \([0,1]\), with exact cyclic invariance. If an orbit has \(k\) occurrences of a common pattern with each of the indicated dates inside that symbol's plateau-one inner box, then \(R_{m,r,k}=1\).

**Theorem.** Let \(h_0\) be any constant satisfying \(|\mathcal P_r|\le C e^{h_0r}\) for all considered \(r\) (for the full marker language take \(h_0=\log(|\mathcal A|-1)\)). There is a fixed \(\sigma>0\), e.g. any slightly smaller value than \(.32\log5.5\) under the moving-nuclear transfer, such that for every fixed integer \(k\) satisfying \(k\sigma>h_0\), and every \(A_*>0\), one can fix \(C_{A_*}\) so that uniformly at integer \(5N/4\le m\le7N/4\), \(C_{A_*}\log N\le r\le m\),
\[
                 \sum_{F^m x=x}\beta_{m,x}(N)R_{m,r,k}(x)
                                         =O(N^{-A_*}).    \tag{2}
\]
Thus for **any fixed alphabet size** one may choose a fixed multiplicity \(k\) and delete, simultaneously, every repeated marker pattern of the entire exponential-size family, with arbitrary inverse polynomial error in the original explicit corrected trace. The new trace weights \(1-R_{m,r,k}\) exactly exclude all periodic orbits containing any such repeated plateau-one itinerary. This is not a low-entropy bound on the pattern family; the price is the required number of repeated separated tracks. The sharp indicator of an isolated repeated pattern family is not separately evaluated.

## 1. Uniform actual transfer cost for every marked block

For each symbol use the same uncorrected base-identity multiplication by the cutoff \(\chi_{a,N}\), \(|d|_\infty\le N^2\), and the unchanged original lifted transfer \(E_N\): put \(T_a=\operatorname{Mul}(\chi_{a,N})E_N\). In the adapted norm of the direct uncorrected theorem each one-step polynomial has norm \(\le1+\gamma\), \(\gamma=.001\), and every actual complement factor \(QT_aQ\) has norm \(\le.4\), uniformly for the finite alphabet. The degree-one parity argument is unchanged for a time-dependent product: each zeroth coefficient is parity preserving, each first coefficient parity reversing, and the same two annular projectors and vacuum kill the first coefficient. The degree-zero ordered central word identity of TRACE-766 is arbitrary in its central insertions, so Cauchy and actual one-step telescoping give the uniform outer comparison error \(C(1+s)N^{-1}(1+\gamma)^s\). The actual moving-aperture nuclear theorem and ordinary coherent/Weyl comparison then bound the outer compression of every length-\(s\) word, for \(0\le s\le C_0\log N\), by
\[
 C[\min\{1,\sqrt N\,5.5^{-s/2}\}+(1+s)N^{-1}(1+\gamma)^s].
\]
The exact first/last crossing formulas of the direct theorem extend to ordered words by placing the corresponding \(T_a\) factors at their original dates; each complementary subinterval is bounded by \(.4\) to its length, and each outer subinterval by the displayed uniform bound. Since \(.4\sqrt{5.5}<1\), the same geometric convolution bounds the full lifted word by this expression. In particular with \(t=\lceil2.9\log_{5.5}N\rceil\) every such word of length \(t\) has norm \(O(N^{-.95})\), and all shorter residual word norms are bounded uniformly. Grouping a longer word into consecutive length-\(t\) blocks gives, uniformly over all word letters,
\[
 \|T_{a_s}\cdots T_{a_1}\|_*
             \le C(CN^{-.95})^{\lfloor s/t\rfloor}.
\]
For every fixed \(\sigma<(.95/2.9)\log5.5\), increasing a fixed duration constant absorbs the one lost incomplete-block exponent and the fixed block constants: uniformly when \(s\ge C_\sigma\log N\),
\[
                   \|T_{a_s}\cdots T_{a_1}\|_*\le C e^{-\sigma s}.  \tag{3}
\]
For clarity one may reserve a strict margin from the exponent \((.95/2.9)\log5.5\) and then absorb the prefactor \(N^{.95+o(1)}\) with \(s\ge C_\sigma\log N\). All \(T_a\) are nuclear with norm \(O(N)\) by the original unmarked nuclear step and uniform Gevrey multiplication, and original unmarked powers through \(2N\) are uniformly bounded. Taking one end factor in trace norm and the remaining length \(s-1\) by (3), a sufficiently long marked block also satisfies
\[
                   \|T_{a_s}\cdots T_{a_1}\|_1\le CN e^{-\sigma s}.  \tag{4}
\]
This holds for all patterns, including impossible local trajectories; no estimate on pattern entropy is used in this single-word lemma.

## 2. Marker code compatibility and exact multiplicity polynomial

Two distinct occurrences of any allowed words at cyclic forward distance from 1 to \(r-1\) are incompatible: the later starting \(M\) would be inside the earlier word's nonmarker portion. At the same start, two distinct word types also are incompatible because the categorical label sequence has a unique word. Consequently every consistent simultaneous occurrence set over all word types consists of pairwise disjoint marked date intervals of length \(r\), including intervals which merely touch (gap exactly \(r\)). Their compatible intersection probability is the product of the specified categorical probabilities, one factor per marked date. There are no independent-window approximations and no restrictions on the intervening unmarked dates.

For any integer count \(L\ge0\), the exact tail identity is
\[
  1_{\{L\ge k\}}=\sum_{j=k}^{L}(-1)^{j-k}\binom{j-1}{k-1}\binom Lj .  \tag{5}
\]
If \(L<k\) both sides are zero; otherwise use
\(\binom{j-1}{k-1}\binom Lj=(k/j)\binom Lk\binom{L-k}{j-k}\), expand the binomial in \(k\binom Lk\int_0^1 t^{k-1}(1-t)^{L-k}dt=1\). For a specific word \(p\), the factor \(\binom{L_p}j\) equals the sum over \(j\)-element occurrence-start sets of their joint indicator. Finally the exact union identity over word types is \(1-\prod_{p\in\mathcal P_r}(1-1_{\{L_p\ge k\}})\). Expand this using (5), and then take categorical expectation. All inconsistent intersections are identically zero; for any nonzero term the whole marked date set is disjoint and contains at least \(k\) occurrences of each selected pattern type. This is an exact finite multilinear identity in the one-date categorical variables (with the null probability included). Incompatible distinct symbol requirements at a date are zero algebraically. Although its initial construction uses probability vectors, the identity extends to cutoff values by polynomial continuation in the nonnull coordinates with null probability defined by the complementary sum.

## 3. Absolute sum of the signed trace words for all pattern types

Let \(I\subset\mathcal P_r\) be a nonempty selected set of pattern types in the expansion, and let \(j_p\ge k\) be fixed occurrence counts in a term. The number of ways to select the occurrence-start sets is bounded above by \(\prod_{p\in I} m^{j_p}/j_p!\), ignoring incompatibilities (which can only decrease this count). For a compatible selection of total length-block count \(J=\sum_{p\in I}j_p\), the corresponding corrected transfer word has \(J\) length-\(r\) marked blocks and at most \(J\) unmarked powers between them. Use (3) on all marked blocks but one, (4) on that block, and boundedness of each unmarked power. Its **signed full trace modulus** is bounded by
\[
                         CN(C'e^{-\sigma r})^J.           \tag{6}
\]
This also covers the case when the marked blocks tile the whole cyclic word and no unmarked date remains, because we used a marked block in trace norm. All constants are uniform even as \(J\) grows.

Put \(z=mC'e^{-\sigma r}\). From (5), the combined absolute summation weight of a selected pattern is bounded by
\[
    f_k(z)=\sum_{j\ge k}\binom{j-1}{k-1}\frac{z^j}{j!}
                  \le \frac{z^k}{(k-1)!}\,e^z.             \tag{7}
\]
Indeed \(\binom{j-1}{k-1}/j!=1/[j(k-1)!(j-k)!]\le 1/[(k-1)!(j-k)!]\). Therefore the absolute sum of all nonempty-type terms, already evaluated as full signed traces, is bounded by
\[
            CN\bigl((1+f_k(z))^{|\mathcal P_r|}-1\bigr)
             \le CN\left(e^{|\mathcal P_r|f_k(z)}-1\right).  \tag{8}
\]
For \(r\ge C_{A_*}\log N\), \(z=o(1)\) and
\[
   |\mathcal P_r|f_k(z)\le C_k N^k e^{-(k\sigma-h_0)r}
\]
is smaller than any prescribed inverse polynomial after increasing the fixed duration multiple, precisely because \(k\sigma>h_0\). This proves arbitrary-smallness of the entire polynomial transfer trace. No summation over exponentially many pointwise orbit remainders is made, and no fixed number of types or occurrence starts is assumed.

## 4. Exact graph amplitude, cutoff removal, and hard inner exclusion

For each finite marked transfer word the actual flat trace is the unchanged exact graph amplitude of TRACE-765 times the indicated product of cutoff base values. Sum these exact identities over the finite combinatorial polynomial first; the resulting trace is exactly
\[
 \sum_{F^m x=x}G_{m,x}(N)
            R(\{\chi_{a,N}(F^j x)\}_{a,j}),
\]
where \(G_{m,x}(N)\) is the original common exact vertical/geometric graph weight. There is no mark feedback, base translation or modified periodic orbit multiplicity. Cyclic reindexing merely permutes the rooted fixed point set.

To remove cutoff and graph denominator without paying for the exponentially many patterns, use the direct categorical product-measure formulation of the polynomial: sum over precisely the categorical cyclic words in the event of (1). For \(\delta_N=\max_a\|\chi_{a,N}-\chi_a\|_\infty\le Ce^{-cN^{9/5}}\), the one-date formal categorical vector differs from the true probability vector by \(\ell^1\) norm at most \(2|\mathcal A|\delta_N\), including the null probability. Hence its absolute norm is at most \(1+2|\mathcal A|\delta_N\). Tensor-product telescoping, with no dependence on the event structure, bounds the event-polynomial difference uniformly by
\[
                 2m|\mathcal A|\delta_N
                      (1+2|\mathcal A|\delta_N)^{m-1},      \tag{9}
\]
and its cutoff absolute value by \((1+2|\mathcal A|\delta_N)^m\le2\). The original common graph denominator error costs \(O(.54^m)\) after absolute summation, and the remaining Fourier cutoff error is superexponentially small even after multiplying the exponential fixed-point weight sum \(C(\lambda_b/\sqrt5)^m\). Combining (8),(9) proves (2) exactly for the fixed apertures and the original explicit TRACE-765 corrected periodic weight, not for a separate modified feedback.

The polynomial event is invariant under cyclic date rotation, so the trace retains the exact unmarked primitive-root multiplier. If a geometric orbit contains \(k\) occurrences of one marker-coded itinerary within the specified inner plateaux, all these label requirements occur with probability one, so \(1-R=0\) exactly on that orbit and every root. Consequently this is a full trace reduction excluding all such high-multiplicity encounters throughout the full marker language. With a fixed finite alphabet of arbitrary size, choosing \(k>h_0/\sigma\) always works. If an independently verified entropy bound \(h_0\) for a smaller symbolic family is below \(4\sigma\), fourfold repeats already suffice. No claim is made that marker-code occurrences cover every possible sharp repeated trajectory, that the transition smoothing can be dropped, or that pair/triple encounters and general signed primitive interference have been resolved. In particular the canonical \(8/3\) and full fixed-pinned BGS remain open.
