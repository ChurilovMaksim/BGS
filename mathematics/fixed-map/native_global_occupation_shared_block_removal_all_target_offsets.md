# Global equal-occupation logarithmic shared-block deletion with unrestricted remainder

**Registry:** BGS-TRACE-1385.

# Signed removal of shared blocks with unrestricted remainders {#sec:shared-block-global-occupation}

Let $M$ denote the bare step in an orthonormal eigenbasis of the kick generator. Put $P_{ij}=|M_{ij}|^2$, $J_N=N^{-1}\mathbf1\mathbf1^{\mathsf T}$, and $p_*=\max_{i,j}P_{ij}$. We use the established estimates $$\|P-J_N\|_{2\to2}\leq\rho<1,\qquad
 p_*\leq C N^{-c_0},
 \label{eq:shared-block-stochastic-hyp}$$ with constants independent of $N$. A rooted cyclic word $\mathbf i=(i_0,\ldots,i_{m-1})$ has amplitude $$a(\mathbf i)=\prod_{r\bmod m} M_{i_{r+1},i_r}.$$ Write $\mathcal O_m$ for the set of ordered pairs of words with equal occupations, that is, with equal multiplicity of each label. Hence on $\mathcal O_m$ the two physical kick phases cancel exactly, for every real value of the coupling. We establish cancellation of certain unions inside $\mathcal O_m$, without imposing any alignment on the remainders of the words.

