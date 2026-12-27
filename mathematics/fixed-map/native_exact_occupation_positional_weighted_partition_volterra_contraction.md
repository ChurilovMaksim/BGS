# Exact global occupation positional fractional partition and controlled inverse-factorial cancellation weight

**Registry:** BGS-TRACE-1408.

# Exact multiplicity-weighted positional decomposition of occupations {#sec:weighted-occupation-partition}

A positional certificate need not represent a distinct target label word. Rather than impose a canonical representative in every topology class, one can partition the complete equal-occupation sum by giving every certificate its exact multiplicity weight. We establish that the actual finite-generation estimates survive this weight, and prove a separate exponential suppression of the small positional families.

For a rooted word $\mathbf i$ put $d_v(\mathbf i)=\#\{r:i_r=v\}$. Let $A(\mathbf i)$ be its bare cyclic amplitude and, for a positional $m$-cycle $\pi$, put $A_\pi(\mathbf i)=\prod_r M_{i_{\pi(r)},i_r}$. The amplitude $A_\pi$ is independent of which of its positions is chosen as root. All rooted pairs having the same occupation have cancelled physical coupling phase, and their complete signed subtotal is $$F_{\rm occ}(m)=\sum_{\mathbf i,\mathbf j:\,d(\mathbf i)=d(\mathbf j)}
                       A(\mathbf i)\overline{A(\mathbf j)}.$$

