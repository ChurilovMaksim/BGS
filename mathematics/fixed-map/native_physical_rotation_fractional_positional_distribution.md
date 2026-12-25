# Positional distribution of the physical cyclic rotations

**Registry:** BGS-TRACE-1413.

# Positional distribution of the physical cyclic rotations {#sec:physical-rotations-fractional-profile}

Consider the stochastic matrix $P_{uv}=|M_{uv}|^2$, with maximum entry $p=p_N=O(N^{-c_0})$ and centered operator norm bounded by a constant $\rho<1$. Write $$\mu_m(i)=Z_m^{-1}\prod_{r=0}^{m-1}P_{i_{r+1},i_r},
 \qquad Z_m=\operatorname{Tr}P^m,\qquad i_m=i_0.$$ Assume $m/N\to s\in(0,\infty)$. The positional representation of a physical cyclic rotation is obtained by independently permuting the $d_v$ occurrences of each source label $v$, where $d_v$ is its occupation number. Let $f$ be a uniform such permutation conditionally on $i$, $\sigma=(0\,1\,\ldots\,m-1)$, and $\pi=f\sigma f^{-1}$. Denote by $p(i,f)$ the number of unordered source position edges also present in $\pi$. Then under the joint law, $$\frac{p(i,f)}m\xrightarrow{\ \mathbb P,\ L^1\ }
 \lambda(s)=\left(\frac{1-e^{-s}}{s}\right)^2 . \tag{1}$$ In particular this fraction is strictly between zero and one.

#### Unique label edges.

The repeated directed-edge bound is $O(Np+N\log N\,p^2)=o(N)$ in expectation. For a reversal of the label orientation at cyclic lag $2\le h\le m-2$, the exact probability is $$Z_m^{-1}\sum_{a,b}P_{b,a}P_{a,b}
         (P^{h-1})_{b,b}(P^{m-h-1})_{a,a}.$$ If both bridging powers have length at least $H=C\log N$, each entry in those powers is at most $2/N$, and the probability is $O(p/N)$. If one bridge is short and positive, its entry is at most $p$, giving $O(p^2)$. The adjacent reversal at lag one or $m-1$ is a two-edge backtrack, of probability $Z_m^{-1}\sum_{a,b}P_{b,a}P_{a,b}(P^{m-2})_{a,a}=O(p)$. Consequently reversed repeated label-edge pairs also have expectation $O(Np+N\log N\,p^2)=o(N)$. Self-loops have expectation $O(Np)$. The fraction of positions whose unordered label edge is not unique or whose labels coincide tends to zero in probability and in mean.

#### Occurrence permutations.

At a unique unordered label edge $r$ with endpoints $a=i_r\ne b=i_{r+1}$, the mapped positional edge is shared if and only if $f(r)=r,\ f(r+1)=r+1$. Its conditional probability is $1/(d_ad_b)$, since the occurrence permutations for distinct labels are independent. Two such indicators are conditionally independent if their label sets are disjoint. At most $\sum_v(2d_v)^2$ ordered pairs of source edge positions share a label. The conditional variance of the corresponding fraction is thus bounded by $4m^{-2}\sum_v d_v^2$, with expectation $O(N^{-1})$ by the occupation second-moment bound. It follows that $$\frac{p(i,f)}m-\frac1m\sum_{r=0}^{m-1}
       \frac1{d_{i_r}d_{i_{r+1}}}\longrightarrow0
 \quad\text{in probability and in mean}. \tag{2}$$

#### Conditioning on adjacent pairs.

An anchored edge with distinct prescribed labels $a,b$ has probability $Z_m^{-1}P_{b,a}(P^{m-1})_{a,b}$. Uniformly over positive-probability choices of these labels, the numbers of additional visits to $a,b$ converge to independent Poisson variables with mean $s$. The analogous joint statement for two anchored distinct-label edges, with all four labels distinct, holds when the two windows are separated cyclically by at least $(\log N)^2$.

Here is the anchored factorial-moment argument. Treat each prescribed adjacent edge as an indivisible block, with its own fixed matrix factor, which cancels exactly in conditional probabilities. If there are $r=1,2$ anchors, the remaining denominator is $N^{-r}(1+o(1))$, uniformly. For $k$ additional prescribed visits, take $H=C_k\log N$. Configurations with long gaps between all anchors and additional dates give conditional probabilities $N^{-k}(1+o(1))$. For the others, group the dates and anchor blocks into short-gap clusters. No two anchors lie in one cluster. With $q$ clusters the placement count is $O(m^{q-r}H^{r+k-q})$ and the probability before division by the denominator, but after removing the fixed anchor-edge factors, is $O(N^{-q}p^{r+k-q})$. The resulting bound $O((m/N)^{q-r}(Hp)^{r+k-q})$ is $o(1)$ for $q<r+k$. These uniform conditional factorial moments prove the asserted Poisson limits.

The one-edge expected value of $1/(d_ad_b)$, outside the negligible self-loop event, therefore tends to $$\left(\mathbb E_{X\sim{\rm Pois}(s)}\frac1{1+X}\right)^2
 =\left(\frac{1-e^{-s}}s\right)^2.$$ For its averaged second moment discard the $O(m(\log N)^2)$ nearby ordered edge pairs. For the others the two anchored endpoint pairs have a joint law uniformly relatively close to the product of stationary edge laws, by the long stochastic bridges. Their four labels fail to be distinct with probability $O(p+N^{-1})$. The four-label Poisson limit then gives the second moment tending to $\lambda(s)^2$. Equation (2) proves (1).

#### Invariant exclusion in the fractional representation.

For a fixed pair of equal-occupation rooted words there are exactly $\prod_v d_v!$ label-preserving positional bijections. Thus the inverse-factorial positional representation of the signed statistic assigns each of them the same fraction $1/\prod_v d_v!$. The distribution (1) means that the ordinary physical rotations occupy dense positional configurations, not merely the positional cycle $\sigma$.

Actual physical rotations can nevertheless be excluded exactly in the weighted positional sum. For a fixed positional certificate, the event of a prescribed physical cyclic shift is a conjunction of $m$ label equalities. Multiply by one minus its indicator for each of the $m$ shifts and expand, obtaining at most $2^m$ equality-conjunction terms. Physical reversals can be excluded likewise at an additional factor $2^m$. Every equality is implemented in the finite scalar generation argument by copying the earlier label into an auxiliary register, retaining it until comparison and releasing it by the map $|a,b\rangle\mapsto\mathbf1_{a=b}|b\rangle$. These maps have norm one; the finite scalar endpoints introduce no cost proportional to the enlarged intermediate dimension. The $\exp(O(m))$ cost therefore preserves the previously proved exponential-logarithmic signed estimates for the weighted finite-generation subfamilies after exclusion. This is an invariant physical nonrotation residual, not the exclusion of a single positional permutation. It does not bound that residual over unrestricted permutations.
