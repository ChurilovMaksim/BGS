# Complete directed edge graphs absorb every fermionic reconnection sign, with actual positive-ratio deletion of dense small-support components

**Native scope.** Use the literal physical unitary $U_N$ in its position basis, along all odd dimensions for the eventually verified native flatness $\max_{ij}|(U_N)_{ij}|\le L/\sqrt N$ (fixed L, FM-021). No phase average other than the original common scalar origin is used. We resum every boson/fermion cycle-cover decomposition of a specified complete directed edge-multiplicity graph into its empirical Markov determinant. We then delete a nontrivial class of complete **connected components**, uniformly on the actual bounded physical determinant ratio, irrespective of how large or coherent the other components are. This is a new nonperturbative physical truncation, not an evaluation of the surviving connected sparse/large components or the BGS limit.

Fix $b>a>0$, $A=e^{-(b+a)/N}$, $C=e^{-(b-a)/N}$, $T=C/A=e^{2a/N}$, and write
\[
 F_Q(z)=\det(I-Cz Q)/\det(I-Az Q)
\]
for any principal compression Q of U in its original basis (the empty compression has ratio 1). The actual positive pin is $Z_N(z)=e^{-2a}|F_U(z)|^2$, averaged over $|z|=1$. Both physical radii are interior.

## 1. Complete directed edge-multiplicity algebra

Let X be an N×N matrix of commuting independent formal indeterminates. For a finite nonnegative integer array M=(m_ij) put $n_i=\sum_j m_{ij}$ and $m=\sum_i n_i$. Call M Eulerian if $\sum_j m_{ij}=\sum_j m_{ji}$ for every i. Its occupied support is $S=\{i:n_i>0\}$; its connected components are those of the underlying undirected graph of its directed **nonzero** edges, including any singleton with a self-loop. On S let $P_M(i,j)=m_{ij}/n_i$, a row-stochastic matrix. Use the empty graph conventions below. The coefficient of $X^M=\prod_{ij} X_{ij}^{m_{ij}}$ in the reciprocal determinant is zero for non-Eulerian M and, for Eulerian M, equals
\[
 c(M)=\frac{\prod_i n_i!}{\prod_{ij}m_{ij}!}.
\tag{1}
\]
This is the usual elementary directed cycle form of MacMahon's master identity; for self-contained verification, use $\det(I-X)^{-1}=\exp(\sum_{\ell\ge1}\operatorname{Tr}X^\ell/\ell)$ as formal series. Its degree-m coefficient is the permutation cycle sum divided by m!, enumerating all local bijections of incoming to outgoing labeled half-edges with weights equal to their edge products. For prescribed M, first label the m copies of directed edges by the m distinct slot labels; there are $m!/\prod m_{ij}!$ choices of edge types, no bijections from source to target slots unless M is balanced, and $\prod n_i!$ in that case, since each vertex independently bijects its incoming slots to outgoing slots. Dividing by m! proves (1); equivalently expand each permutation cycle in the trace and label its outgoing edges. This includes loops and repeated edges and does not diagonalize X.

The determinant numerator $\det(I-TX)$ expands as the sum over vertex-disjoint directed cycles, each chosen edge carrying factor T and each cycle sign −1. A selected collection with vertex set R⊂S and successor permutation π on R consumes exactly one edge per selected vertex; write its multiplicity matrix as E_R. Its contribution to the coefficient of $X^M$ is $(-1)^{c(\pi)}T^{|R|}c(M-E_R)$ if the required edges are present, otherwise zero. The exact factorial ratio is $c(M-E_R)/c(M)=\prod_{i\in R}m_{i,\pi(i)}/n_i$. Hence **all fermionic reconnections of the entire graph, not merely a selected pairing, resum exactly**:
\[
 \boxed{[X^M]\frac{\det(I-TX)}{\det(I-X)}=c(M)\det(I-T P_M).}
\tag{2}
\]
Non-Eulerian M still vanish. Both factors in (2) multiply across the genuine connected components; the block of $P_M$ for each component is stochastic. In particular every component contributes at least one factor $1-T$ to the determinant (at the constant-source point this is complete cancellation per nonempty component). No approximate mixing assumption for $P_M$ is made, and no bound on its nontrivial eigenvalues is used. On physical substitution $X=A z U$, a graph's contribution is
\[
 \omega(M) z^m=A^m c(M)\det(I-T P_M)\left(\prod_{ij} U_{ij}^{m_{ij}}\right)z^m.
\tag{3}
\]
This is an exact formal graph series for the actual ratio, retaining every native phase. It initially converges in a neighborhood of zero; we will **not** assume absolute convergence at the microscopic physical radius. When referring to the deletion of a graph class, we mean coefficientwise deletion of (3) and its explicitly constructed analytic representative below.

