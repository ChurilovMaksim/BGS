# Actual Gabor complete-component deletion with an open memory cut: global injectivity and support-dependent ratio completion

**Native scope and main result.** Retain the unmodified physical $U_N$ at the literal coupling, all odd N, and the exact Gabor frame $E_x=|g_x\rangle\langle g_x|/N$, $J^*J=I$, $K=JU_NJ^*$ on $D=N^2$ labels of TRACE556. Let $A=e^{-(b+a)/N}, C=e^{-(b-a)/N}, v=C/A=e^{2a/N}$ for fixed $b>a>0$. We apply the established complete Eulerian-edge graph algebra and polymer-completion identity (coordinate theorem, and its weighted Gabor extension). This new result permits **coherent summation across different supports even with the actual support-dependent completing ratio** for a specified graph class, by evaluating its bounded multiplier at a common cut in label-memory space. In particular, some geometrically overloaded supports of linear size, with **unrestricted total graph length**, are genuinely deleted from the entire original positive ratio. It is not a classification of the true classical primitive W6 orbit sectors or a microscopic eigenphase limit.

For a connected Eulerian directed multigraph with k occupied vertices, $m$ directed edges, in/out degrees $n_i\ge1$, and excess $h=m-k$, define an **open cut** as follows. In some rooted directed Euler circuit, consider the chronological word of m vertex visits (one per outgoing edge, the duplicated endpoint not counted). Split this word at one position into a prefix and suffix. A vertex is *spanning* if at least one of its occurrences is in each half, and otherwise is *unspanned*. Say that the graph admits a $s$-exception cut if a choice of circuit and split has at most s unspanned vertices. This is an existence property of its directed complete graph, invariant under relabeling, **not** of a preselected representation or one particular rooted tour. For example, any graph which is the union of two directed connected spanning Eulerian multigraphs admits a zero-exception cut: start both Euler circuits at a common root and concatenate their vertex words. Two parallel copies of a directed Hamiltonian cycle are an especially simple example.

**Theorem.** For each fixed $a,b$ there is a fixed $\kappa>0$ such that the following entire class of bad connected components can be deleted in the exact complete-graph expansion of the original physical ratio $F_U(z)=\det(I-CzU_N)/\det(I-AzU_N)$, uniformly on $|z|\le1$, with $o(1)$ error:
\[
        1\le k\le\lfloor\kappa N\rfloor,
       \qquad \text{the graph admits a }\lfloor k/\log N\rfloor
                     \text{-exception cut}.                     \tag{1}
\]
All total edge multiplicities m are included and unrestricted; no spatial spread/occupation condition and no extra clock averaging is used. There is no condition on any other connected components in the original ratio. The trimmed ratio is defined by the exact complete component inclusion-exclusion and is analytic near the physical disk for each sufficiently large N. Consequently the original positive test $e^{-2a}|F_U|^2$, and each fixed finite product of such tests at possibly translated common origins and different fixed radii, have $o(1)$ uniform error when these components are removed in the respective factors. This mechanism complements the independent weighted spanning-tree deletion of spatially spread giant components (and small arbitrary supports); it is not inferred from that estimate, which requires absolute supportwise activities.

## 1. The memory contraction with bounded global support function

Recall from the companion Euler core source that $\sum E_x=I$, $E_x^2=E_x/N$, $K_{y x}=\langle g_y,U_N g_x\rangle/N$. A product of edge amplitudes around an Euler tour is the physical trace of its successive factors $E_{x_i}$ and intervening physical unitary propagations. For any abstract equality block with r occurrences, one can open its memory by $O=\sum_x E_x\otimes|x\rangle$, of norm $N^{-1/2}$; close it by $O^*$; and at intermediate occurrences apply $\sum_x E_x\otimes|x\rangle\langle x|$, of norm $N^{-1}$. These exact equalities continue to hold for overlapping/crossing memory intervals, because different memory registers are distinct tensor factors and unitary swaps merely reorder them. In particular a spanning block with r visits has cost $N^{-(r-1)}$ and its label memory is open at the chosen cut.

