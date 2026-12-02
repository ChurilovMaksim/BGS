# The full equal-edge sector for nonflat intensities in a growing window

**Scope.** This is an estimate on one positive sector, not on the full signed trace, a Haar limit, or the physical complement. It extends the fixed collision scale in [TRACE-089](collision_crossover.md) and the exactly flat intensity calculations in the [Gaussian comparison](gaussian_equal_edge.md). The argument is uniform under fixed constants \(C,\rho\) below; no enlarged interval in the physical coupling is certified by this note.

Let \(U\) be \(N\)-dimensional unitary, let \(P_{ab}=|U_{ab}|^2\), and let \(J_{ab}=1/N\). Suppose
\[
 \max P_{ab}\le C/N,\qquad \|P-J\|_{2\to2}\le\rho<1 .
\]
For a rooted cyclic word \(x\) of length \(m\), let \(n(x)\) count its ordered edge multiplicities and let \(a(x)=\prod_i U_{x_i,x_{i+1}}\). Write \(B_{N,m}=\sum_{n(x)=n(y)} a(x)\overline{a(y)}\). For \(m\to\infty\), \(m=o(N^{2/3})\),
\[
 B_{N,m}=(1+o(1))G_{N,m}
 =(1+o(1))m\frac{\sinh\lambda_N}{\lambda_N},\qquad
 G_{N,m}=\frac{m!}{N^m}\left[\binom{N+m}{m+1}-\binom N{m+1}\right],\quad
 \lambda_N=\frac{m(m+1)}{2N}.
\]
The relative assertion includes \(\lambda_N\to\infty\).

## Numbered edges and the exact recovery factor

