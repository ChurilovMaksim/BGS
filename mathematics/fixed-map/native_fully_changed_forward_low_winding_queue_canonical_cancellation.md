# Fully changed low-winding successor queue and canonical dense noninvolution cancellation

**Registry:** BGS-TRACE-1401.

# Fully changed successor cycles of small mean forward displacement {#sec:forward-queue-cancellation}

The preceding switch estimates used either involutions or a positive fraction of unchanged source successors. We now consider an explicit non-involution class in which every successor changes and all intact segments are singletons. No interval of unchanged transitions is used.

Retain the actual kick-basis bare unitary $M$, and write $p_*=\max_{u,v}|M_{uv}|^2\leq CN^{-c_0}$. Let $aN\leq m\leq bN$. A target successor permutation $\pi$ on the cyclic source positions is a single $m$-cycle with positive lifted displacements $$\pi(r)=r+d_r\pmod m,\qquad 2\leq d_r\leq m-1.$$ Thus every positional successor changes from the original $\sigma(r)=r+1$. Lift it periodically to the integers by $\pi(r)=r+d_r$, with $d_{r+m}=d_r$. For a source label word $\mathbf i$, its target is obtained by following $\pi$ from position zero. These pairs preserve total occupations. Impose the genuine changed-label tests $i_{r+1}\ne i_{\pi(r)}$. Define the fixed-permutation signed subtotal $$S_\pi=\sum_{\mathbf i}
          \prod_{r\bmod m}
              M_{i_{r+1},i_r}\overline{M_{i_{\pi(r)},i_r}}\,
                              \mathbf1_{i_{r+1}\ne i_{\pi(r)}} .$$