## 2. A signed polymer identity that remains bounded at the physical pin

For each candidate nonempty vertex set S, declare any prescribed class of **connected** Eulerian graphs with occupied support exactly S to be bad. (The declaration may depend on k=|S|, total edge count, N, etc., but uses only the graph, not its cycle-cover decomposition.) Let
\[
 B_S(z)=\sum_{M\ \mathrm{bad}\ \mathrm{connected,\ supp}=S}\omega(M)z^{m(M)}
\]
be its signed component activity. Suppose each $B_S$ is analytic on a neighborhood of the closed unit disk, and put $\varepsilon_N=\sum_{\emptyset\ne S\subset[N]}\|B_S\|_{\infty,|z|\le1}$. These will be verified for the classes below; there are only finitely many candidate sets. By multiplicativity across components and inclusion-exclusion, the exact difference between the physical formal ratio and the ratio with **all** bad components excluded is
\[
 F_U(z)-F_{\rm trim}(z)=
 \sum_{\substack{\mathcal B\ne\varnothing\\\text{pairwise disjoint sets}}}
 (-1)^{|\mathcal B|+1}\left(\prod_{S\in\mathcal B} B_S(z)\right) F_{U_{\widehat{\cup\mathcal B}}}(z).
\tag{4}
\]
Here $U_{\hat I}$ deletes all the vertices in I, and the sum is over unordered families of sets, each once. Every graph with r actual bad components contributes to the right exactly once by $\sum_{j=1}^r(-1)^{j+1}\binom rj=1$. Two overlapping support sets cannot be distinct components of one graph. The completing compression retains **every** possible other graph, including arbitrarily large ones or other bad components. For all compressions Q, $\|Q\|\le1$, so all their denominator zeros lie outside $|z|\le1$. For any $|\lambda|\le1$, the scalar inequality
\[
 \left|\frac{1-C\lambda}{1-A\lambda}\right|\le\frac{1+C}{1+A}\le\sqrt{C/A}
\]
holds: the disk Möbius map attains maximum on the circle, where the squared ratio is decreasing in $\Re\lambda$ because $(C-A)(1-AC)>0$. The second follows by squaring and expanding $(C-A)(1-AC)\ge0$. Use eigenvalues of zQ counted with algebraic multiplicity, not singular values; $|z|\le1$ implies that $|F_Q(z)|\le(C/A)^{\dim(Q)/2}\le e^a$. Thus (4) defines an analytic trimmed ratio on the physical disk with exact prescribed Taylor coefficients, and its error satisfies
\[
 \boxed{\sup_{|z|\le1}|F_U-F_{\rm trim}|\le e^a(e^{\varepsilon_N}-1).}
\tag{5}
\]
In fact the pairwise-disjoint sum is bounded by the unrestricted subset sum $\prod_S(1+\|B_S\|)-1$. All manipulations of the full graph series were formal or within its initial analytic germ; (4) continues it via finitely many bounded analytic compression ratios, so no sum of absolute full graph amplitudes is assumed at |z|=1. The error for the actual positive scalar $e^{-2a}|F|^2$ is also $O_a(\varepsilon_N)$ if $\varepsilon_N=o(1)$, uniformly in the one origin. For each fixed finite list of translated fixed radius pairs, the same statement applies factorwise to their joint products, by uniform boundedness. Also Parseval gives $\sum_h|f_h-f_h^{\rm trim}|^2\le e^{2a}(e^{\varepsilon_N}-1)^2$. These are actual physical comparisons, not a phase-ensemble norm.

## 3. Dense small-support components are unconditionally negligible at the physical pin