Number all occurrences of oriented edges at positions of \(x\), even when their types coincide. Let \(\gamma(i)=i+1\bmod m\); write \(d(x)=\prod_{ab}n_{ab}(x)!\). Reconnecting the next edge by a permutation \(\sigma\) preserving the labels at the positions gives a single tour exactly when \(\sigma\gamma\) is one cycle. This order has \(m\) possible numbered starts. Conversely any rooted \(y\) with the same edge table has exactly \(d(x)\) numberings compatible with \(x\), including words with nontrivial periodicity. Each such numbering recovers a unique reconnection and start. Thus
\[
 \frac{B_{N,m}}m
 =\sum_{\sigma:\,\sigma\gamma\ {\rm one\ cycle}}
  \sum_x \frac{\prod_iP_{x_i x_{i+1}}}{d(x)}
       {\bf1}\{x_{\sigma(i)}=x_i\ \forall i\}.
\]
The \(P=J\) comparison after dropping \(d(x)\) is precisely the complex Gaussian trace moment divided by \(m\): the exact moments of independent entries insert \(n_{ab}!\) on each edge. At rank \(k=m-\#\operatorname{cycles}(\sigma)\), the inner comparison equals \(N^{-k}\).

## Nonflat recovery, with growing permutation rank

Put \(E=P-J\). A row or column of \(E\) has squared Euclidean norm at most \((C-1)/N\). From \(P^g-J=E^g\) it follows that \(\sup_{ab}|N(P^g)_{ab}-1|\le b_g\) with \(b_1=C+1\) and \(b_g=(C-1)\rho^{g-2}\) for \(g\ge2\); for \(\rho=0\) read \(\rho^0=1\). These \(b_g\) are summable.

For \(\sigma\) with \(s>0\) moved positions, \(2\le s\le2k\), compress the unmarked intervals between them. Their positive durations \(g_j\) sum to \(m\); the unrestricted weighted label sum for this \(\sigma\) is now the product sum of \((P^{g_j})_{a_j a_{j+1}}\) over \(s-k\) independent labels. The single-cycle condition, after contracting the fixed positions in \(\sigma\gamma\), depends only on the relative permutation of the \(s\) positions in their cyclic order. For each such relative pattern we can average over uniformly chosen supports. A uniformly rooted support has durations uniformly distributed among positive compositions of \(m\) into \(s\) parts. The quantities used for the error (minimum gap, sum of errors, product of errors) are invariant under cyclic rerooting, so this distribution is legitimate even if the relative pattern was initially numbered from the smallest position.

For \(j<s\) specified durations the probability of prescribed values is at most \(((s-1)/(m-1))^j\), by their exact composition count, maximized at all values one. With \(D=\sum_g b_g\), the nonempty proper terms of the expansion of \(\mathbb E\prod(1+b_{g_j})\) sum to at most \(\exp(Ds(s-1)/(m-1))-1\); the full term is at most \((\sup_g b_g)(D(s-1)/(m-1))^{s-1}\), by ignoring one constrained coordinate. Thus whenever \(s^2/m=o(1)\), the upper averaged unrestricted sum is \((1+o(1))N^{-k}\). The expected sum of the \(b_{g_j}\) and probability of a duration below four are \(O(s^2/m)\). With probability \(1-o(1)\) the supports therefore have all gaps at least four and total error \(o(1)\), yielding unrestricted label sum \((1+o(1))N^{-k}\).

On these supports restore the denominator by excluding any repeated oriented edge. To impose equality of edges at positions \(i\ne j\), introduce their at most four additional marked nodes. The finitely many new transition factors cost at most \(C/N\) each; untouched gaps cost at most \(e^{o(1)}\) relative to their flat model, and every new independent equality reduces the available labels by \(N\). For disjoint edges with at most one old marked endpoint the two new equalities have rank two. If both edges contain an old endpoint, each still has an unmarked endpoint since old gaps are at least four; their equality has rank at least one, and there are \(O(s^2)\) such pairs. Neighboring repeated edges require all three consecutive coordinates to coincide; they have at most one old mark and give rank two. The weight lost is accordingly
\[
 O_C\big(N^{-k}(m^2/N^2+s^2/N)\big).
\]
Outside this exceptional set \(d(x)=1\). For the identity permutation the compressed weight is \(\operatorname{Tr}P^m=1+O((C-1)\rho^{m-2})\); this follows by bounding the Frobenius norms of the two outer \(E\) factors in its trace. Directly marking the repeated-edge positions loses \(O_C(m^2/N^2)\) for \(m\ge3\), since rank is two before any old marks.

Finally choose \(K\) with \(1+m^2/N=o(K)\) and \(K=o(\sqrt m)\), possible because \(m^3/N^2\to0\). The rank-\(k\) permutation count, without its single-cycle restriction, is at most \([m(m-1)/2]^k/k!\), by expanding \(\prod_{j<m}(1+j z)\). Each nonidentity summand is at most \(C^{2k}N^{-k}\) even without the denominator. The tails \(k>K\) are \(o(1)\), using \(k!\ge(k/e)^k\); this holds for the Gaussian comparison also. On smaller ranks the uniform relative comparisons just proved apply. The Gaussian comparison divided by \(m\) is at least one. Its exact expression is
\[
 \frac{G_{N,m}}m=\frac{\prod_{j=1}^m(1+j/N)-\prod_{j=1}^m(1-j/N)}{2\lambda_N}.
\]
The logarithm remainders are \(O(m^3/N^2)\); when \(\lambda_N\to0\), dividing this error by \(\lambda_N\) gives \(O(m/N)\). This proves the claimed relative estimate.

## The single-time ceiling and its exact width

If \(R_{N,m}=|\operatorname{Tr}U^m|^2-B_{N,m}\) is the complementary signed sector, then \(0\le 1+R_{N,m}/B_{N,m}\le N^2/B_{N,m}\). For \(m=\lfloor a\sqrt{N\log N}\rfloor\) the positive sector is asymptotic to \(N^{(1+a^2)/2}/(a\sqrt{\log N})\), so \(R_{N,m}/B_{N,m}\to-1\) whenever \(a>\sqrt3\). More precisely, if
\[
 \frac{m^2}{2N}=\frac32\log N+\frac12\log\log N+\frac12\log3+t+o(1),
\]
then \(B_{N,m}/N^2\to e^t\). This is only the crossing of the absolute unitary ceiling by the positive sector, not the physical onset of cancellation.

**Provenance and audit.** Proof adapted from §§3–4 of the submitted 1 December 2026 edge-interference note (SHA-256 872d92c821a0ff8047218227a7f1dde90db02b076ea0cd167017ce9425fe94aa), with independent reread of the marked-node recovery and rank estimates. See the [exact finite replay](../../computations/verification/replay_edge_occupation_addition_20261201.py). The replay does not certify the asymptotic inequalities.