For an unspanned vertex with all its r occurrences in the prefix, open at its first occurrence, use the controlled operator at each of its remaining r−1 occurrences, keep the memory open to the cut, and then erase it with $\langle\mathbf1|=\sum_x\langle x|$, of norm $\sqrt D=N$. This retains the exact label summation and costs $N^{-1/2}N^{-(r-1)}N=N^{-(r-1)+1/2}$. For a vertex with all occurrences in the suffix, prepare its memory before the cut with $|\mathbf1\rangle$ of norm N, use r−1 controlled operations followed by $O^*$ at the last occurrence, giving the same cost. In particular this argument includes singletons, with cost $\sqrt N$ instead of the usual free sum $\sum E_x=I$. At the common cut, every vertex (spanning or not) now has its own open memory. All are finally closed or erased, yielding a physical operator.

For any bounded function $f$ of the entire array of vertex labels define a diagonal operator on their tensor memory space at the cut by multiplication by those values. Its operator norm is $\sup|f|$; expansion of the label basis shows that it imposes the weight **exactly**, without any discarded terms or absolute variation over microscopic paths. The norm of the resulting physical operator is at most $\|f\|_\infty N^{-h+s/2}$, where s is the number of unspanned vertices. Taking the physical trace gives
\[
 \left|\sum_{x:V\to[D]} f(x)\prod_{e:i\to j}K_{x_j,x_i}\right|
         \le \|f\|_\infty N^{1-h+s/2}.                         \tag{2}
\]
The diagonal can enforce **global injectivity** of the label map, by setting f=0 on any duplicate labels, with no inclusion-exclusion cost. In particular the exponential factor from the previous quotient-partition injectivity bound is unnecessary for this cut class. The same proof allows edges carrying arbitrary signed physical powers $JU^rJ^*$, though the ratio application below uses the original one-step K throughout and graph m counts its physical factors.

For r separate connected component graphs with cuts, use r independent physical $N$-dimensional registers. Serialize all their prefixes (on their respective register and memories) before any of their suffixes. At this common combined cut all the component labels are held jointly. Insert the diagonal weight f there, then execute all suffixes. Expansion and taking the trace on the physical tensor product gives
\[
 \left|\sum_{x} f(x)\prod_{i=1}^{r}\prod_{e\in G_i}K_{x_{e^+},x_{e^-}}\right|
     \le\|f\|_\infty \prod_{i=1}^r N^{1-h_i+s_i/2}.              \tag{3}
\]
This imposes mutual injectivity across distinct components as well, even if the cutoff depends on all their supports. Equation (3) is **not** an estimate of the sum of absolute masses over supports: it bounds their coherent joint sum for the actual specified bounded function f. The memory position of f is why the support-dependent completion is admissible here, unlike general global label contractions without such a cut.

## 2. Apply the actual completing ratio at the cut

For any set S of frame labels, let $K_{\widehat S}$ be the principal compression to the complement. It is a contraction of rank at most N, hence its ratio $F_{K_{\widehat S}}(z)$ is analytic near the closed unit disk, with $|F_{K_{\widehat S}}(z)|\le e^a$ for $|z|\le1$ (weighted Gabor graph theorem §1). Indeed on each nonzero eigenvalue the scalar quotient is bounded by $(1+C)/(1+A)\le\sqrt{C/A}$; zero eigenvalues contribute one. For each component family choose
\[
 f(x)=\mathbf1_{\{\text{all labels in the family distinct}\}}
                      F_{K_{\widehat{S(x)}}}(z),                 \tag{4}
\]
where S(x) is the union of their actual labels. This is a diagonal weight of norm at most $e^a$ and is **exactly** the support-dependent completion in the polymer difference identity. It is harmless that f may be complex and depend arbitrarily on the chosen label sets. The physical spectrum is not averaged and no substitution by a constant or approximate completion is made. Now (3) bounds each such family sum, for every z in the disk, by $e^a\prod N^{1-h_i+s_i/2}$.