::: theorem
[]{#thm:forward-queue-canonical label="thm:forward-queue-canonical"} The number $h=m^{-1}\sum_r d_r$ is an integer, and $$|S_\pi|\leq N^h p_*^{m/2}.
 \label{eq:forward-queue-individual}$$ In particular, for any fixed $0<\beta<\min(1,c_0/2)$ and $\overline H\leq N^\beta$, summing the absolute values of the signed fixed-permutation contributions over all such positional permutations with $h\leq\overline H$ gives $O(e^{-cm\log N})$.

The same exponentially small bound holds for the once-counted restricted relation in which a target successor is required to be canonical: for each source position $r$, its chosen successor $\pi(r)$ in the integer lift is the earliest date in $[r+2,r+m-1]$ carrying its particular target successor label. This condition need not provide a retained bijection for every target of the unrestricted mean-forward relation; the theorem concerns the specified canonical subrelation. All estimates hold for the literal physical amplitudes uniformly for every real coupling.
:::

::: proof
*Proof.* The periodic lift is bijective on $\mathbb Z$: each target residue has a unique preimage residue, and translation by multiples of $m$ determines a unique integer preimage. Immediately before processing the integer position $r$, let $${\cal Q}_r=\{j\geq r:\pi^{-1}(j)<r\}.$$ These are the pending target positions, whose incoming target arcs have already been processed. They lie in $[r,r+m-2]$, with no repeated residues. Both $r$ and $r+1$ belong to ${\cal Q}_r$: their lifted predecessors are at most $r-2$ and $r-1$, respectively, by the lower displacement bound. The position $\pi(r)\geq r+2$ does not yet belong to this queue, since its unique predecessor is $r$. Hence $${\cal Q}_{r+1}=({\cal Q}_r\setminus\{r\})\cup\{\pi(r)\}.
 \label{eq:forward-queue-update}$$ The cardinal of the queue is constant, say $h$, and ${\cal Q}_{r+m}={\cal Q}_r+m$. Counting the queue presences of all target arcs over a period gives $mh=\sum_rd_r$, because the arc from $r$ to $r+d_r$ is pending at exactly $d_r$ processing cuts. This proves the integer assertion.

Give the ordered queue label space its coordinate Hilbert structure, of dimension $N^h$. At step $r$, consume the current label $x=i_r$, retain the other queue labels including $b=i_{r+1}$, and introduce the new target label $y=i_{\pi(r)}$. The local transfer between the two queue spaces has weight $$M_{b,x}\overline{M_{y,x}}\mathbf1_{b\ne y},$$ with Kronecker identifications on all retained queue coordinates. After reordering these coordinates, for every fixed value of the common labels the block acting from $x$ to $y$ is $$\operatorname{diag}(\mathbf1_{y\ne b})\,
         \overline M\,\operatorname{diag}(M_{b,x}).$$ The first factor is an orthogonal projection, the second is unitary, and the third has operator norm at most $\sqrt{p_*}$. Each local transfer thus has operator norm at most $\sqrt{p_*}$.

Compose the transfers for one period and identify the final queue with the initial one by translating the positions by $-m$. The trace of this product is exactly $S_\pi$. Indeed the Kronecker constraints give a single label value for each position from its unique generating step through its consuming step; the trace makes these values periodic across the cyclic seam. Every cyclic label word conversely supplies a unique consistent assignment of queue coordinates. Its product of local weights is the displayed pair amplitude. In particular there is no unaccounted label summation or auxiliary multiplicity in this exact trace formula. Since the periodic identification is unitary, taking the trace costs at most $N^h$, proving [\[eq:forward-queue-individual\]](#eq:forward-queue-individual){reference-type="eqref" reference="eq:forward-queue-individual"}.

The number of positive integer displacement lists whose sum is at most $m\lfloor\overline H\rfloor$ is at most $${m\lfloor\overline H\rfloor\choose m}
                    \leq(e\overline H)^m .$$ This elementary composition bound ignores the stronger lower bound on individual displacements and ignores the permutation and cycle constraints, which only reduces the count. If the mean is at most $\overline H\leq N^\beta$, the logarithm of the combined absolute bound is therefore at most $$\overline H\log N+m\log(e\overline H)
                     +\tfrac m2\log p_*
 \leq -\left(\tfrac{c_0}{2}-\beta-o(1)\right)m\log N.$$ This proves the asserted certificate estimate; individual displacements may be long.

It remains to justify the canonical restriction and once counting. For a fixed lifted permutation, the added requirement is precisely $$i_j\ne i_{\pi(r)}
       \qquad(r+2\leq j<\pi(r)).
 \label{eq:forward-canonical-mask}$$ Consider one such comparison. The label at $\pi(r)$ is generated at step $r$; the label at $j$ is generated at step $\pi^{-1}(j)\leq j-2$. Set $k=\max(r,\pi^{-1}(j))$. Immediately after processing $k$, both labels are in the queue: they have been generated, and $k<j<\pi(r)$, so neither has been consumed. Consequently [\[eq:forward-canonical-mask\]](#eq:forward-canonical-mask){reference-type="eqref" reference="eq:forward-canonical-mask"} is an ordinary diagonal orthogonal projection on that queue space. Insert it there. All such projections, including those crossing the period seam, can be inserted periodically, combining those at the same queue stage. Each has norm at most one. Their product with the local transfers has exactly the additional canonical label tests in its trace expansion. The bound [\[eq:forward-queue-individual\]](#eq:forward-queue-individual){reference-type="eqref" reference="eq:forward-queue-individual"} is unchanged.

Finally, for a fixed source word two distinct retained canonical permutations cannot give the same rooted target labels. Their positional traversals begin at the same original root zero. At the first difference of their traversals, the preceding position $r$ is shared, and the different succeeding dates both lie in the same full allowed lifted interval $[r+2,r+m-1]$. If their successor labels were equal, both dates could not be the earliest date with that label in this interval, contrary to canonical retention. Thus their rooted target words differ. This proves exact once counting within the stated canonical relation, so its total signed bound follows from the individual bounds just proved. The physical kick phases cancel for each pair by its global occupation equality. ◻
:::

In particular the theorem includes all bounded-forward successors $2\leq d_r\leq\overline H$, but is stronger: only their mean is bounded and sparse very long jumps are allowed. It yields fully changed dense non-involution cancellation without appealing to an unmarked trace estimate or a stochastic long-block replacement. The directional condition need not be preserved under inverse reordering, so pair-transpose symmetry is not assumed. Neither arbitrary mixed-sign displacements nor the unrestricted canonical or equal-occupation trace is evaluated by this theorem.