The exact cycle expansion of the ratio and the triangle inequality for **coefficients on a small support only** give the positive majorant
\[
 1+\sum_{m\ge1}\sum_{M:\mathrm{supp}M\subset S,\,m(M)=m}|\omega(M)| R^m
 \le \exp\left(\sum_{d\ge1}\frac{|A^d-C^d|}{d} R^d\operatorname{Tr}|U_S|^{[d]}\right).
\tag{6}
\]
Here $|U_S|$ in this display denotes the entrywise nonnegative matrix, and $|U_S|^{[d]}$ its ordinary d-th matrix power, not entrywise modulus of $U_S^d$. To prove (6), expand both exponentials as formal cycle sums, and for each coefficient replace every product of edge amplitudes and source factors by absolute values; grouping by M can only reduce the left. The scalar bound $|A^d-C^d|/d\le C-A\le 2a/N$ follows by factoring a difference of powers (or the mean value theorem). For k=|S|, native flatness implies $\operatorname{Tr}|U_S|^{[d]}\le k q_k^d$, $q_k=Lk/\sqrt N$: every row sum is at most q_k, so every diagonal entry of its d-th power is at most q_k^d. On $R=(2q_k)^{-1}$, the exponent in (6) is at most $(2a k/N)\sum_{d\ge1}2^{-d}=2a k/N$. For k<<√N this radius is strictly above one and the small-support series is absolutely convergent there. Consequently, declaring bad all connected components on S whose total edge multiplicity is $\ell\ge \ell_k$, one has
\[
 \|B_S\|_{\infty,|z|\le1}\le C_a(k/N)(2Lk/\sqrt N)^{\ell_k}.
\tag{7}
\]
We have used $e^{2a k/N}-1\le C_a k/N$ and $R^{-m}\le R^{-\ell_k}$ for the tail. This bound concerns connected graph activities on this small support; it neither assumes phase independence nor takes absolute values of the large completing compression in (4) before its true determinant cancellation.

**First deletion.** Fix $0<\kappa<1/2$ and let $K_N=\lfloor\kappa\log N/\log\log N\rfloor$. For $1\le k\le K_N$, take $\ell_k=2k-1$, and no bad supports for k>K_N. Summing (7) using $\binom Nk\le(eN/k)^k$ gives
\[
 \varepsilon_N\le C_a\sum_{k=1}^{K_N}\frac{k}{N}(eN/k)^k(2Lk/\sqrt N)^{2k-1}
 \le N^{-1/2+\kappa+o(1)}=o(1).
\tag{8}
\]
Indeed each term is at most $N^{-1/2} (C_L k)^k$ times a fixed constant: the powers of N are $N^{-1}N^k N^{-(2k-1)/2}=N^{-1/2}$ and those of k are $k\cdot k^{-k}k^{2k-1}=k^k$. For k≤K_N, $k\log(C_Lk)\le(\kappa+o(1))\log N$ uniformly; the number of terms is $N^{o(1)}$. Thus every isolated occupied vertex with any positive self-loop multiplicity is removed (k=1), and more generally all dense small-support connected components with at least $2k-1$ edges are removed, **even within arbitrary other physical graph components**, with the stated actual uniform pin error. No bound on total clock was needed.

**Second deletion (growing supports).** For fixed η>0 and $0<\delta<\eta/[2(1+\eta)]$, take $K_N=\lfloor N^\delta\rfloor$, $\ell_k=\lceil(2+\eta)k\rceil$. Again use (7). For large N, $2Lk/\sqrt N<1$ throughout this range, so omit the ceiling in the exponent for the upper estimate. The logarithm of the factor apart from $C_a k/N$ is at most
\[
 k[-(\eta/2)\log N+(1+\eta)\log k+O_{a,L,\eta}(1)]\le-c_\eta k\log N
\]
for a fixed $c_\eta>0$ depending also on the strict δ gap. Hence $\varepsilon_N\le C_a N^{-1}\sum_{k=1}^{K_N}k N^{-c_\eta k}=O(N^{-1-c_\eta})$. These genuinely growing short-support, high-repetition components also vanish in (5), even when their total edge multiplicities are unrestricted. Both deletion classes can be united by summing their bounds. The rate constants refer to actual fixed microscopic radii and native eventual flatness; no effective dimension startup is asserted.

**Boundary.** (2) is exact sign resummation for the complete directed edge graph; (5)–(8) are a real physical ratio estimate after removing the indicated entire graph components. No control of the remaining giant or sparse components (including the single-loop trace channel) is supplied. In particular no equality to the projected W6 matched reference, no full signed unmatched bound, no marked unweighted Ward, and no weak Sine₂ or canonical J₂ conclusion follows. We do not identify the coordinate-edge graph partition with the primitive W6 orbit partition or infer that their selected matched components coincide. The combinatorial reciprocal determinant coefficient is the elementary MacMahon master theorem; its full proof is included and no priority claim for (1) is made. The physical compression-completed deletion is independent of any use of an auxiliary per-site phase average.