::: theorem
[]{#thm:shared-block-logarithmic-union label="thm:shared-block-logarithmic-union"} Fix $0<a<b$ and $A>0$. There is a constant $C_A$ such that the following holds uniformly for $aN\leq m\leq bN$. In each of the two cyclic position sets choose a deterministic collection of intervals of lengths at least $L\geq C_A\log N$. In each collection the intervals are pairwise disjoint, and the position immediately following any interval belongs to no interval of that collection. The two collections need not have the same lengths or positions.

A candidate event matches an entire source interval with an entire target interval of the same length, coordinate by coordinate, and requires that their two immediately following labels be different. Let $\mathcal E$ be the union of all these candidate events, intersected with $\mathcal O_m$. Then $$\left|\sum_{(\mathbf i,\mathbf j)\in\mathcal E}
             a(\mathbf i)\overline{a(\mathbf j)}\right|=O(N^{-A}).
 \label{eq:shared-block-logarithmic-cancel}$$ Every member of the union is counted once. There is no condition on the remaining word positions other than the full occupation equality.
:::

::: proof
*Proof.* Introduce $U(z)=\operatorname{diag}(z_1,\ldots,z_N)M$ with $z\in\mathbb T^N$. Integration of the pair of cyclic amplitudes built from $U(z)$, against normalized Haar measure on this auxiliary torus, is exactly the projector onto $\mathcal O_m$. This is a finite Fourier identity, not an assumption of independent physical phases.

Expand the union by inclusion--exclusion over nonempty sets of candidate edges. The edge set is a bipartite graph on the participating interval occurrences. A connected component $C$ identifies all its block words, with common length $\ell_C\geq L$, and common first and last labels $s_C,e_C$. Let $n_s(C),n_t(C)\geq1$ be its numbers of source and target occurrences, and set $d_C=n_s(C)+n_t(C)$. For each participating vertex $v$, retain the label $y_v$ immediately following its interval. The separation hypothesis ensures that these are distinct positions in their own word and outside every retained block; their values are not required to differ except where stipulated by the candidate tests.

At fixed $z$ all internal edges of a component contribute $$\prod_{r=0}^{\ell_C-2}
 U(z)_{x_{r+1},x_r}^{\,n_s(C)}
 \overline{U(z)_{x_{r+1},x_r}}^{\,n_t(C)} .$$ The outgoing edges of the block occurrences have factors $U(z)_{y_v,e_C}$ or their conjugates, respectively. Summing over the other labels between $y_v$ and the first label of the next participating interval in its own cyclic word gives one entry of a power of $U(z)$, or its conjugate. Those powers are unitary; all these entries have modulus at most one. In particular they do not depend on any $e_C$ or internal label except through the specified first and exit labels. The candidate mismatch factors are precisely $\mathbf1_{y_v\ne y_w}$ for the selected edges $(v,w)$.

Group inclusion--exclusion terms according to the partition of the participating vertices into connected components, with unused vertices left as singletons. Apart from its mismatch factors, the contracted network depends only on this partition. For fixed exit labels, the coefficient of a nonsingleton component is $$c_C(y)=\sum_{\substack{F\subseteq G_C(y)\\ (C,F)\ {\rm connected}}}
                  (-1)^{|F|},$$ where $G_C(y)$ consists of the allowed candidate edges on $C$ for which the exit labels differ. The overall sign is minus the product of these coefficients. This grouping imposes no condition on the unselected cross-component edges.

We use the bound $$|c_C(y)|\leq d_C^{2(d_C-1)}.
 \label{eq:shared-block-graph-coeff}$$ Indeed, fix a strict edge ordering on $G_C(y)$. Every connected spanning subgraph has a unique minimum spanning tree $T$ under Kruskal's algorithm. For a fixed $T$, the subgraphs giving that tree are precisely $T\cup S$, where $S$ is any subset of the nontree edges later than every edge on their respective $T$-paths. The alternating sum over this Boolean interval has modulus at most one. The number of spanning trees is at most $d_C^{2(d_C-1)}$, proving [\[eq:shared-block-graph-coeff\]](#eq:shared-block-graph-coeff){reference-type="eqref" reference="eq:shared-block-graph-coeff"}. In particular, a two-vertex component has coefficient exactly minus its mismatch indicator.

For every two-vertex component, summation over its common internal labels gives $P^{\ell_C-1}_{e_C,s_C}$. Write this as $$J_N(e_C,s_C)+R_C(e_C,s_C),\qquad
 |R_C(e_C,s_C)|\leq\rho^{\ell_C-1}.$$ Any term containing even one $J_N$ factor vanishes identically: with the other variables fixed, the sum over the corresponding last label is $$\sum_e U(z)_{y_v,e}\overline{U(z)_{y_w,e}}
                      =\mathbf1_{y_v=y_w},$$ which annihilates that component's mismatch indicator. The other factors, including the coefficients [\[eq:shared-block-graph-coeff\]](#eq:shared-block-graph-coeff){reference-type="eqref" reference="eq:shared-block-graph-coeff"}, are independent of this last label. Thus every two-vertex component may be replaced simultaneously by $R_C$, with no combinatorial expansion loss.

For $d_C\geq3$, the absolute internal weight is bounded by a stochastic path weight times $p_*^{(d_C-2)(\ell_C-1)/2}$, since $P^{d_C/2}\leq Pp_*^{(d_C-2)/2}$ entrywise. Summing the common entire label sequence therefore costs at most $N p_*^{(d_C-2)(\ell_C-1)/2}$. For each two-vertex component, summing its first and last label after taking the absolute value costs at most $N^2\rho^{L-1}$. The unitary gap factors and outgoing entries are bounded by one.

Let $v$ be the number of participating vertices, $r$ the number of two-vertex components. Thus $v=2r+\sum_{d_C\geq3}d_C$. The exit labels cost at most $N^v$, and [\[eq:shared-block-graph-coeff\]](#eq:shared-block-graph-coeff){reference-type="eqref" reference="eq:shared-block-graph-coeff"} costs at most $v^{2v}$. The resulting fixed-partition bound is at most $$\begin{aligned}
 &v^{2v}N^{v+2r+\#\{C:d_C\geq3\}}
 \rho^{r(L-1)}
 p_*^{(L-1)\sum_{d_C\geq3}(d_C-2)/2}\\
 &\hspace{30mm}\leq v^{2v}N^{2v}\rho^{v(L-1)/6}.
\end{aligned}$$ Here $p_*\leq\rho$ for sufficiently large $N$, with $\rho>0$ chosen in [\[eq:shared-block-stochastic-hyp\]](#eq:shared-block-stochastic-hyp){reference-type="eqref" reference="eq:shared-block-stochastic-hyp"}, and $d-2\geq d/3$ for $d\geq3$.

There are at most $2bN$ available vertices. Choosing $v$ participants costs at most $(2bN)^v$, and partitioning them at most $v^v$. The sum of all absolute partition bounds with $v$ participants is consequently at most $$\big[(2bN)^4N^2\rho^{(L-1)/6}\big]^v.$$ For $L\geq C_A\log N$ the bracket is at most $N^{-A-2}$, upon increasing $C_A$ as necessary. Summing over $v\geq2$, and integrating over $z$, proves [\[eq:shared-block-logarithmic-cancel\]](#eq:shared-block-logarithmic-cancel){reference-type="eqref" reference="eq:shared-block-logarithmic-cancel"}. The exact inclusion--exclusion identity gives once counting. ◻
:::

The next result dispenses with separation on one side when there is only one selected source block. Overlaps of the target blocks will then force periodicity inside the fixed source block, which supplies an additional small factor.

::: theorem
[]{#thm:shared-block-all-target-offsets label="thm:shared-block-all-target-offsets"} Fix $0<a<b$, $A>0$, and one directed source interval of length $L\geq C_A\log N$, where $L=o(N)$. For every cyclic target starting position, take the event that its length-$L$ target substring equals this entire source block and that the two following labels differ. Let $\mathcal E_{\mathrm{all}}$ be their once-counted union intersected with $\mathcal O_m$. Then, uniformly for $aN\leq m\leq bN$, $$\left|\sum_{(\mathbf i,\mathbf j)\in\mathcal E_{\mathrm{all}}}
                  a(\mathbf i)\overline{a(\mathbf j)}\right|
              =O(N^{-A}).
 \label{eq:shared-block-all-target-cancel}$$ In particular, no disjointness or separation is imposed on the target intervals.
:::

::: proof
*Proof.* Use the same exact finite Fourier projector and expand by inclusion--exclusion over nonempty sets $T$ of target starts. Write $S_T$ for one intersection's signed sum. A singleton start has the same row-orthogonality cancellation as above: replace $P^{L-1}_{e,s}$ by $1/N$, sum the two outgoing edges, and use the exit mismatch. There are at most $N^4$ choices of first, last and two exit labels. The residual bound is $N^4\rho^{L-1}$, so all $m$ singleton terms together satisfy the required estimate.

Suppose $q=|T|\geq2$. List the target starts cyclically. Let $d_1,\ldots,d_q\geq1$ be the successive gaps, with $\sum d_j=m$. The union of target directed edges internal to the matching blocks has cardinality $$B=\sum_{j=1}^q\min(d_j,L-1).$$ To see this, consider the segment from any start to the next one. It has exactly its first $\min(d_j,L-1)$ edges covered by some internal block edge: earlier starts cannot extend farther than the immediately preceding start. This counting also applies across the cyclic seam.

Let $x_0,\ldots,x_{L-1}$ be the common source sequence. Every covered target edge and its endpoints are determined by these labels, subject to consistency. Choose one target occurrence as anchor. Its internal edges paired with those of the source give $\prod_{r=0}^{L-2}P_{x_{r+1},x_r}$. Every other covered target edge contributes a modulus at most $\sqrt{p_*}$, and there are $B-L+1$ such distinct edges. This counts physical edges, not their occurrence multiplicities.

Retain the source exit label and those target exit labels which do not already lie inside a matched block. If a target start's following gap is at most $L$, its exit is inside the next block. Hence the number of free target exit variables is at most $c=\#\{j:d_j\geq L-1\}$. The remaining unconstrained path portions sum exactly to entries of unitary powers, of modulus at most one. Bounding mismatch tests by one, the sum over the source sequence is at most $N$, the source exit costs $N$, and the free target exits cost at most $N^c$. This proves $$|S_T|\leq N^{2+c}p_*^{(B-L+1)/2}.
 \label{eq:shared-block-overlap-basic}$$ If there is a gap $d<L$, the successive overlapping target occurrences force $x_{d+r}=x_r$ for $0\leq r<L-d$. In the stochastic sum of the source sequence, there are $L-d$ forced later labels. Each costs at most $p_*$, while the unconstrained transitions sum to one by column stochasticity. Thus $$|S_T|\leq N^{2+c}p_*^{(B-L+1)/2+L-d}.
 \label{eq:shared-block-overlap-periodic}$$ These bounds hold before the auxiliary phase integration.

If every gap satisfies $d<L-1$, then $B=m$ and $c=0$. All these intersection terms together have absolute sum at most $2^m N^2p_*^{(m-L+1)/2}$, which is smaller than every negative power of $N$.

Otherwise distinguish a gap $d\geq L-1$, and designate the start just after it as the first. There are at most $m$ choices of this start. The distinguished final gap is determined by the other gaps, gives $L-1$ to $B$, and costs at most $N$ as an exit. Allowing all such representations overcounts harmlessly. By [\[eq:shared-block-overlap-basic\]](#eq:shared-block-overlap-basic){reference-type="eqref" reference="eq:shared-block-overlap-basic"} the overall prefactor is $mN^3$. Each of the remaining gaps of size $d\leq L-2$ costs $p_*^{d/2}$; any of size $d\geq L-1$ costs $Np_*^{(L-1)/2}$, with at most $m$ choices of its size. Put $$w_s=\sum_{d=1}^{L-2}p_*^{d/2}\leq2\sqrt{p_*},\quad
 w_l=mNp_*^{(L-1)/2},\quad w=w_s+w_l=o(1).$$ If all remaining gaps are at least $L-1$, there is at least one such gap, and the summed weights are at most $w_l/(1-w_l)$. Otherwise distinguish one short gap and apply [\[eq:shared-block-overlap-periodic\]](#eq:shared-block-overlap-periodic){reference-type="eqref" reference="eq:shared-block-overlap-periodic"}. Its summed modified weight is bounded by $$w'_s=\sum_{d=1}^{L-2}p_*^{d/2+L-d}\leq Lp_*^{L/2}.$$ Summing over all possible positions of the distinguished short gap and over all other gap lists gives at most $w'_s/(1-w)^2$. We have ignored the constraint that these gaps sum to the available length, which only enlarges the upper bounds. Thus the total multi-start bound in this case is at most $$mN^3\left(\frac{w_l}{1-w_l}+\frac{w'_s}{(1-w)^2}\right),$$ again smaller than every negative power of $N$ for $L\geq C_A\log N$, by [\[eq:shared-block-stochastic-hyp\]](#eq:shared-block-stochastic-hyp){reference-type="eqref" reference="eq:shared-block-stochastic-hyp"}. Together with the one-start and full-coverage cases, this proves [\[eq:shared-block-all-target-cancel\]](#eq:shared-block-all-target-cancel){reference-type="eqref" reference="eq:shared-block-all-target-cancel"} by exact inclusion--exclusion. ◻
:::

These two results are signed, uniformly in the real physical coupling, and allow arbitrary asynchronous behavior on unmatched positions. The first gives once counting for arbitrary predetermined separated collections on both sides; the second gives all target starts, including overlaps, for one fixed source block. Neither asserts once counting simultaneously over every source and target start. More importantly, pairs with no selected shared long block, and pairs with different global occupations, are not evaluated. The results therefore remove particular complete parts of the coherent sum but do not establish the full canonical unmarked limit.
