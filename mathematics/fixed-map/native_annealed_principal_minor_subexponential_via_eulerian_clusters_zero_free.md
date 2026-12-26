# Annealed principal minors and a zero-free Eulerian cluster bound

**Registry:** BGS-TRACE-1412.

# Annealed principal minors and a zero-free cluster bound {#sec:annealed-principal-minor-bound}

Let $M=M_N$ be a unitary $N\times N$ matrix and set $p_N=\max_{u,v}|M_{uv}|^2$. Assume $p_N\to0$. Define $$Z_N(z)=\sum_{S\subseteq[N]}z^{|S|}|\det M_{S,S}|^2 .$$ The empty minor is one. Then $$\log Z_N(1)=o(N).
 \tag{1}$$ If $p_N=O(N^{-c_0})$ for some fixed $c_0>0$, the more precise estimate is $$\log Z_N(1)=O\!\left(\frac{N(\log\log N)^2}{\log N}\right).
 \tag{2}$$ In particular, for $k/N\to\alpha\in(0,1)$, $$\binom Nk^{-1}\sum_{|S|=k}|\det M_{S,S}|^2
 \le \exp\{N[\alpha\log\alpha+(1-\alpha)\log(1-\alpha)+o(1)]\}.
 \tag{3}$$ The assertion holds for the kick eigenbasis transition because its maximum squared entry has the requisite polynomial bound.

#### A zero-free disk.

We use the disk case of the multiaffine Asano contraction (cf. Barvinok, *Stability and complexity of mixed discriminants*, arXiv:1806.05105v2, Sections 6.2--6.3). For completeness, suppose $A+Bz+Cw+Dzw$ is nonzero on the closed bidisk. For $|z|=1$, one has $|A+Bz|>|C+Dz|$; for $|w|=1$, $|A+Cw|>|B+Dw|$. Integration of the squares and addition give $|A|>|D|$. Consequently $A+Dv$ is nonzero for $|v|\le1$. This also holds with any other variables fixed in their closed disks. Applied successively to corresponding pairs of variables in two multiaffine disk-stable polynomials, this contraction realizes their coefficientwise product and preserves disk stability.

For $0<t<1$, the polynomial $\det(I+t\operatorname{diag}(z_1,\ldots,z_N)M)$ is multiaffine and nonzero on the closed polydisk by the strict operator-norm bound. Its coefficientwise conjugate is likewise nonzero there. Contraction, followed by the specialization of all remaining variables to a single $z$, gives $Z_N(t^2z)$. Thus $Z_N$ has no root in $|z|<1$. It has constant term one and degree $N$, since $|\det M|=1$. Let $b_k$ denote the Taylor coefficients of the analytic logarithm normalized by $\log Z_N(0)=0$. With roots $\zeta_1,\ldots,\zeta_N$, $$b_k=-\frac1k\sum_{j=1}^N\zeta_j^{-k},
 \qquad |b_k|\le N/k. \tag{4}$$ Moreover Jacobi's complementary-minor identity and $M^{-1}=M^*$ give $|\det M_{S,S}|=|\det M_{S^c,S^c}|$. Hence $Z_N$ is reciprocal and all its roots lie on the unit circle.

#### Connected configurations.

For a nonempty subset $J\subseteq[N]$ and permutations $\sigma,\tau$ of $J$, consider the weight $$w(J,\sigma,\tau)=\operatorname{sgn}(\sigma)\operatorname{sgn}(\tau)
       \prod_{v\in J}M_{\sigma(v),v}\overline{M_{\tau(v),v}} .$$ Call $\gamma=(J,\sigma,\tau)$ a connected configuration if the undirected multigraph of its two sets of permutation edges is connected. Loops and multiplicities are retained. Every pair of permutations contributing to a principal-minor square decomposes uniquely into connected configurations on disjoint sets of labels. Writing $J_i$ for the vertex set of $\gamma_i$, this gives the exact formal identity $$Z_N(z)=\sum_{r\ge0}\frac1{r!}
 \sum_{\gamma_1,\ldots,\gamma_r}
 z^{\sum_i |J_i|}\prod_iw(\gamma_i)
 \prod_{i<j}(1-\mathbf1_{J_i\cap J_j\ne\varnothing}).$$ Expand the last product over graphs on the named indices, with edge weight $\phi_{ij}=-\mathbf1_{J_i\cap J_j\ne\varnothing}$. Grouping graphs by their connected components, or expanding the exponential of the resulting connected series, yields $$\log Z_N(z)=\sum_{r\ge1}\frac1{r!}
 \sum_{\gamma_1,\ldots,\gamma_r}
 z^{\sum_i |J_i|}\prod_iw(\gamma_i)
 \sum_{\substack{G\text{ connected}\\V(G)=[r]}}
 \prod_{\{i,j\}\in E(G)}\phi_{ij}. \tag{5}$$ This is a purely formal identity; each fixed degree is a finite sum.

