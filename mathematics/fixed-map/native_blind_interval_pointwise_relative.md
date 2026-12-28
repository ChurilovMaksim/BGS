# Uniform relative phase loss and Poisson rare-offset fields on all Heisenberg dates

**Candidate BGS-TRACE-2012.** All results concern actual squares of cyclic, coherently summed raw traceless-offset amplitudes for the original fixed kick and pin. The independent Poisson field below is a comparison for visits of those offset *records*, not for eigenangles of the map. No randomness is applied to the map. The rare process theorem uses the full residue alphabet; it is not asserted for arbitrary congruence bins.

## 1. Finite comparison with no loss on rare exterior words

Keep the notation and gaps of [TRACE-2007](native_blind_interval_signed_raw_graph_phase_loss.md), including $H$, $D=N^2-1$, $Q=\operatorname{Ad} U_N|_H$, the full or stretched-log projections $\mathsf P_a$, $A_a=\mathsf P_a Q$, $B_v=A_{v_k}\cdots A_{v_1}$, and $Z^\circ(z)=\operatorname{Tr}_H B_z$. In particular the scalar line is excluded even on the all-zero word. The sum over hidden coarse labels is a sum of squares of coarse *amplitudes*; do not identify it with squaring after summing fine records. Write $\|\cdot\|_2$ for the unnormalized Hilbert--Schmidt norm. On the cyclic $d$ dates remove an interval of $g$ dates, rotate to see the exterior word $v$ contiguously, and put
\[
 P(v)=\sum_{|u|=g}|Z^\circ(v,u)|^2,\quad S(v)=\sum_{|u|=g}Z^\circ(v,u)^2,\quad
 \beta(v)=D^{-1}\|B_v\|_2^2,\quad Z_{\rm tot}=\sum_z |Z^\circ(z)|^2 .
\]
Thus $\sum_v\beta(v)=1$. Write $\epsilon_g$ for the common upper bound on the two transfer errors in TRACE-2007 (8); one can use $(1-\delta_N/6)^{\lfloor(g-1)/2\rfloor}$, for $g\ge3$. Then for **every** $v$,
\[
 \max\{|P(v)-\beta(v)|,\ |S(v)|\}
 \le \epsilon_g\|B_v\|_1^2\le D^2\epsilon_g\,\beta(v).                 \tag{1}
\]
Indeed, for the positive trace subtract the rank-one maximally entangled projector from the hidden transfer, and for the signed trace subtract zero. Trace duality and the tensor trace norms $\|B_v\otimes\bar B_v\|_1=\|B_v\|_1^2=\|B_v\otimes B_v\|_1$ give the first inequality. The second is singular-value Cauchy--Schwarz. This is pointwise relative, not a division of a total-variation bound by the probability of the visible event. If $\beta(v)=0$ both vanish. For $r=D^2\epsilon_g<1$, under $\mu(z)=|Z^\circ(z)|^2/Z_{\rm tot}$, every nonnull exterior observation, however rare, has
\[
 \left|\mathbb E_\mu\!\left[\exp(2i\arg Z^\circ)\mid v\right]\right|
 = |S(v)|/P(v)\le r/(1-r).                                             \tag{2}
\]
Any event or observation measurable from these exterior labels inherits the same bound, by summation. No uniformity of higher phase harmonics is asserted. Taking the empty exterior also gives $|Z_{\rm tot}-1|\le D^2\epsilon_d$.

## 2. Arbitrarily many separated blocks: positive likelihood ratios

Define on $\operatorname{End}H$ the channel
\[
 \mathcal P(X)=\sum_a\mathsf P_a X\mathsf P_a,\qquad
 \Phi(X)=\mathcal P(QXQ^*)=\sum_a A_a XA_a^* .
\]
It is trace preserving and unital, and an HS contraction by orthogonal pinching. Its vectorized matrix is the positive-square transfer $T_+$ of TRACE-2007, with fixed projector $X\mapsto (\operatorname{Tr}X) I/D$. Thus for every $X\ge0$,
\[
 (1-D\epsilon_g){\operatorname{Tr}X\over D} I
 \ \le\ \Phi^g(X)\ \le\
 (1+D\epsilon_g){\operatorname{Tr}X\over D} I.                          \tag{3}
\]
Indeed the error in operator norm is at most its HS norm, at most $\epsilon_g\|X\|_2\le\epsilon_g\operatorname{Tr}X$. The conclusion also holds for $X=0$, so no nonzero-probability normalization is hidden.

