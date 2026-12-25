# Constructive exponential compensation inside a negligible once-counted long-block relation

**Registry:** BGS-TRACE-1394.

# Constructive compensation inside a negligible reordering relation {#sec:explicit-local-rewire-compensation}

The exponential Eulerian growth theorem identifies compulsory compensation in a large sector. We next locate compensation in a geometrically specified, once-counted relation and prove its small total by an independent exact row-orthogonality calculation. In particular, its negative part is not obtained by subtraction from the full trace bound.

Retain the hypotheses $\|P-J_N\|_{2\to2}\leq\rho<1$ and $\max P_{ij}\leq CN^{-c_0}$ for the actual kick-basis bare step $M$ and $P_{ij}=|M_{ij}|^2$. Fix $aN\leq m\leq bN$ with $0<a<b$. Given $A>0$, set $$L=\lceil C_A\log N\rceil,\qquad
 H=\lfloor m/L\rfloor,\qquad
 K=\left\lfloor\frac{\sqrt N}{\log N}\right\rfloor .$$ Choose $C_A$ sufficiently large. Partition the cyclic word positions into $H$ consecutive blocks, each of length $L$ except the final block, whose length lies between $L$ and $2L$. Partition the ordered blocks into $K$ successive groups, each containing $H/K+O(1)$ blocks. The numbers of blocks per group are therefore of order $\sqrt N$.

For a local reordering, choose any four distinct internal block-ending indices $a,b,c,d$ in their order in a group, and swap outgoing block continuations in the interlaced pairs $(a,c),(b,d)$. The first and last blocks of the group are not chosen. Equivalently, if $\sigma_0$ is the original block successor, the new successor is $\sigma_0(a\,c)(b\,d)$. The first swap splits the cyclic continuation, and interlacing makes the second merge it; the resulting group traversal is one path preserving its first and last block. All moved blocks have length $L$, so the positions of the block boundaries are unchanged.

Require that each of the four changed ends have a genuinely differing next label (not merely a differing next position). Within a group, keep all such ordered pairs once, retaining only unequal local label paths. Globally, independently choose either no change or one of these local nonidentity pairs in each group, with at least one changed group. Denote this exact relation by $\mathcal W$; let $\mathcal W_{\rm same}$ and $\mathcal W_{\rm diff}$ be its equal- and different-directed-edge parts. Every pair in $\mathcal W$ has the same occupation in each group, hence equal total occupations as well.