To bound its coefficient of degree $k$, first specify $r\le k$ and positive sizes $k_1+\cdots+k_r=k$. Give each configuration its own $k_i$ ordered abstract slots, and specify the two abstract permutations on them. Sum over injective label assignments within each configuration and divide by $\prod_i k_i!$ to undo the choices of slot ordering. There are at most $(k!)^2$ permutation patterns.

Partition the $k$ slots into classes $\Pi$ of equal labels. No class meets a configuration twice. The graph of overlaps of configurations, denoted $G_\Pi$, is now determined by the partition. The inner coefficient in (5) is $$c(G_\Pi)=\sum_{\substack{F\subseteq G_\Pi\\F\ {\rm spanning,\ connected}}}
     (-1)^{|E(F)|}.$$ It is zero for disconnected $G_\Pi$, and $|c(G_\Pi)|\le r^{2(r-1)}$ for $r\ge2$ (one for $r=1$). Indeed, fix an edge order. The connected subgraphs having a particular Kruskal minimum spanning tree $T$ form the interval consisting of $T$ and any subset of the remaining edges later than all the edges on their respective paths in $T$. Their alternating sum has modulus at most one. There are at most $r^{2(r-1)}$ trees.

After identifying slots by $\Pi$, every nonzero contribution has a connected Eulerian multigraph with $2k$ physical factors and $v=|\Pi|\le k$ vertices. The remaining sum is over pairwise distinct labels at these $v$ vertices. Distinctness can be removed exactly: sum over permutations $\kappa$ of the $v$ vertices with sign $\operatorname{sgn}(\kappa)$, imposing equality of labels along each cycle of $\kappa$. For a fixed assignment this signed sum factors over its actual equality classes and is one precisely when every class is a singleton, zero otherwise. Each resulting unrestricted graph sum is still connected and Eulerian, has $2k$ physical matrix-entry factors, and has $v'\le v$ vertices. The connected Eulerian graph contraction estimate bounds it by $Np_N^{k-v'+1}\le Np_N$. The argument retains all complex signs until that unrestricted graph estimate; taking absolute values entry by entry before summing would not suffice.

The number of size compositions is at most $2^k$, that of partitions at most $k^k$, the graph coefficient at most $\max(1,k)^{2k}$, and the additional distinctness contractions at most $k!$. Together with the permutation-pattern bound, and ignoring the harmless symmetry divisors, these give a numerical $C_1$ such that $$|b_k|\le Np_N\exp(C_1k\log(k+1)). \tag{6}$$

#### Summation and the entropy bound.

For fixed $0<r<1$, (4) and (6) imply $$\frac{\log Z_N(r)}N=\sum_{k\ge1}\frac{b_k}{N}r^k\longrightarrow0$$ by dominated convergence. Positivity of the coefficients and the degree bound give $1\le Z_N(1)\le r^{-N}Z_N(r)$; taking the limits in that order and then $r\uparrow1$ proves (1).

For the quantitative assertion choose $K=\lfloor\eta\log N/\log\log N\rfloor$, with $\eta>0$ sufficiently small relative to $C_1,c_0$, and $r=1-2\log K/K$. The part of the logarithm up through degree $K$ has absolute value at most $O(KN^{1-c_0/2})$. The remaining part is bounded by $$N\sum_{k>K}\frac{r^k}{k}
 \le \frac{Nr^{K+1}}{(K+1)(1-r)}
 =O\!\left(\frac{N}{K^2\log K}\right).$$ Finally $-N\log r=O(N\log K/K)$, proving (2). The bound on each nonnegative coefficient by $Z_N(1)$ and the binomial entropy asymptotics prove (3).

Equations (4) and (6) also show that the empirical measures of the auxiliary roots $\zeta_j$ converge to Haar measure on the circle: each fixed nonzero Fourier moment tends to zero. These are roots of the principal-minor polynomial, not physical eigenangles. The theorem gives an annealed *upper* entropy scale, with no claim of a matching lower bound, an estimate for inverse determinants, or a computation of the unmarked statistic.
