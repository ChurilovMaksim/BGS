# All fixed exact marked-hole bins of the genuine kicked-cat trace

**BGS-TRACE-452 (scoped).**

Let \(U=U_N\) be the original fixed odd-dimensional unitary at \(\tau=10^{-80}\), let \(D_\xi=\operatorname{diag}(\xi_z)\) with independent circle phases, and set
\[
   D_{h,m}(\xi)=[t^h]\operatorname{Tr}\!\left(((D_\xi+tI)U)^m\right) .
\]
(The coefficient is taken after taking the trace of the \(m\)-th power.) For any fixed integer \(h\ge1\),
\[
 m\to\infty,\qquad m=o(N^{1/(4h+26)})
 \quad\Longrightarrow\quad
       \mathbb E_\xi|D_{h,m}(\xi)|^2=m\binom mh+o(1).
\]
The error is absolute in this normalization, not merely relative to \(m\binom mh\). Equivalently this computes the complete once-counted marked occupation sum where \(h\) holes on each cycle have been summed with their true complex amplitudes and the retained site occupations are matched globally. The marked norm equals a factorially **marked** combination of several signed occupation shells. It does not by itself remove the marks or evaluate the actual unweighted unequal-occupation shells; the companion Hardy-shift argument supplies that step. The fixed-\(h\) constants and range are not uniform in arbitrary \(h\).

## Exact contraction with a retained root

Write \(M=m-h\), and for \(a=(a_0,\ldots,a_{M-1})\in\mathbb{N}_0^M\), \(\sum_i a_i=h\), let \(Z_a(\xi)\) denote the rooted coarse trace with retained phases and with one arc \(U^{a_i+1}\) at each coarse edge. Then
\[
  D_{h,m}(\xi)=\frac{m}{M}\sum_{|a|=h} Z_a(\xi).
\]
To see the factor, expand the original trace by its \(h\)-element unphased positions and choose a retained position to root it. Every original labelled path-mask term has \(M\) such choices. Rotate the chosen root to zero; for every resulting rooted compressed word and composition there are exactly \(m\) inverses specified by the original time origin. This counts time indices with their markings even if position values repeat or the underlying word is periodic. The free holes on each arc contract to the true matrix power by multiplication.