The complete component algebra writes the weight of an Eulerian labelled graph M as
\[
 \omega(M) z^m=A^m z^m c(M)\det(I-vP_M)\prod_{ij}K_{j i}^{m_{ij}},
 \qquad c(M)=\frac{\prod_i n_i!}{\prod_{ij}m_{ij}!},
 \quad P_M(i,j)=m_{ij}/n_i .                                     \tag{5}
\]
We orient edges from i to j and use column-input K; transposing all labels consistently does not alter cyclic factors. The exact polymer formula for deleting a prescribed connected class is
\[
 F_K-F_{\rm trim}=\sum_{r\ge1}\frac{(-1)^{r+1}}{r!}
    \sum_{\substack{S_1,\ldots,S_r\text{ pairwise disjoint}}}
         B_{S_1}(z)\cdots B_{S_r}(z) F_{K_{\widehat{\cup S_i}}}(z), \tag{6}
\]
where $B_S$ is the signed connected bad activity on that support. This is the established exact graph inclusion-exclusion (ordered family convention). Every fixed support $k\le\kappa N$ has absolute convergent bad activity beyond the unit disk: $|K_{ij}|\le1/N$, so the constant k×k positive comparison matrix has eigenvalue $q=k/N\le\kappa<1$. The exact absolute majorant from the logarithmic cycle expansion is $(1-Aq z)/(1-Cq z)$ on positive coefficient z; its radius exceeds one. Thus finite support sums, their finite family inclusion-exclusion and subsequent infinite edge-multiplicity series can be regrouped legitimately for $|z|\le1$. This argument does **not** assert an absolutely convergent expansion of unrestricted full graph activities at the microscopic radius. The completing compression in (6) already accounts for all other components, and is analytic there.

## 3. Count abstract rooted partitions, not supports; unrestricted m

The complete coefficient of an abstract graph is invariant under relabeling, apart from its product of physical edges. For a labelled graph M with m edges, let $L(M)$ count its rooted Euler tours as vertex sequences. The companion Euler core proof gives $c(M)/L(M)\le2^h/m$ by elementary last-exit arborescence counting. Represent each graph sum, in each factor of (6), by the sum over its rooted vertex sequences with this correcting weight. The rooted chronological equality pattern is a set partition of its m positions into k blocks. It determines the abstract complete graph and its graph invariants independently of labels. If that graph admits a cut, we may evaluate its weighted injective contraction using **any** such Euler tour and cut, not necessarily the rooted sequence which counted it: the product of scalar edge factors is unchanged by reordering the same complete graph. The correcting factor $c(M)/L(M)$ uses all rooted sequences, not just good ones, so no lower bound on the number of cut-admitting rooted tours is needed. Consequently each tuple of rooted patterns in (6) can be bounded by (3)–(4) with $s_i$ the number of exceptions of a chosen witnessing cut. No factor for the number of possible cuts is required.