Let $r$ disjoint nonempty observed blocks on the cyclic clock be separated by $r$ gaps of lengths $g_0,g_1,\ldots,g_{r-1}$, designating $g_0$ the closing gap. The blocks and gaps partition all dates; adjacent labels on opposite sides of a gap $g_j$ are $g_j+1$ dates apart. Let $P(v_1,\ldots,v_r)$ denote the **unnormalized true cyclic positive marginal** after *incoherently* forgetting all the specified hidden labels. If $a_0=D^2\epsilon_{g_0}<1$ and $a_j=D\epsilon_{g_j}<1$ for $j>0$, then
\[
 \prod_{j=0}^{r-1}(1-a_j)\prod_{i=1}^r\beta(v_i)
 \ \le\ P(v_1,\dots,v_r)\ \le\
 \prod_{j=0}^{r-1}(1+a_j)\prod_{i=1}^r\beta(v_i).                       \tag{4}
\]
First apply (1) at the closing gap to *each complete complementary word*, before summing its interior hidden labels. This changes that comparison into the open stationary experiment beginning at $I/D$, with relative factor $1\pm a_0$. An observed block sends positive $X$ to $B_{v_i}XB_{v_i}^*$ and a forgotten interior gap sends it to $\Phi^{g_j}(X)$. Taking the first block from $I/D$ gives trace $\beta(v_1)$. Applying (3), a positive sandwich by the next $B_{v_i}$ and the trace gives at each following step a relative multiplier $(1\pm a_j)\beta(v_i)$. This proves (4) without conditioning on a lower bound for any record. Normalized $\mu$ requires division by $Z_{\rm tot}$, not silent replacement of its circular boundary by a stationary initial state. Summing (4) preserves it for any event in each block; count or length of letters need not be bounded.

## 3. No blind dates in the rare-event observable

Now use **full** modulo-$N$ readouts $P_a$, $N=41^n$, with $c_1N\le d\le c_2N$, fixed $0<c_1\le c_2$. At each date $t=1,\ldots,d$ fix any set $E_t\subset\mathbb Z/N$ of at most $q=q_N$ offsets. The sets may differ arbitrarily with $t$ and $N$, but are fixed before sampling the record. The field $\mathcal H(z)$ records $(t,z_t)$ for **every** $t$ with $z_t\in E_t$, including their exact positions and labels. Let $\Pi_N$ be the independent Poisson variables of mean $1/N$ at each allowed site $(t,a)$, $a\in E_t$, considered on the same multiset space as $\mathcal H$. Define the complex signed measure $\sigma(z)=Z^\circ(z)^2$ (without normalization). With $\gamma=1/100$ and $g=\lceil(\log N)^4\rceil$, the following quantitative comparisons hold for $1\le q\le N^\gamma$:
\[
 \begin{split}
 d_{\rm TV}(\mathcal L_\mu(\mathcal H),\Pi_N)
   &\le C\big[q^2 g N^{-2\gamma}
          +q^{3/2}\sqrt{g/N}+q^2/N\big]+O_A(N^{-A}),\\
 \|\mathcal H_*\sigma\|_{\ell^1}
   &\le C q g/N+O_A(N^{-A}).                                           \tag{5}
 \end{split}
\]
The case $q=0$ has zero positive discrepancy and $\|\mathcal H_*\sigma\|_{\ell^1}\le D^2\epsilon_d$. The first inequality tends to zero, in particular, for fixed $q$ and even $q=o(N^{1/100}/\log^2 N)$. Its comparison is total variation of the *whole fine lattice point configuration*, not just its number of events or a few factorial moments. When there are $s$ fixed distinct target labels at every date and $d/N\to T>0$, their counts converge jointly to independent $\mathrm{Poisson}(T)$ variables; the marked point processes at times $t/N$ converge to independent rate-one Poisson processes on $[0,T]$. The actual positive law of every bounded test of the field has this comparison. The signed-square expectation of every such test is $o(1)$ if its norm is bounded independently of $N$. It is not a statement about unsigned one-copy amplitudes or about the eigenvalue point process.

### 3.1 Native all-lag anti-clustering