Let \(T_n\) be the original occupation coefficient of \(\operatorname{Tr}(D_\xi U)^m\). Then the exact coefficient identity is
\[
 [\xi^k]D_{h,m}=\sum_{a\ge0,\,|a|=h}T_{k+a}\prod_z\binom{k_z+a_z}{a_z}.
\]
Therefore \(\mathbb E|D_{h,m}|^2\) is exactly the announced marked combination. For square-free original occupations, the weight for a pair at difference mass \(j=\tfrac12\|n-n'\|_1\le h\) is \(\binom{m-j}{h-j}\). At repeated original sites the weight is different; merely estimating repeats among **retained** time slots, as below, does not control this unmarking error.

## A local unitary gain for every fixed marked coarse graph

Fix two compositions and a time-slot matching bijection, comparing undirected coarse cycles on \(M\) labelled time slots. Let \(d\) count plus-exclusive coarse edges. By the conflict coloring in the [joint balanced trace result](physical_native_balanced_trace_moments.md), the plus-exclusive edges contain an induced matching of size \(\nu\ge\lceil d/12\rceil\) in the full coarse union. Two reserved retained positions, if present, cost at most four plus candidates, giving \(\nu\ge\max(0,\lceil(d-4)/12\rceil)\).

For one selected pair \((x,y)\), fix all exterior values. Its sole internal edge is a signed/oriented copy of the **actual** unitary power \(U^r\), for some \(1\le r\le h+1\). The three other touching coarse factors at \(x\) depend only on \(x\), and the three at \(y\) only on \(y\). The fixed-power flatness input thus gives \(\|f\|_2,\|g\|_2\le C_h/N\) for these two triple products. Transpose and conjugate preserve the operator norm of a unitary. Hence the local sum has modulus
\[
 \left|\sum_{x,y}f(x)(U^r)_{xy}g(y)\right|
          \le \|f\|_2\|g\|_2\le C_h N^{-2}.
\]
A conjugate or reverse edge uses the identical inequality. This buys \(N^{-1/2}\) beyond absolute summation of the seven factors, uniformly in all marks and exterior values. Distinct selected pairs have disjoint factors owing to inducedness in the full union, so their endpoint sums factor after conditioning. This elementary estimate uses the genuine local operator norm and is valid for all fixed \(h\), even if some coarse powers are too long for a bare phased saddle with a uniform quadratic gap. Other coarse arcs are literal fixed powers with the same flatness. Common arcs give absolute kernels \(\sqrt{P^{(r)}_{xy}P^{(r')}_{xy}}\) or their reversed variants, \(P^{(r)}=|U^r|^2\), all doubly substochastic with entries at most \(C_h/N\).

For \(d>0\) the remaining common graph is a forest of paths. If there are \(\nu\) selected pairs, \(k=M-2\nu\) exterior vertices and \(c\) exterior common edges, then \(2M-7\nu-2c\) exclusive factors remain. The resulting normalization power is
\[
 -2\nu-(2M-7\nu-2c)/2+(k-c)=-\nu/2 .
\]
Thus the absolute bound is \(C_h C_h^d N^{-\lceil d/12\rceil/2}\). The constants for common corridors remain bounded by substochasticity, not exponential in \(M\); each selected pair touches boundedly many coarse arcs and the total unselected exclusive coarse edges is at most \(2d\). With a prescribed repeat between two exterior retained slots there is an extra factor \(N^{-1}\), by the substochastic bridge (same component) or a single root (distinct components). The same repeat bound at \(d=0\) follows by using two nonempty substochastic bridges on the common cycle.

## Diagonal contribution and the error target

For every \(a,b\) there are at most \(C M(CM)^d\) marked coarse bijections at defect \(d>0\), by the path-fragment argument. There are \(O_h(m^{2h})\) ordered pairs of compositions. Group successive values of \(d\) by \(\lceil d/12\rceil\); for \(Cm/N^{1/24}\ll1\) this yields total \(O_h(m^{2h+13}/\sqrt N)\). Summing marked-repeat witnesses costs at most \(O_h(m^{2h+7}/N + m^{2h+19}/N^{3/2})\), by reserving the sites and grouping \(d\) by \(\max(0,\lceil(d-4)/12\rceil)\); this includes the \(d=0\) repeat estimate. Uniform control of the positive retained-occupation Wick majorant therefore removes its factorial bias just as in the one-cycle ramp. The weak polynomial range in the statement makes these quantified errors \(o(1)\).

For \(d=0\) all bijections are forward or reverse rotations. In the forward case, after identifying positions let a mixed common arc \(K_{r,s}\) have entries \((U^r)_{xy}\overline{(U^s)_{xy}}\). If \(r=s\) it is doubly stochastic. If \(r\ne s\), row and column sums are the diagonal of a fixed nonzero power \(U^{r-s}\); both \(\|K_{r,s}u\|\) and \(\|K_{r,s}^*u\|\) are at most \(C_h/\sqrt N\). Also \(\|K_{r,s}\|\le1\) and \(\|K_{r,s}\|_F\le C_h\) by entry flatness and substochastic domination. There are at most \(2h\) arcs of either non-unit length, so a normal \(P^{(1)}\) bridge of length at least \((M-2h)/(2h+1)\) can be replaced by \(J=uu^*\) with exponentially small trace error, using the actual fixed-map mixing gap and two bounded Frobenius factors. For unmatched compositions at least two exponents differ since the totals agree. From the chosen \(J\) bridge, the first and last unequal arc cost \(N^{-1/2}\) each, the intervening operator norm is at most one, and earlier/later doubly stochastic arcs fix \(u\). Thus each misaligned forward rotation contributes \(O_h(1/N+\rho_h^m)\). Aligned rotations contribute \(1+O_h(\rho_h^m)\) since every mixed arc is doubly stochastic. Reverse rotations are \(O_h(\rho_h^m)\): the same long bridge now uses the true reverse-gap contraction, and remaining arc factors have bounded norms. Their total polynomial multiplicity is harmless.

For each first composition and each of the \(M\) forward shifts there is exactly one matching second composition, preserving the signed marks on all edges. Their count after the retained-root factor is
\[
    (m/M)^2\,M\,\binom{m-1}{h}=m\binom mh .
\]
No linked-clock normalization or temporal semiclassical approximation is used in this count.

## Uniform estimate through a growing number of holes

There are constants \(C>1,c>0\) independent of the degree \(j\), the clock, and the dimension such that whenever \(0\le j\le m/4\), \(M=m-j\ge14\), and \((Cm)^{12}/\sqrt N\le1/2\),
\[
 \begin{split}
  |\|C_j\|_2^2-m\binom mj|
   &\le C^{j+1}\left[
 m^{2j+13}N^{-1/2}+m^{2j+7}N^{-1}
      + m^{2j+1}e^{-c m/(j+1)}\right],\\
  \sum_{\substack{|k|=m-j\\s(k)<m-j}}|C_j(k)|^2
   &\le C^{j+1}m^{2j+7}/N .
 \end{split}
\]
Here \(C_j(k)=[\xi^k]D_{j,m}\) and \(s(k)\) is the number of occupied sites. The same constants can be increased to cover all sufficiently large odd \(N\) in the actual fixed-kick input. To verify that no hidden degree-dependent base enters the \(d\)-series, use \(|U^r_{xy}|\le C_0^r/\sqrt N\) for every positive power. Counting a contributing coarse factor at length \(r\) costs at most \(C_0\) times an extra \(C_0^{r-1}\). There are \(O(d)\) local or leftover exclusive factors, while the sum of \(r-1\) over **all** factors of the two compositions is \(2j\). Hence the factor is \(C^{d+j+1}\), not \(C_j^d\). Untouched common corridors remain substochastic with no factors per unmarked step. One repeated bridge uses an entry bound \(C^{j+1}/N\), or two such bounds on a common closed cycle; these are absorbed by increasing the absolute \(C\). The bound \(\binom{m-1}{j}\le m^j\) on compositions and the root ratio \(m/M\le4/3\) likewise are uniform. The repeated-defect series in the preceding paragraph is \(O(C^{j+1}m^{2j+7}/N)\), by pulling out \((Cm)^4\) and summing a geometric series with ratio \((Cm)^{12}/\sqrt N\).

In the zero-defect calculation there are at most \(2j\) marked edges, so the longest bridge of normal arcs has length at least \((m-3j)/(2j+1)\); fixed physical mixing/reversal gaps then give the displayed uniform exponential. The Frobenius norms of mixed arc kernels and the row/column intensity estimate for \(U^{r-s}\) cost at most \(C^{j+1}\) in total; intermediate operator norms are at most one. When there are no marked arcs, split the full \(P\) or reversal cycle into two nontrivial factors and use its bounded Frobenius norm. These uniform estimates use the fixed-map power-flatness theorem, not a semiclassical approximation for a growing power.

## Abstract symmetric-coordinate alternative

The reversal norm gap may instead be replaced by exact coordinate transpose symmetry up to a diagonal unitary conjugation. Indeed diagonal conjugation does not change any closed path amplitude, including its occupation coefficient, by telescoping site phases. For a symmetric representative \(V=V^{\mathsf T}\), all its powers are symmetric. In the entire zero-defect calculation every reverse rotation is therefore another forward rotation, both for aligned and for misaligned compositions. All \(d>0\) and repeated-retained-site estimates are unchanged. Under the same power flatness and intensity gap, the uniform marked main term becomes \(2m\binom m j\) with the same error estimate. This is a coordinate symmetry condition, not a substitute for a basis-independent classification of antiunitary symmetries. In an abstract skew-symmetric representative \(V^{\mathsf T}=-V\) the same calculation uses \((1+(-1)^m)m\binom m j\), since the sum of all reversed coarse power exponents is \(m\). In odd clocks the original occupations themselves vanish by pairing a word with its reversal. The actual fixed kick uses the gap alternative, not these symmetric models.
