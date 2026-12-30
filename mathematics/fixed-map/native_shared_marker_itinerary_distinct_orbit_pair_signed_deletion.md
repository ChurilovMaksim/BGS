# Shared repeated marker itineraries: arbitrary-power signed deletion in the actual distinct-geometric orbit pair representation

Inherit the explicit TRACE-765 corrected native weight \(\beta_{m,x}(N)\), the actual moving aperture and uncorrected multiplicative word transfer, and the finite Gevrey categorical alphabet with distinguished marker \(M\) of the full-entropy repeated-marker theorem. For each length \(r\), the allowed pattern family \(\mathcal P_r\) consists of distinct words starting with \(M\), with no other \(M\) in the word; \(|\mathcal P_r|\le C e^{h_0 r}\). The alphabet may be the full marker language, with \(h_0=\log(|\mathcal A|-1)\). Require that the distinguished marker aperture is identically one on a nonempty fixed open plateau \(W\). Fix positive integers \(k_1,k_2\). For a rooted pair \(F^m x=x,F^n y=y\), form independent categorical label sequences on their respective cyclic dates, conditional on their physical coordinates, with the fixed smooth probabilities. Let \(L_p^{(1)},L_p^{(2)}\) be the occurrence counts of each allowed pattern. Define the smooth event polynomial
\[
 R_{m,n,r;k_1,k_2}(x,y)=\mathbb P(\exists p\in\mathcal P_r:\ L_p^{(1)}\ge k_1,\ L_p^{(2)}\ge k_2).
                                                                  \tag{1}
\]
The conditional labels are merely the definition of a deterministic polynomial of the two periodic coordinate sequences, not a random quantum map or eigenvalue ensemble. The labels of the two sequences remain independent even if the underlying geometric orbits happen to coincide. This polynomial is nonnegative, at most one, invariant under separate cyclic root rotations, and equals one when a common pattern has the indicated occurrence multiplicities in the plateau-one inner boxes of both orbits.

**Theorem.** Choose the fixed moving-word suppression rate \(\sigma>0\) of the repeated-marker theorem, with \(\sigma<.32\log5.5<-\log(.54)\), and suppose \((k_1+k_2)\sigma>h_0\). For every fixed \(A_*>0\), after taking a sufficiently large fixed duration constant \(C_{A_*}\), uniformly at integer \(5N/4\le m,n\le7N/4\), \(C_{A_*}\log N\le r\le\min(m,n)\),
\[
 \sum_{\substack{F^m x=x,\ F^n y=y\\\mathcal O(x)\ne\mathcal O(y)}}
       \beta_{m,x}(N)\overline{\beta_{n,y}(N)}
                       R_{m,n,r;k_1,k_2}(x,y)=O(N^{-A_*}).   \tag{2}
\]
Here \(\mathcal O(x)\) denotes its geometric periodic orbit (least-period orbit set); the sum includes the original rooted repeat weights when they occur, but excludes all pairs belonging to the same geometric orbit. The same bound holds before this exclusion. The alphabet and plateau sizes are fixed, independent of \(N\); no low entropy restriction on the full marker pattern language is needed if the total occurrence multiplicity is chosen large enough. This is a true signed pair suppression for the actual unmarked TRACE-765 explicit corrected representation, not a replacement by shifted orbit graphs. It does not evaluate arbitrary pairs or the full canonical signed complement.

An optional variant uses the union of events with at least \(k\ge2\) total occurrences of a common pattern and at least one on each orbit, with the condition \(k\sigma>h_0\). Since this is the union of the fixed \(k-1\) splits \((k_1,k_2)=(a,k-a)\), expand within each pattern and bound its fixed number of nonempty split intersections as in §2 below. This gives the same conclusion for that variant, without multiplying the entire union by a pointwise monotonicity bound on signed traces.

## 1. One-side simplified signed word estimate before forming tensor sums

