# Dense actual near-zero charge clusters and a microscopic pair-measure dichotomy

**Registry:** BGS-TRACE-1299.

## Actual near-zero clusters need collective control beyond marginals {#sec:native-near-zero-cluster-obstruction}

The exact stationary norm gap does not eliminate the much larger space of approximate stationary charges. In fact, the full near-zero spectral cluster of the original map cannot satisfy a small-transversal hypothesis, and contains near-stationary vectors whose one-factor marginals are already asymptotically uniform.

::: theorem
[]{#thm:native-near-zero-cluster-obstruction label="thm:native-near-zero-cluster-obstruction"} On the native zero-twist tower $N=41^n$, let $Q=(\operatorname{Ad}U_N)^{\otimes2}$, with eigenangles $\theta_i$ of the actual unitary $U_N$. Choose shrinking wrapped angular widths $r_N>0$ such that $$r_N\le c_0/\log N,\qquad
             Nr_N\log N\longrightarrow\infty,$$ where $c_0>0$ is a sufficiently small fixed constant. Let $\mathcal C_N$ be the set of all four-distinct-label charges $$\begin{split}
 q&=e_i+e_j-e_k-e_l,\
 &i,j,k,l\text{ all distinct},\
 &|\theta_i+\theta_j-\theta_k-\theta_l|_{\mathbb T}\le r_N,
 \end{split}$$ with $e_i$ denoting the charge-coordinate unit vector. Then the following statements hold.

1.  There are at least $c r_N N^4$ distinct such charges. The nonstationary spectral projection of $Q$ into this near-zero angular window has rank at least $c' r_N N^4$, while the full projection into that window has rank at most $CN^4/\log N$.

2.  Any set of labels meeting the support of every charge in $\mathcal C_N$ has cardinality at least $$N-C\sqrt{N/(r_N\log N)}=N-o(N).$$ There is a disjoint matching of the quartet supports in $\mathcal C_N$ covering at least that many labels.

3.  There exists a Hilbert--Schmidt unit vector $X_N$ orthogonal to the entire exact stationary space $\ker(Q-I)$ such that $$\|(Q-I)X_N\|\le r_N .$$ Each of its four one-leg reduced densities differs from $I/N$ in trace norm by at most $C(Nr_N\log N)^{-1/2}$.

In particular these conclusions apply at the Heisenberg width $r_N\asymp N^{-1}$, as well as widths $r_N=N^{-1}(\log N)^{-a}$ for fixed $a<1$. The theorem does not place an upper bound on the collective holonomy defects of $X_N$.
:::

::: proof
*Proof.* The previously established short scalar trace estimate gives $|\operatorname{Tr}U_N^m|\le CA^m$ for fixed $A>1$ at positive integer clocks. Choose $L=\lfloor c\log N\rfloor$ with $A^L\le N^{1/4}$. For the empirical eigenphase probability, the convolution with the positive Fejér kernel $F_L(t)=L^{-1}|\sum_{m=0}^{L-1}e^{imt}|^2$ is bounded uniformly in the center by $$1+2N^{-1}\sum_{m=1}^{L-1}|\operatorname{Tr}U_N^m|\le2 .$$ The kernel is bounded below by a positive constant times $L$ inside circular radius $1/L$. Thus every arc of width $O(1/\log N)$ with a fixed sufficiently small implied constant contains at most $CN/\log N$ labels, uniformly in its center. The same cap holds for shorter arcs.

Take any subset $S$ of eigenlabels of size $s$. There are $P=s(s-1)/2$ unordered pairs of distinct labels in $S$. Associate to each pair its wrapped sum of eigenangles. Partition the circle into $M=\lceil2\pi/r_N\rceil$ equal half-open bins, and let $P_b$ be the pair count in bin $b$. The number of unordered collisions of distinct pairs in the same bin is $$\sum_b\binom{P_b}{2}
  =\tfrac12\sum_b P_b^2-P/2
  \ge P^2/(2M)-P/2
  \ge c r_N s^4-C s^2$$ for $s\ge2$, by Cauchy--Schwarz.

A collision sharing a label has the form $\{i,j\},\{i,k\}$ with distinct $i,j,k$. Removing the common angle shows that $\theta_j$ and $\theta_k$ differ by at most $r_N$ modulo the circle. For each fixed $i,j$, the coarse arc cap bounds choices of $k$ by $CN/\log N$. Thus there are at most $Cs^2N/\log N$ overlapping collisions in the count above, allowing a harmless overcount by orientations. Consequently the number of unordered pair-pair collisions with all four labels distinct, entirely inside $S$, is at least $$\label{eq:native-near-zero-hypergraph}
               c r_N s^4-C s^2(1+N/\log N).$$ For $s=N$, our width assumption makes the remainder strictly smaller in order. Each unordered four-distinct collision gives two opposite charges, and its oriented positive and negative supports uniquely determine its pair assignment. The actual projective phase independence ensures that distinct charges with net coefficient sum zero give different eigenvalues of $Q$, and that the eigenvalue of any nonzero such charge is not one. The eigenspace for a four-distinct charge has exactly four basis elements, given by ordering each of its two pairs. This proves the nonstationary rank lower bound. The rank upper bound follows by counting all ordered quadruples in the wrapped angular window, including repetitions: after fixing three labels, the fourth belongs to an arc of radius $r_N$ and hence has at most $CN/\log N$ choices.

If a set $H$ meets every charge support, its complement $S$ contains no four-distinct collision of the indicated kind. By [\[eq:native-near-zero-hypergraph\]](#eq:native-near-zero-hypergraph){reference-type="eqref" reference="eq:native-near-zero-hypergraph"}, absence of such collisions forces $s\le C\sqrt{N/(r_N\log N)}$; the conclusion is immediate also for $s\le1$. This proves the transversal bound. For a matching, greedily choose a quartet collision among the remaining labels and delete its four labels. When no such collision remains, the leftover set obeys the same bound. Thus the disjoint quartets cover $N-O(\sqrt{N/(r_N\log N)})$ labels.

Let $K$ be the number of matched quartets and $S_*$ their covered set, of size $4K$. In the ordinary tensor Hilbert--Schmidt eigenbasis of $Q$, a matrix unit is the product vector $e_i\otimes e_j\otimes\overline e_k\otimes\overline e_l$, where in this formula $e_i$ is now the physical eigenbasis vector. For a matched collision between two disjoint pairs, take all two-by-two choices of ordering the outgoing and incoming pairs and all four again with the two pairs exchanged. This gives eight orthogonal product vectors. Take $X_N$ to be their common equal superposition across all $K$ quartets, with coefficient $(8K)^{-1/2}$. Its norm is one. Each component has a nonzero charge and eigenphase at wrapped distance at most $r_N$ from zero, so exact phase independence gives $X_N\perp\ker(Q-I)$, and the unitary spectral theorem with $|e^{it}-1|\le|t|$ gives $\|(Q-I)X_N\|\le r_N$.

Within a quartet, distinct chosen components differ in at least two coordinates, and between quartets the labels are disjoint. Tracing out any three coordinates therefore kills all off-diagonal terms in that one-leg reduced density. Every label of a quartet appears exactly twice in each fixed leg among the eight choices. Thus the reduced density on that leg is exactly $$(4K)^{-1}\sum_{i\in S_*}|e_i\rangle\langle e_i|$$ with the conjugate basis for incoming coordinates. Its trace-norm distance from $I/N$ equals $2(1-4K/N)$, which by the matching estimate is at most $C(Nr_N\log N)^{-1/2}$. This proves the assertion. ◻
:::

The theorem identifies an actual limitation of the small-transversal norm estimate and of one-factor marginal uniformization. Large near-zero clusters cannot be made sparse by removing an arbitrary sublinear number of labels, and nearly uniform one-leg densities do not distinguish these clusters from vectors approaching collective invariance. The displayed near-stationary vectors are not proved to be nearly invariant under the holonomy loops. Control of the genuine cross-charge collective action, rather than of only its one-factor marginals, is still required; no pinned Heisenberg trace limit is inferred.

::: corollary
[]{#cor:native-near-zero-pair-dichotomy label="cor:native-near-zero-pair-dichotomy"} Take shrinking widths $r_N=o(N^{-1})$ with $r_NN^2\to\infty$. Suppose that at these widths all four-distinct near-zero charges have a transversal of size $o(N)$. The positive microscopic factorial pair measures then have divergent mass in a window whose unfolded radius tends to zero, and cannot converge vaguely to a locally finite pair measure.

Conversely if these pair measures are locally bounded, the near-zero four-distinct charges have a disjoint matching covering $N-o(N)$ labels even at these thinner widths. In particular the near-stationary nonstationary vector construction with asymptotically uniform one-leg marginals persists.
:::

::: proof
*Proof.* Let $M_N(r_N)$ count the unordered distinct-label eigenangle pairs with wrapped gap at most $r_N$. In the collision calculation above, the number of collisions sharing a label inside a subset $S$ of size $s$ is at most $s M_N(r_N)$: after subtracting that common label the other two form a close pair, and each close pair admits at most $s$ choices for the common label. Hence the disjoint collision count is bounded below by $$c r_N s^4-C s^2-s M_N(r_N).$$ In particular if the subset contains no such collision then $$\label{eq:native-subheisenberg-uncovered}
 s\le C\max\{r_N^{-1/2},(M_N(r_N)/r_N)^{1/3}\}.$$ Indeed divide the inequality by $s$ for $s\ge2$ and separate its two error terms. The bound is immediate for $s\le1$.

A transversal of size $o(N)$ leaves a collision-free complement of size $s=N-o(N)$. We would then have $M_N(r_N)\ge c' r_NN^3$ for large $N$ because $r_NN^2\to\infty$. Define the positive unfolded pair measure $$\Gamma_N=N^{-1}\sum_{i\ne j}
       \delta_{N(\theta_i-\theta_j)_{\mathbb T}/(2\pi)},$$ with centered wrapped differences. The mass of this measure in the centered interval of radius $Nr_N/(2\pi)$ is exactly $2M_N(r_N)/N\ge c''r_NN^2\to\infty$. The radius tends to zero, so testing against any nonnegative compactly supported function equal to one on a neighborhood of zero excludes a locally finite vague limit.

Conversely local boundedness of $\Gamma_N$ gives $M_N(r_N)=O(N)$ for the stated widths. The greedy matching construction now leaves at most $C\max\{r_N^{-1/2},(N/r_N)^{1/3}\}=o(N)$ labels by [\[eq:native-subheisenberg-uncovered\]](#eq:native-subheisenberg-uncovered){reference-type="eqref" reference="eq:native-subheisenberg-uncovered"}, and the preceding eight-ordering marginal argument applies unchanged. ◻
:::

This dichotomy concerns the positive factorial pair measure. It does not directly exclude weak convergence of a point process without moment uniform integrability, nor does it determine the signed canonical statistic. Its implication is that, if local pair-measure boundedness is maintained, the dense charge-cluster obstruction persists below the Heisenberg width all the way to widths $r_N$ with $r_NN^2\to\infty$, rather than just in the coarse trace-cap range.