For a single fine outcome the stationary open marginal is exactly $\rho_a=\operatorname{rank}P_a/D=(N-\mathbf1_{a=0})/D$. Observing $a$ from $I/D$ yields subnormalized state $P_a/D$. Hence for two ordered dates at lag $k\ge1$ the stationary joint probability is
\[
 p_{ab}(k)=D^{-1}\operatorname{Tr}[P_b\Phi^k(P_a)].                    \tag{6}
\]
Here lag one means adjacent observations with **zero hidden labels between them**. For $W_{ba}=P_b QP_a$, the full-alphabet [shifted-block bound](physical_sparse_displacement_clock_words.md) gives $\|W_{ba}\|\le C(1+\max\{|a|_N,|b|_N\})^{-\gamma}$, using centered residue distances and $\gamma=1/100$. Also $\|W_{ba}\|_2\le C$ uniformly: each of the $N^2$ entries in the full matrix-unit offset block is a product of two matrix elements of $U_N$, of modulus at most $C/N$ by the [native four-branch estimate](four_branch_parametrix.md); compression to $H$ does not increase either norm. See [TRACE-483](physical_native_single_step_offset_entropy.md), the unmeasured coherent trace paragraph. Thus $p_{ab}(1)=D^{-1}\|W_{ba}\|_2^2\le C/N^2$.

Let $X_a=\mathcal P(QP_aQ^*)$ and $Y_b=\mathcal P(Q^*P_bQ)$. Both are block diagonal. In block $c$, these equal $W_{ca}W_{ca}^*$ and $W_{bc}^*W_{bc}$ respectively. The HS square of either is therefore bounded by
\[
 C\sum_{c\bmod N}(1+|c|_N)^{-2\gamma}\le C N^{1-2\gamma},              \tag{7}
\]
using $\operatorname{Tr}[(W^*W)^2]\le\|W\|^2\|W\|_2^2$. For $k\ge2$,
\[
 D p_{ab}(k)=\langle Y_b,\Phi^{k-2}(X_a)\rangle_{\rm HS}.
\]
Indeed $\Phi^{k-2}(X_a)$ is already block diagonal, including $k=2$, so the adjoint tester $Q^*P_bQ$ may be pinched without changing this scalar. HS contraction and (7) give $p_{ab}(k)\le C N^{-1-2\gamma}$ uniformly in *all* $k\ge2$ and both letters. At long lag, where $k-1\ge g$ hidden dates separate the observations, (3) gives the sharper $p_{ab}(k)\le(1+D\epsilon_{k-1})\rho_a\rho_b$: start with the seen state $P_a/D$, evolve through the $k-1$ forgotten outcomes and then perform the $b$ observation. Summing over the predetermined one-date sets introduces at most $q^2$ in each pair bound. Uniform native smoothing, not just spectral mixing of widely separated times, excludes clusters of repeated rare hits.

### 3.2 Block comparison in total variation

For full residues TRACE-1964/2007 give $\delta_N\ge c/\log^2N$, hence every gap $g'\ge g$ has $\epsilon_{g'}=O_A(N^{-A})$ for each fixed $A$, including after multiplication by any fixed polynomial in $N$. Partition the cyclic dates into equally many retained blocks and deleted buffers of length $g$, setting $L=\lceil\sqrt{Ng/q}\rceil$, $J=\lfloor d/(L+g)\rfloor$. For large $N$ we have $g=o(L)$ and $L=o(d)$ uniformly in the stated range of $q$. Distribute the $d-Jg$ other dates among $J$ blocks as equally as possible; their lengths lie in $[L,2L+2g]$ and $J=O(N/L)$. Apply (4) to all these blocks, using one buffer for the closing comparison. The upper and lower likelihood ratios relative to the product of the $J$ independent *stationary Born block laws* differ from $1$ by $O_A(N^{-A})$, since $J\le d=O(N)$ and $Z_{\rm tot}=1+O_A(N^{-A})$. This is TV comparison of the complete raw words in the retained blocks, so applies to their marked-hit function with no word-count cost. By the one-letter circular estimate (1) with a $d-1$ closing gap, deleting all buffers changes the hit-field law by at most
\[
 C q J g/N=O(qg/L)
\]
in TV, using the probability that any such date is hit. Deletion in the independent categorical reference (one mark $a$ with probability $\rho_a$ at date $t$, or zero with probability $1-\sum_{a\in E_t}\rho_a$) costs the same order. No probability of events inside the buffers is neglected without this charge.