Let cutoff each nonnull aperture at \(|d|_\infty\le N^2\), as in the direct uncorrected theorem. For either clock consider any compatible word selection with \(J\ge1\) disjoint marked blocks of length \(r\), with prescribed nonnull categorical letters. The moving-word transfer estimate gives an actual trace bound \(CN(C'e^{-\sigma r})^J\), choosing one marked block in nuclear norm and every other block in operator norm; between them the original unmarked powers through \(2N\) are uniformly bounded. This bound holds even if the marked intervals tile the full cycle. The exact graph trace has the common original amplitude \(G_{m,x}(N)\) and the product of those cutoff base values.

We need the bound directly for the **simplified stationary weight** \(\beta_{m,x}\) before pairing, rather than dropping a one-side determinant after multiplying by an exponential unsigned pair sum. For each one-side word, the absolute summed graph-factor error of TRACE-765 is \(O(.54^m)\), multiplied by at most \((1+Ce^{-cN^{9/5}})^m\le2\). Since \(Jr\le m\) and \(\sigma<-\log(.54)\), this error is itself bounded by \(C e^{-\sigma Jr}\). Therefore its one-side simplified signed word sum satisfies the very same bound
\[
              \left|\sum_{F^m x=x}\beta_{m,x}(N)
                             \prod_{j\ {\rm marked}}\chi_{a_j,N}(F^j x)\right|
                       \le CN(C'e^{-\sigma r})^J.           \tag{3}
\]
The same holds for clock \(n\), and by conjugation for its conjugate signed sum. No exponentially many pointwise phase errors have been discarded. This absorption of the graph-factor error in the actual word bound is important when forming a pair sum; it is not justified merely by the smallness of an individual one-root error. If a side has no marked dates its simplified unmarked modulus is \(O(N)\) by the original band comparison; for the stated thresholds every selected type has at least one occurrence on both sides.

## 2. Tensor multiplicity combinatorics

For each selected pattern type apply the exact tail identity of the repeated-marker theorem in both cyclic sequences: the coefficients for a side with \(j\ge k_i\) occurrences have magnitude \(\binom{j-1}{k_i-1}\). Products of occurrence indicators within either sequence vanish identically if they overlap or specify two different patterns at the same start, by the distinguished initial marker and its absence at every other position. This handles cyclic wrap and gap exactly \(r\) in each circle separately. Distinct sequences are independent in the polynomial construction, so each surviving intersection is exactly the product of its specified non-null marked date probabilities on each side. The two rooted orbit sums **factor exactly** for each such term before the distinct-geometric restriction. Apply (3) and its conjugate. For a selected pattern the absolute sum of coefficients times trace attenuation and possible start sets, in the two sequences, is bounded by
\[
 f_{k_1}(z_1)f_{k_2}(z_2),\qquad
 z_1=mC'e^{-\sigma r},\ z_2=nC'e^{-\sigma r},\qquad
 f_k(z)=\sum_{j\ge k}\binom{j-1}{k-1}\frac{z^j}{j!}
                            \le \frac{z^k}{(k-1)!}e^z.     \tag{4}
\]
Here the factor \(m^j/j!\) or \(n^j/j!\) is the upper count of start sets; inconsistent choices are simply omitted. Expand the union over all pattern types exactly, as in the single-orbit theorem. The total absolute sum of the **already signed factorized pair traces** is bounded by
\[
   CN^2\left(\exp\{ |\mathcal P_r|f_{k_1}(z_1)f_{k_2}(z_2)\}-1\right).
                                                                  \tag{5}
\]
The exponent is \(O(N^{k_1+k_2}e^{-((k_1+k_2)\sigma-h_0)r})\), made smaller than any prescribed inverse power by the fixed longer logarithmic duration. This proves arbitrary-smallness for the unrestricted rooted pair sum using the cutoff probabilities.

For the optional total-count variant, a nonempty intersection of a subset of the \(k-1\) splits \(a\) for a fixed pattern is exactly the thresholds \(L_p^{(1)}\ge\max a\), \(L_p^{(2)}\ge k-\min a\). Their sum is at least \(k\), both positive; summing these finitely many split contributions in (4) costs only a constant depending on \(k\) times \((z_1+z_2)^k e^{z_1+z_2}\) once \(z_1,z_2\le1\). Then (5) with this per-type bound gives the same conclusion when \(k\sigma>h_0\). This is an exact signed polynomial expansion, not a monotone comparison of complex orbit sums.

Finally the cutoff removal is applied to the entire event polynomial (1), using its categorical product-measure formulation over \(m+n\) dates. Its sup error from cutoff is at most \(C(m+n)e^{-cN^{9/5}}(1+Ce^{-cN^{9/5}})^{m+n}\), by the same tensor \(\ell^1\) telescoping as in the repeated-marker theorem. Both unsigned corrected orbit sums are bounded exponentially in their clocks, so this superexponential error remains negligible. The unrestricted rooted pair statement now holds for the actual fixed smooth apertures.

## 3. Positive marker-avoidance escape for the same-geometric pair correction

To obtain (2) we must actually remove the same-geometric sector, not assume it follows from the factorized pair bound. Choose the marker aperture with a nonempty fixed plateau-one open subset \(W\). This is allowed in the original construction. A pattern occurrence at any root requires a marker followed by \(r-1\) nonmarker labels. If any of those following dates lies in \(W\), its label is necessarily the marker, making the occurrence impossible. Thus, for any pair event (1) with \(k_1,k_2\ge1\), its probability is bounded by the indicator \(H_{m,r}(x)\) that the first geometric orbit has some \(r-1\) consecutive dates outside \(W\), and likewise by \(H_{n,r}(y)\) for the other. The total-count variant with at least one on each side has the same property.

We recall and detail the needed classical positive estimate. Use the fixed mixing Markov code and pressure-zero Gibbs law for \(-\log J^u\) of the actual map, as in the audited weighted periodic equidistribution and retained-source run proofs. There exists a fixed finite two-sided cylinder whose entire geometric image is contained in \(W\): choose a point in the open plateau away from partition boundaries and use the shrinking diameter of centered cylinders. Shift the cylinder to a one-sided word with its center at a fixed internal offset. The mixing finite Markov coding has a primitive transition matrix, so from any admissible last symbol one can find an extension of a fixed length \(b\) containing this chosen cylinder word as a specified internal subblock. The Gibbs bounded distortion property implies a uniform lower conditional cylinder probability for such an extension given any admissible preceding finite prefix: the ratio of the Gibbs cylinder weights is bounded below by a positive constant depending on the fixed length \(b\), the bounded potential, and the fixed Gibbs constants, not on the prefix length. This follows directly by applying the two Gibbs inequalities to the extended word and its prefix using the same representative (the full sum differs by only the extra fixed-length potential sum). For the initial empty prefix use the positive mass of an allowed fixed word. Consequently in disjoint length-\(b\) future blocks inside a long interval, conditioning successively on the past, the probability of missing the marker cylinder in all of them is at most \((1-c_0)^{\lfloor (r-1)/b\rfloor-O(1)}\). Avoiding \(W\) throughout the interval implies such misses. This gives \(Ce^{-c r}\) under the symbolic Gibbs law, with fixed \(c>0\).

Transfer this to the actual rooted positive periodic weight. The same maintained periodic cylinder domination used in the retained-source proof bounds weight of every length-\(m\) periodic symbolic word by a fixed constant times its Gibbs cylinder mass (pressure zero and bounded distortion), with exponentially small total geometric-symbolic Markov boundary exceptions. The avoidance condition in an interval of at most \(m\) dates implies absence of the chosen internal cylinder in each of the disjoint complete prefix blocks; rotate the periodic root to its beginning. Summing the corresponding length-\(m\) cylinders hence yields, uniformly at a single prescribed cyclic interval of length \(r-1\), a positive periodic mass at most \(C e^{-cr}+C e^{-c' m}\). This uses only the actual pressure-zero Gibbs cylinder comparison and not fixed-order mixing extended to a growing number of dates. The exact graph weights satisfy \(|\beta_{m,x}|^2=|\det(I-DF^m(x))|^{-1}\), by the pure-imaginary unmarked feedback. These inverse determinant weights are the positive rooted periodic partition weights of the maintained theorem, with total \(O(1)\); equivalently they differ from inverse expanding multipliers by bounded factors. Union over the \(m\) cyclic intervals therefore gives
\[
          \sum_{F^m x=x}|\beta_{m,x}(N)|^2 H_{m,r}(x)
                    \le C m(e^{-cr}+e^{-c' m}).            \tag{10}
\]
This remains true including repeated periodic roots; the positive partition comparison already includes the full rooted periodic set.

Now on same-geometric pairs, the number of partners of any given rooted point is at most \(\min(m,n)\le2N\). By \(|ab|\le(|a|^2+|b|^2)/2\) and \(0\le R\le H_{m,r}(x),H_{n,r}(y)\), the absolute same-geometric contribution to (1)'s signed total is bounded by
\[
 CN\left(\sum_{F^m x=x}|\beta_{m,x}|^2H_{m,r}(x)
                  +\sum_{F^n y=y}|\beta_{n,y}|^2H_{n,r}(y)\right)
             \le C N^2(e^{-cr}+e^{-c''N}).                \tag{11}
\]
Increase the fixed logarithmic run-duration multiple once more to make (11) smaller than any desired inverse power. Subtracting these same-geometric pairs from the unrestricted signed tensor sum proves (2). The correction does not require the two roots to have equal clocks, nor a particular convention for repeated-root multiplicities, beyond their exact rooted periodic counts.

## 4. Canonical and scientific scope

The event is genuinely a shared itinerary pattern, rather than the independent existence of some arbitrary pattern on each orbit. For any fixed finite alphabet one can choose \(k_1,k_2\ge1\) with total sufficiently large that the full pattern language has \(h_0<(k_1+k_2)\sigma\); if a verified geometric language entropy is below \(4\sigma\), for instance two occurrences in each orbit suffice. Thus one may delete this complete shared repeated marker-code sector from the explicit corrected distinct-geometric pair representation at arbitrary precision, even with polynomially many clocks and polynomial weights. Separate cyclic invariance retains the actual geometric primitive root multipliers, instead of introducing a marked-root-count normalization. The smooth polynomial is identically one for the designated repeated inner-plateau itineraries and retains transition weights elsewhere. This is not a sharp indicator evaluation, does not cover every pair sharing arbitrary orbit tracks (in particular the marker condition and sufficiently high repetition remain), and does not determine the unrestricted signed interference. In particular it does not assert \(J_2=-4/3\), \(V_N\to8/3\), or the full fixed-pinned BGS law, and no pointwise equality to the separate implicit W6 coefficients has been used.