There is a particularly simple determinant bound valid for all m, even arbitrarily far beyond the Heisenberg time. Since $P_M$ is row stochastic, $\det(I-P_M)=0$. Telescope the determinant by rows from $I-P_M$ to $I-vP_M$, using Hadamard and the row L¹ norm. The changed row has Euclidean norm at most $v-1\le C_a/N$; every other row, changed or not, has norm at most $1+v\le C_a'$ for all N. Therefore
\[
            |\det(I-vP_M)|\le (C_a k/N)(C_a')^{k-1}.             \tag{7}
\]
No long-arc approximation or number-of-edges dependence is hidden in (7). Combining $A^m|z|^m\le1$, $c(M)/L(M)\le2^h/m$, $k/m\le1$, (7), and the factor $N^{1-h+s/2}$ in (3), the single-pattern bound is at most
\[
                    C_1^k 2^h N^{-h+s/2}.                      \tag{8}
\]
The number of possible rooted set partitions is at most $k^m/k!\le e^k k^{m-k}=e^k k^h$ (surjective maps to k named blocks, divide by k!, then use $k!\ge(k/e)^k$). We may overcount all partitions while using (8) with the worst allowed s, because every graph in (1) has $s\le s_k=\lfloor k/\log N\rfloor$ and $h\ge k-s\ge k-s_k$ (each spanning vertex contributes at least one excess visit). Thus the sum of single-pattern bounds, over all admissible k and all m, is bounded by
\[
 \epsilon_N:=\sum_{k=1}^{\lfloor\kappa N\rfloor}
     (e C_1)^k N^{s_k/2}\sum_{h\ge k-s_k}(2k/N)^h.                \tag{9}
\]
Choose $\kappa>0$ small enough that $2\kappa<1/2$ and $e^{3/2} C_1(2\kappa)^{1/2}<1/2$. For all sufficiently large N, $s_k/k\le1/\log N\le1/2$ and $N^{s_k/2}\le e^{k/2}$. Then the per-k term of (9) is bounded by $2[e^{3/2} C_1(2\kappa)^{1/2}]^k\le2^{1-k}$. For fixed k, eventually $s_k=0$, so that term tends to zero as $N\to\infty$. Geometric domination gives $\epsilon_N=o(1)$. This uses the genuine linear allowance $k\le\kappa N$ and **all** m; it is not limited to $m=o(N)$ or fixed branch count. It also shows why the equality case of simple cycles is not controlled: most or all of their labels are unspanned, and the $\sqrt N$ per exception cannot be absorbed.

Finally bound each r-family sum in (6) by first regrouping into its tuple of rooted partitions, then inserting (4) and using (3). The weights and graph factors are invariant within each such tuple, and the factor $e^a$ appears only once (for the actual completion). Summing the independent pattern bounds over all tuples, dropping all further family restrictions only in this nonnegative majorant, gives
\[
      \sup_{|z|\le1}|F_K-F_{\rm trim}|
                  \le e^a\sum_{r\ge1}\frac{\epsilon_N^r}{r!}
                  =e^a(e^{\epsilon_N}-1)=o(1).                   \tag{10}
\]
All distinct labels within and between components were imposed exactly by (4), not by an unjustified factorization. The alternating signs in (6) may be dropped after the family estimate, not before the native coherent label contraction. The ratio equality $F_K=F_U$ holds exactly by the rank-N tight-frame transfer. The stated positive-product error follows from $|F_K|\le e^a$, (10) and the elementary difference-of-products bound for fixed finitely many uniformly bounded factors. For each radius pair the admissible $\kappa$ may be reduced to the minimum of finitely many chosen constants.

## 4. Genuine overloaded supports and boundaries

The class (1) allows strongly overloaded spatial support, not just a small fixed number of labels. To see the geometry explicitly, take a fixed point of the actual F (exists by the native Anosov fixed-point count), and grid labels inside a small fixed multiple of the Planck radius $N^{-1/2}$ around that point. There are $c_*N+o(N)$ such labels for fixed positive radius. For a sufficiently small fixed $0<\kappa'<\min(c_*,\kappa)$ choose k=$\lfloor\kappa' N\rfloor$ of them. The Gaussian geometry weights from the weighted Gabor source satisfy $E_{ij}^{1/2}=\exp[-cN\operatorname{dist}(x_i,F x_j)^2/2]\ge c_{**}>0$ uniformly on this support, by Lipschitz continuity and the fixed point. Thus its maximum internal weighted row is of order N, far outside that source's polynomial or polylogarithmic spread conditions. All theorems use the exact untrimmed K and no change of map. Moreover the fixed-time leading Gaussian overlap formula (FM013, applied to two possibly different centers) gives actual $|K_{ij}|\ge c_r/N$ for such bounded relative scaled displacements, for all large N: the covariance is uniformly bounded and nonsingular at one step, the leading Gaussian modulus has a positive lower bound there, and higher packets and other comb images have vanishing errors. Hence a doubled Hamiltonian cycle on this support gives a genuine nonzero graph coefficient: $P_M$ is the directed cycle permutation, its determinant factor $1-v^k$ is nonzero and the edge weights are not zero. It admits a zero-exception cut. This demonstrates that the newly deleted large, spatially overloaded class is nonvacuous for the physical map, and that its summation argument differs materially from the weighted support-spread one. No inference about its total mass before cancellation is made.

The theorem still excludes almost simple giant cycles, graphs lacking a common cut up to the allowed exceptions, or support sizes exceeding the chosen small linear constant. A graph may be connected and Eulerian with every vertex visited repeatedly yet admit no suitable cut; no converse combinatorial claim is made. Primitive orbit restrictions can impose additional temporal/geometric constraints not represented by these edge equalities, and the actual W6 unmatched phase interference has not been identified with the complement of (1). Thus (10) is a true physical positive-ratio deletion with exact support-dependent completion, but not an evaluation of the surviving graph class, a density theorem, or Sine₂/J₂ closure.