::: proposition
[]{#prop:weighted-occupation-partition label="prop:weighted-occupation-partition"} One has the exact identity $$F_{\rm occ}(m)
       =m\sum_{\pi\ {\rm one\ cycle}}\sum_{\mathbf i}
          \frac{A(\mathbf i)\overline{A_\pi(\mathbf i)}}
                    {\prod_v d_v(\mathbf i)!}.
 \label{eq:weighted-exact-occ-partition}$$ For a property depending on the positional certificate, one may retain its indicator in the right-hand side, summing the target roots separately if necessary. A partition of the positional certificates then gives an exact signed partition of $F_{\rm occ}$.
:::

::: proof
*Proof.* For a fixed equal-occupation rooted pair, there are exactly $\prod_v d_v!$ bijections from target positions to source positions preserving all labels: the occurrences of each label can be matched arbitrarily. Each bijection $f$ determines the target positional successor $\pi=f\sigma f^{-1}$ and target root $f(0)$, where $\sigma$ is the ordinary cyclic position order. Conversely $(\pi,\alpha)$ determines the bijection by $f(t)=\pi^t(\alpha)$. Thus summing rooted positional certificates counts a fixed rooted label pair exactly $\prod_vd_v!$ times. Division by that multiplicity is exact, including when either label word is periodic. If the property is root independent, the sum over target roots contributes precisely the factor $m$ in [\[eq:weighted-exact-occ-partition\]](#eq:weighted-exact-occ-partition){reference-type="eqref" reference="eq:weighted-exact-occ-partition"}. ◻
:::

For one equal-occupation rooted pair, its weight in a selected fractional subtotal is therefore the fraction of its label-preserving positional bijections belonging to the specified property. This is not in general the indicator of the existence of some such bijection. The distinction becomes significant for highly repeated words.

::: lemma
[]{#lem:volterra-factorial-contraction label="lem:volterra-factorial-contraction"} In the finite-order earliest-generation signed transfer, the insertion of the weight $(\prod_vd_v!)^{-1}$ increases the proved scalar network upper bound by at most $e^{O(N+m)}$, uniformly over positional permutations and any selected finite equality tests. In particular the exponential-logarithmic bounds of Theorem [\[thm:partial-shared-finite-generation\]](#thm:partial-shared-finite-generation){reference-type="ref" reference="thm:partial-shared-finite-generation"}, and the forward and mixed queue bounds, remain of the same exponential-logarithmic order when appropriate finite-generation or queue coordinate maps are used.
:::

::: proof
*Proof.* Fix $c\in(0,1)$. Give each physical label its own auxiliary count space $${\cal H}=\mathbb C\Omega\ \oplus\
 \bigoplus_{n=1}^m \{L^2[0,1]\text{ polynomials of degree }\leq n-1\}.$$ The count shift $V$ sends the vacuum $\Omega$ to the constant function one, and on the subsequent sectors sends $f$ to $t\mapsto\int_0^t f(u)\,du$, shifting to the next sector (and mapping the final sector to zero). These blocks have orthogonal domains and ranges. The Volterra map is a contraction, since its $L^2$ integral kernel has squared integral $1/2$. The vacuum map is isometric; hence the entire shift has norm at most one.

Let the final functional on the vacuum be evaluation $1$, and on count sector $n\geq1$ be $c^n\int_0^1 f(t)\,dt$. Its norm is at most $(1-c^2)^{-1/2}$. After $n\geq1$ shifts of the vacuum the resulting function is $t^{n-1}/(n-1)!$, so this final functional equals $c^n/n!$; at $n=0$ it equals one.

Initialize the auxiliary tensor product of the $N$ label factors in their vacua. At the consuming step of physical label $x$, before its local map, apply the shift to label factor $x$, and identity to all other auxiliary factors, controlled by the input coordinate $x$. This is a block-diagonal contraction, independent of the other local operations. In the finite scalar network, or in the corresponding consuming queue transfer, it is simply a contraction preceding the original local map tensored with auxiliary identity, so all the proved individual operator bounds survive. In a consuming scalar row this may also be seen directly from Cauchy--Schwarz for $\sum_x a_xV_x f_x$. Comparison copies and equality releases remain norm-one maps.

For a fixed source word, each auxiliary factor is shifted precisely its occupation number of times. The final auxiliary scalar is therefore $c^m/\prod_vd_v!$, exactly, independent of the target. The total endpoint cost of the auxiliary functional is at most $(1-c^2)^{-N/2}$. Compensating the factor $c^m$ costs $c^{-m}$; for fixed $c$ their product is $e^{O(N+m)}$. Taking this auxiliary matrix element, rather than tracing over the auxiliary space, is what preserves the network estimates. ◻
:::

For example, for a positional permutation sharing $p$ unordered source edges, the weighted signed certificate bound obtained from Theorem [\[thm:partial-shared-finite-generation\]](#thm:partial-shared-finite-generation){reference-type="ref" reference="thm:partial-shared-finite-generation"} is $$c^{-m}(1-c^2)^{-N/2}N\,p_*^{(m+4-p)/6},$$ without genuine changed-label tests. Additional inequality tests may be expanded with their usual powers of two. Thus for a fixed positive fraction of nonshared edges, any subfamily of size $\exp(o(m\log N))$ has negligible complete fractional contribution. Likewise the low-mean-forward and low-mean-absolute-displacement permutation families in the queue estimates yield exponentially negligible exact fractional subtotals, without canonical successor restrictions or genuine-label mismatch tests. One applies the same consuming-coordinate controlled shift in the queue, retaining the auxiliary factor at the two endpoints and closing only the ordinary periodic label coordinates; the extra norm cost is exactly that of the lemma.

The replacement of a flat stochastic factor by zero using a free last-label row-orthogonality sum is different: an extra count shift depending on that label can invalidate this cancellation. We therefore do not assert preservation of the earlier all-residual propagation arguments by these weights.

::: theorem
[]{#thm:occupation-factorial-survival label="thm:occupation-factorial-survival"} Let $P=|M|^2$ satisfy the actual uniform centered singular gap $\|P-J_N\|\leq\rho<1$. Under the closed incoherent measure $\mu_m(\mathbf i)=|A(\mathbf i)|^2/Z_m$, $Z_m=\operatorname{Tr}P^m$, one has $$\mathbb E_{\mu_m}\frac1{\prod_vd_v!}\leq e^{-cN},
 \label{eq:inverse-occupation-factorial-decay}$$ uniformly for $aN\leq m\leq bN$, with $0<a<b$ fixed.
:::

::: proof
*Proof.* Write $R=m-\#\{v:d_v>0\}$ for the total repeat count. Since $d!\geq2^{d-1}$ for $d\geq1$, the inverse factorial weight is at most $2^{-R}$.

Work first under the open stationary Markov path of length $m$. For a fixed label set $T$ of cardinality at least $\theta N$, put $D_{T^c}$ for its coordinate projection. Decomposing a vector supported on $T^c$ into its scalar and centered parts gives $$\|P D_{T^c}\|,\ \|D_{T^c}P\|
 \leq q_\theta:=\sqrt{1-(1-\rho^2)\theta}<1.$$ The second inequality follows by the same argument for $P^*$. In a chain of $l$ further positions, conditioned on any starting label, the probability of at most $k$ visits to $T$ is therefore at most $$\sqrt N\sum_{j=0}^{k}{l\choose j}q_\theta^{\,l-j}.
 \tag{1}\label{eq:occupation-avoidance-bound}$$ Indeed, choose $j$ possible hit dates, impose avoidance at every other date, and leave those $j$ dates unrestricted. The constrained transition product has norm at most $q_\theta^{l-j}$; summing its terminal coordinate costs $\sqrt N$. Summing these bounds gives [\[eq:occupation-avoidance-bound\]](#eq:occupation-avoidance-bound){reference-type="eqref" reference="eq:occupation-avoidance-bound"}.

Split the source word after $t=\lfloor m/2\rfloor$ positions. If $R<\delta N$, their first part has at least $t-\delta N$ distinct labels, and every later visit to that observed set contributes a repeat. For $\delta>0$ sufficiently small, its size is at least $\theta N$ for a fixed $\theta>0$ depending only on $a$. Conditional on the first part, apply [\[eq:occupation-avoidance-bound\]](#eq:occupation-avoidance-bound){reference-type="eqref" reference="eq:occupation-avoidance-bound"} with $l=m-t\geq aN/3$ and $k=\lfloor\delta N\rfloor$ to this observed set. The binomial sum has entropy upper bound $$\sum_{j\leq k}{l\choose j}\leq
             \exp\big(l h_{\rm bin}(k/l)\big)
 \quad (k/l\leq1/2),$$ where $h_{\rm bin}(x)=-x\log x-(1-x)\log(1-x)$. Choose $\delta$ smaller if needed so $h_{\rm bin}(k/l)+(1-k/l)\log q_\theta\leq-c_1<0$ uniformly in the compact range of $l/N$. The conditional bound is then exponential in $-N$. The exact closed incoherent law is bounded by $N/Z_m$ times the open stationary path law, by dropping the last closing transition factor, and $Z_m=1+O(N\rho^m)$. Consequently the closed probability of $R<\delta N$ is exponentially small as well. Splitting the inverse factorial expectation at $R=\delta N$ proves [\[eq:inverse-occupation-factorial-decay\]](#eq:inverse-occupation-factorial-decay){reference-type="eqref" reference="eq:inverse-occupation-factorial-decay"}. ◻
:::

::: corollary
[]{#cor:weighted-small-topologies label="cor:weighted-small-topologies"} Every weighted positional certificate in [\[eq:weighted-exact-occ-partition\]](#eq:weighted-exact-occ-partition){reference-type="eqref" reference="eq:weighted-exact-occ-partition"} has modulus at most $e^{-cN}$, with or without further label tests. Consequently any positional family of size at most $e^{c'N}$, for sufficiently small fixed $c'>0$, has exponentially negligible complete fractional weight. In particular the complete fractional contribution of permutations with at most $\kappa N/\log N$ missing unordered source edges is exponentially negligible for sufficiently small fixed $\kappa>0$, including the positional source cycle and reversal and without any genuine changed-label condition.
:::

::: proof
*Proof.* The target positional reordering preserves the occupation count and gives a bijection of the set of source words. Cauchy--Schwarz therefore yields $$\left|\sum_{\mathbf i}
      \frac{A(\mathbf i)\overline{A_\pi(\mathbf i)}}
                       {\prod_vd_v(\mathbf i)!}
                              \mathbf1_{\rm tests}\right|
 \leq \sum_{\mathbf i}\frac{|A(\mathbf i)|^2}{\prod_vd_v(\mathbf i)!}
      =Z_m\mathbb E_{\mu_m}\frac1{\prod_vd_v!}.$$ Apply [\[eq:inverse-occupation-factorial-decay\]](#eq:inverse-occupation-factorial-decay){reference-type="eqref" reference="eq:inverse-occupation-factorial-decay"}. For $k$ missing unordered edges, deleting them splits the source into $k$ intact unoriented segments, which the target must reorder and orient. Thus the number of positional configurations including roots is at most $m\binom mk k!2^k\leq m(2m)^k$. For $k\leq\kappa N/\log N$, its combined exponential growth can be made smaller than the decay in [\[eq:inverse-occupation-factorial-decay\]](#eq:inverse-occupation-factorial-decay){reference-type="eqref" reference="eq:inverse-occupation-factorial-decay"}. Zero missing edges require only the source or its reversal. This proves the corollary. ◻
:::

These fractional positional estimates do not remove the ordinary physical once-counted rooted rotation pair subtotal $\sum_{\mathbf i}d(\mathbf i)|A(\mathbf i)|^2$, with $d$ the least cyclic period. The expression $m\operatorname{Tr}P^m$ instead counts formal shift multiplicities; the distinction is $o(1)$ on the Heisenberg band by the exact cyclic diagonal theorem. When a label occurs repeatedly, such a pair has many positional representatives other than the positional source cycle; its weight is spread over that larger family in [\[eq:weighted-exact-occ-partition\]](#eq:weighted-exact-occ-partition){reference-type="eqref" reference="eq:weighted-exact-occ-partition"}. The exact weighted partition supplies a mathematically unambiguous way to localize signed topological contributions without assuming uniqueness of short-word alignments. It does not yet bound the factorial family of all positional permutations, or their unequal-occupation counterparts, or evaluate their compensated full canonical statistic.