::: theorem
[]{#thm:explicit-local-compensation label="thm:explicit-local-compensation"} For every $A>0$ the above choice of $C_A$ can be made so that $$\left|\sum_{(\mathbf i,\mathbf j)\in\mathcal W}
          A_0(\mathbf i)\overline{A_0(\mathbf j)}\right|=O(N^{-A}).
 \label{eq:local-compensation-negligible}$$ At the same time there are positive constants $c_A,c'_A$ such that, uniformly in the Heisenberg interval, $$\begin{aligned}
 \sum_{(\mathbf i,\mathbf j)\in\mathcal W_{\rm same}}
          A_0(\mathbf i)\overline{A_0(\mathbf j)}
     &\geq \exp\!\left(c_A\frac{\sqrt N}{\log N}\right),\\
 \sum_{(\mathbf i,\mathbf j)\in\mathcal W_{\rm diff}}
          A_0(\mathbf i)\overline{A_0(\mathbf j)}
     &\leq -\exp\!\left(c'_A\frac{\sqrt N}{\log N}\right).
 \label{eq:local-compensation-negative}
\end{aligned}$$ The same results hold for the physical amplitudes $A_t$ at every real coupling $t$.
:::

::: proof
*Proof.* The local relation is symmetric in its two label paths. Indeed the same two transpositions on the block identities invert a reordering. In the new order they must again interlace, since their combined action transforms a single cyclic continuation into a single cyclic continuation, and the first transposition splits it. The first and last blocks remain fixed, the changed-index windows here consist of all internal indices, and the next-label mismatch test is symmetric under inversion. The block partition itself is unchanged since all moved blocks have equal length. The nonidentity restriction is symmetric as well. The local and global signed relations, and their two edge-multiplicity sectors, therefore have real sums.

#### A local kernel with fixed endpoint labels.

For a group $g$ of $w_g$ positions, let $B_g(e,s)$ be its complete local signed nonidentity sum with shared first label $s$ and last label $e$, excluding the edge from this last position to the next group. Consider first a specified four-cut descriptor. Write $s_i,e_i$ for each block's first and last labels, and let $\ell_i\geq L$ be its length. Summing the common internal labels gives a factor $(P^{\ell_i-1})_{e_i,s_i}$ for every block. At a changed end $i$, the outgoing factors are $$M_{s_{\sigma_0(i)},e_i}\,
 \overline{M_{s_{\sigma(i)},e_i}},
 \qquad s_{\sigma_0(i)}\ne s_{\sigma(i)}.$$ At \*each\* of the four changed ends write $P^{\ell_i-1}=J_N+R_i$, with $|R_i(u,v)|\leq\rho^{L-1}$. Every term with even one $J_N$ factor vanishes by the independent row orthogonality sum over its last label: $$\sum_u M_{v,u}\overline{M_{v',u}}
                  =\mathbf1_{v=v'}.$$ The mismatch condition excludes this equality. The changed ends are internal, so no endpoint is fixed there, and all other factors are independent of the last label at the specified end when the starts are fixed. Thus simultaneously replacing all four propagators by their residuals is an exact equality of signed sums.

After this equality, the absolute sum over each changed last label is at most $\rho^{L-1}$ by Cauchy--Schwarz on the two unit rows. For each unchanged boundary the same sum gives $P^{\ell_i}_{s_{\sigma_0(i)},s_i}$. Dropping the last internal factor constrained to $e$ (which is bounded by one), and the remaining mismatch tests, leaves at most five disjoint stochastic paths along the original order after removing the four changed transitions. Their start-label sum costs at most $N^5$, with the first start actually fixed. Hence the fixed-endpoint signed subtotal of each descriptor has modulus at most $$N^5\rho^{4(L-1)}.
 \tag{1}\label{eq:local-compensation-descriptor}$$

We justify the once-counting correction at these fixed endpoints. Put $r_0=\lfloor L/5\rfloor$, and call a source group path good if no two distinct starting positions in the group have identical length-$r_0$ directed substrings contained in it. A retained descriptor maps target positions bijectively to source positions, preserving consecutive order along runs of length at least $L$, with a genuinely changed next label at every cut between the runs. If two such maps produce the same target word, they agree on every length-$r_0$ subinterval lying inside runs of both, by source substring uniqueness. Each cut of one map has a cut of the other within distance $r_0$: otherwise the common alignment immediately before and after that cut contradicts its changed next label. Such paired cuts are unique by the minimum run lengths. If the two dates differ, the common alignment in the length-$r_0$ interval immediately before the earlier date shows that the map with the later cut continues the same source order at the earlier date, again contradicting the earlier one's changed next label. The length-$r_0$ comparison intervals stay inside the group since no first or last block was switched and $L\geq5r_0$. The cuts thus coincide, and the maps agree on each run. Equality of the position permutation determines the descriptor. The identical argument against the identity position map, which has no cuts, excludes an identity target on a good source.

The bad-source internal squared weight at fixed endpoints is at most $$N w_g^2p_*^{r_0/2}.
 \tag{2}\label{eq:local-compensation-bad-path}$$ Indeed two equal substrings impose $r_0$ directed equality edges on source positions, with each position incident to at most one outgoing and one incoming equality edge and no self-loop. Their connectedness rank (number of vertices minus number of components) is at least $r_0/2$, using the decomposition into directed paths and cycles. Revealing positions in original order, each nonminimal member of a component is forced to an earlier label, giving one factor at most $p_*$, while unconstrained transitions sum to one by column stochasticity. Dropping the terminal condition and allowing an unconstrained first label yields the upper bound (2), after summing the two substring starts. The total unconstrained fixed-endpoint squared weight is $(P^{w_g-1})_{e,s}\leq1$.

There are at most $H^4=O(N^4)$ descriptors in a given group; each position permutation maps a fixed-endpoint source path to a uniquely determined target path and vice versa. By Cauchy--Schwarz, their total absolute bad-source certificate weight is bounded by $$O(N^4)\left(Nw_g^2p_*^{r_0/2}\right)^{1/2}.$$ This bounds both the excess multiplicity and removal of identity targets on bad sources. It is $\exp[-c(\log N)^2]$ for the logarithmic choice of $L$. Combining with [\[eq:local-compensation-descriptor\]](#eq:local-compensation-descriptor){reference-type="eqref" reference="eq:local-compensation-descriptor"}, $$|B_g(e,s)|\leq O(N^9)\rho^{4(L-1)}
                          +\exp[-c(\log N)^2].$$ We may therefore choose $C_A$ so large that $\|B_g\|_{2\to2}\leq N\max_{e,s}|B_g(e,s)|\leq N^{-A-3}$ uniformly in the groups.

#### Exact product and signed cancellation.

In each group the no-change choice has kernel $P^{w_g-1}$. The other choice has kernel $B_g$. They are disjoint by the nonidentity definition. Since the boundary labels of both paths agree, every intergroup boundary-edge factor is $P$. Thus the complete global pair sum allowing also all groups unchanged is exactly the trace of the chronological product of $$P\big(P^{w_g-1}+B_g\big).$$ There is no decomposition multiplicity: a changed group is detected by the inequality of its two local label paths. Subtract the all-unchanged trace $\operatorname{Tr}P^m$, and telescope, using the stochastic operator norm bound. The absolute trace difference is at most $$N\left[(1+N^{-A-3})^K-1\right]=O(N^{-A}),$$ which establishes [\[eq:local-compensation-negligible\]](#eq:local-compensation-negligible){reference-type="eqref" reference="eq:local-compensation-negligible"}.

#### Positive same-edge rewires in the same relation.

Use the closed incoherent probability $\mu_m(\mathbf i)=|A_0(\mathbf i)|^2/Z_m$, with $Z_m=\operatorname{Tr}P^m=1+O(N\rho^m)$. Its complete joint law of block-end labels $(e_1,\ldots,e_H)$ has exact mass $$Z_m^{-1}\prod_{i=1}^H(P^{\ell_{i+1}})_{e_{i+1},e_i},$$ with cyclic indices. It differs uniformly in relative size from $N^{-H}$ by $o(1)$, because $H N\rho^L=o(1)$ by our choice of $C_A$. Thus the entire end-label law is within $o(1)$ total variation of independent uniform labels. Conditional on all these end labels the intermediate bridges are independent. In particular the first label $u$ of block $i+1$ has conditional probability $$P_{u,e_i}
 \frac{(P^{\ell_{i+1}-1})_{e_{i+1},u}}
      {(P^{\ell_{i+1}})_{e_{i+1},e_i}}
 \leq 2p_*$$ for sufficiently large $N$, uniformly in the conditioned end labels. These first labels in distinct bridges are independent conditional on the ends.

In each group choose four separated internal windows of comparable numbers $n\asymp\sqrt N$ of its block-end dates, in chronological order. For iid uniform end labels, the count of matching pairs between windows one and three has mean $\lambda\asymp1$ and variance at most $\lambda$, since different match indicators are pairwise independent even when one date is shared. By Cauchy--Schwarz its probability of being positive is at least $\lambda/(1+\lambda)$, uniformly bounded below. After selecting a matching label $x$, the independent windows two and four also have a match with uniformly positive probability. Their expected number of matches with the specified label $x$ is $O(n^2/N^2)=o(1)$, so a distinct matching label $y$ may be chosen. The resulting four dates interlace. The conditional probability that either selected pair has equal immediate successor labels is at most $4p_*$ by the bridge bound. The iid comparison consequently proves a uniform positive probability $c_0'>0$ of a group with such an interlaced choice and both successor mismatches.

The probability of any bad source group, in the previous substring sense, is superpolynomially small: use the same rank argument over all cyclic starting pairs in the original word and obtain $m^2Np_*^{r_0/2}/Z_m$. On the remaining source words the described good groups admit a nonidentity rewire. Swapping outgoing continuations at two ends carrying the same label preserves the directed edge multiplicity array exactly; the second transposition does so as well. The intergroup edges have not changed. Thus selecting these rewires in any subset of such groups yields distinct rooted targets of the same directed edge array, and every nonempty subset contributes exactly $|A_0(\mathbf i)|^2$ in $\mathcal W_{\rm same}$.

Let $G$ be the number of groups possessing the indicated switches when no source group is bad, and zero otherwise. Then $\mathbb E_{\mu_m}G\geq(c'_0-o(1))K$, with no claim of independence between groups. The constructed families give $$\sum_{\mathcal W_{\rm same}} A_0(\mathbf i)\overline{A_0(\mathbf j)}
 \geq Z_m\,\mathbb E_{\mu_m}(2^G-1)
 \geq Z_m\big(2^{(c'_0-o(1))K}-1\big)
 \geq\exp(c_A\sqrt N/\log N),$$ by Jensen's inequality. Since the complete union has the signed bound [\[eq:local-compensation-negligible\]](#eq:local-compensation-negligible){reference-type="eqref" reference="eq:local-compensation-negligible"} and is symmetric, subtracting its positive equal-edge sector proves [\[eq:local-compensation-negative\]](#eq:local-compensation-negative){reference-type="eqref" reference="eq:local-compensation-negative"}. All pairs have equal occupation, so their physical coupling phases cancel. ◻
:::

This construction demonstrates an explicit family in which exact unitarity at independent changed ends, followed by a once-counted product over fixed endpoints, cancels an exponentially growing positive Eulerian contribution against its own differing-edge complement. It requires neither bounds on the full trace nor estimates of unequal-occupation terms. It remains a localized reordering relation; fully asynchronous remainders outside it are not estimated.