Within one Born block, let $K$ be its number of hits. The sum of $\mathbb E[K(K-1)]$ over the independent blocks is at most
\[
 C(q^2 g N^{-2\gamma}+q^2 L/N).                                        \tag{8}
\]
There are $O(Ng)$ ordered close pairs ($k-1<g$), controlled by (6),(7) including the adjacent case, and $O(NL)$ ordered remaining pairs, controlled by (3) at $k-1\ge g$. For the independent categorical reference on the same blocks the sum is $O(q^2 L/N)$. These two laws have the **same single-date marked marginals** $\rho_a$ inside each block, because the open initial state is $I/D$ and $\Phi$ is unital. For any two fields in a block with identical one-date marked marginals, their TV distance is at most a constant times the sum of their second factorial moments of the total count: compare each law to the same possibly signed table giving each single-hit configuration its marginal, the empty configuration mass $1-\mathbb E K$, and full multisets of size $\ge2$ weight zero. Summing singleton discrepancies charges $\mathbb E[K\mathbf1_{K\ge2}]\le\mathbb E[K(K-1)]$; the empty discrepancy is $\mathbb E[(K-1)_+]$ and the remaining mass is $\Pr(K\ge2)$, each also bounded by that factorial moment. The comparison table need not be a probability. Tensor TV is subadditive for *probability* factors, giving (8) as a simultaneous cost for all blocks.

Putting the terms together yields $O_A(N^{-A})+O(qg/L+q^2 g N^{-2\gamma}+q^2 L/N)$. With the chosen $L$ the two terms in $L$ are $O(q^{3/2}\sqrt{g/N}+q^2/N)$. Finally the independent categorical reference differs in TV from independent per-site, per-label Poisson variables of respective means $\rho_a$ by $O(\sum_t(\sum_{a\in E_t}\rho_a)^2)=O(q^2/N)$: compare empty and single-hit probabilities via $e^{-x}=1-x+O(x^2)$ and bound the two-or-more Poisson probability by $x^2/2$. Replacing those means by $1/N$ changes TV by at most the sum of their absolute differences, by independent Poisson additions. This costs $O(1/N+q/N^2)$: for $a=0$ the single-site difference is $O(N^{-2})$ and for $a\ne0$ it is $O(N^{-3})$. This proves the first inequality in (5). For fixed labels, independent lattice Poisson counts on each time interval have mean its number of dates divided by $N$; equivalently their Laplace functionals are the corresponding Riemann sums for the stated continuum limit.

### 3.3 Signed full-clock field

Censor just **one** interval $I$ of $g$ dates in the hit field, obtaining $\mathcal H_{\bar I}$. By TRACE-2007 (7), the pushforward of $\sigma$ by this function of the exterior labels has counting $\ell^1$ norm at most $D^2\epsilon_g$. For a single sample that has a hit in $I$, changing its output from $\mathcal H_{\bar I}$ to $\mathcal H$ changes a unit point mass by norm at most two; on the remaining samples the two are identical. Since $|\sigma(z)|=|Z^\circ(z)|^2$ exactly,
\[
 \|\mathcal H_*\sigma\|_{\ell^1}
 \le D^2\epsilon_g+
 2Z_{\rm tot}\,\mu\{\text{some }t\in I\text{ is hit}\}
 \le D^2\epsilon_g+C qg/N .
\]
The last bound uses the one-date cyclic marginal, not a Markov assumption or the positive Poisson limit. This proves the second inequality in (5), even though the final predictor may use **all dates** and the true hit times, multiplicities and labels. As boundary checks, allowing every offset to count as a hit forces one hit per date rather than a Poisson field; using only long-gap mixing without (7) allows clusters of rare hits. Neither replacement is part of the proof.

**Sources and scope.** Full and stretched-log gap/rank inputs for (1)--(4) are TRACE-1964, TRACE-2002 and the signed-vs-positive rank transport of TRACE-2007. The point process in (5) uses the full-resolution gap only, the native power-$1/100$ two-offset bound and entrywise four-branch estimate above. The shifted-block bound is cited as an actual mathematical source, not an invented separate claim number. Earlier Poisson laws for pairings of coordinate-position trajectories of the unistochastic matrix $|U_{xy}|^2$ concern a different measure (see the [distinction of path laws](native_incoherent_closed_path_uniform_Poisson_occupation_and_exponential_mismatch.md)). Here an entire coherent offset word is traced first and **then** squared; the open channel is used solely through quantified cyclic comparison. The positive total/rare field and signed-square tests are not the unmonitored one-copy scalar, its $-4/3$ compensation, full sine law, nor any Poisson law for eigenangles. The finite computations and Lean algebraic controls for this result do not establish the analytic gap or the asymptotic statement on their own.
