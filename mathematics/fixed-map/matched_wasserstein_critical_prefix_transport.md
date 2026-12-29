# Sharp critical harmonic transport from a sparse-discrepancy reference, and the actual level $41^{33}$

**Registry:** BGS-TRACE-1864. Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


Work on an unfolded circle of circumference $N\ge5$. Two configurations have $N$ labels $x_a,y_a$. Set $p_m(x)=\sum_a e^{2\pi i m x_a/N}$, $P(x)=\sum_{1\le m<N/4}|p_m(x)|^2/m$, and define $D_P(x,y)^2=\sum_{1\le m<N/4}|p_m(x)-p_m(y)|^2/m$. Suppose the **reference** $y$ satisfies the additive upper discrepancy bound
\[
        \#\{a:y_a\in I\}\le |I|+B                             \tag{1}
\]
for every circular interval, with counts including multiplicity. Fix any matching and let $s_a$ be shortest nonnegative unfolded distances. Write $J=\lceil\log_2(N/4)\rceil$, $W=N^{-1}\sum s_a$ (minimizing over matchings gives $W_1$). The following finite critical transport bounds hold:
\[
  \frac{|\sqrt{P(x)}-\sqrt{P(y)}|^2}{N}\le D_P(x,y)^2/N\le (558J+198B)W.                 \tag{2}
\]
More precisely, if the **same matching** has $s_a\le a_a+b_a$, $a_a,b_a\ge0$, with $N^{-1}\sum a_a^2\le\sigma^2$, $N^{-1}\sum b_a\le e$, then
\[
       D_P(x,y)^2/N\le8(279+33B)\sigma^2+2(558J+198B)e .                              \tag{3}
\]
This separates the genuinely mean-square part from an uncontrolled-tail, mean-only part. A mean distance to the nearest reference point does not suffice in place of a mass-preserving matching. All sums use the same labels of the reference-to-target matching.

## Proof of the transport estimates

For each dyadic frequency $K=2^j<N/4$, let $t=N/K$, partition the unfolded circle into $K$ equal half-open cells of length $t$, and use the full octave $K\le m<2K$ as an upper majorant for its possibly truncated contribution. At arbitrary points $z_a$ and for arbitrary complex coefficients $c_a$ we have
\[
 \sum_{K\le m<2K}|\sum_a c_a e^{2\pi i m z_a/N}|^2
       \le9K\sum_C\left(\sum_{a:z_a\in C}|c_a|\right)^2.                             \tag{4}
\]
Indeed center a triangular Fourier majorant at $K+\lfloor K/2\rfloor$ with half-width $2K$: its weights are at least $3/4$ on the tested integers. After modulation its kernel has absolute value $F_{2K}(u)=(2K)^{-1}|\sum_{h<2K}e^{2\pi i h u}|^2$. Within the same or adjacent cells this is at most $2K$. At cyclic cell distance $d\ge2$ it is at most $K/[8(d-1)^2]$, using $|\sin\pi u|\ge2\|u\|$. The row sum of the cell majorant is bounded by $K(6+\pi^2/24)$: at most three cells at distance zero or one contribute $2K$ each, and at most two at each distance $d\ge2$ contribute $K/[8(d-1)^2]$ each; this overcount is valid also on a short cyclic grid. Multiply by $4/3$ and use $2ab\le a^2+b^2$ to obtain (4).

Call an arc short at this scale if $s_a\le t/4$, otherwise long. Write $h_t(s)=\min(4s^2/t,s)$. For short arcs use constant-speed shortest-path transport (choose either sign for a tie). The derivative of the $m$-th Fourier trace has factor $2\pi i m/N$ and coefficients the signed speeds. At each intermediate time, any current $t$-cell has short origins in an enlarged interval of length at most $3t/2$; if this covers the circle the bound $3t/2+B$ still holds. Thus Cauchy--Schwarz inside each cell and (1) give
\[
  \sum_C (\sum_{a\text{ short in }C}s_a)^2\le(3t/2+B)\sum_{a\text{ short}}s_a^2.
\]
Jensen in path time, $m<2K$, and (4) yield for its squared norm with $1/m$ weight
\[
 E_{\mathrm {short}}\le {72\pi^2\over t^2}(3t/2+B)\sum_{a\text{ short}}s_a^2
  = (27\pi^2+18\pi^2 B/t)\sum_{a\text{ short}}h_t(s_a).                              \tag{5}
\]
For a nonempty family of $S$ long arcs set $L=\sum_{\rm long}s_a>St/4$; in the empty case its contribution is zero. Their source bin counts satisfy $Q_0=\sum n_C^2\le(t+B)S$. In any destination cell with $q$ such arcs, order their distances increasingly: the first $i$ origins lie in the destination cell expanded by $s_{(i)}$ on both sides. By (1), $i\le t+B+2s_{(i)}$, including when the expanded cell wraps or covers the entire circle. Summation gives $q^2\le2(t+B)q+4\sum_{\rm cell}s_a$. Hence the destination counts satisfy $Q_1\le2(t+B)S+4L$. Apply (4) to the two endpoints separately, using $m\ge K$ and the squared triangle inequality. The long-arc contribution is at most
\[
 E_{\mathrm {long}}\le18(Q_0+Q_1)\le(288+216B/t)\sum_{\rm long}h_t(s_a).            \tag{6}
\]
Combining via $(\sqrt{c_1 L_1}+\sqrt{c_2 L_2})^2\le(c_1+c_2)(L_1+L_2)$ and $\pi^2<10$ proves the stronger octave inequality
\[
   \sum_{K\le m<2K}{|p_m(x)-p_m(y)|^2\over m}
       \le(558+396 B/t)\sum_a h_t(s_a).                                                   \tag{7}
\]
The proof works for arbitrary integer $K\ge1$, even when $t<1$. For the prefix, the full-octave upper bound covers all integers $1\le m<N/4$ exactly once, with extra nonnegative terms only in the last octave. The geometric sums over the dyadic $K<N/4$ give $\sum K/N<1/2$ and $\sum(K/N)^2<1/12$. Since $h_t(s)\le s$, (2) follows. Also $h_t(s)\le 2(4a^2/t+b)$ if $s\le a+b$: when $b\le t/4$ square the sum, and when $b>t/4$ use $a\le4a^2/t+t/16\le4a^2/t+b$. Summing (7) with these bounds proves (3). Thus $B$ contributes **once**, not once per octave. This logarithmic counting is essential for hierarchical bare combs with $B=O(\log N)$.

The corresponding full Abel estimate for $E_\theta(x)=\sum_{m\ge1}e^{-\theta m/N}|p_m(x)|^2/m$ is
\[
 |\sqrt{E_\theta(x)/N}-\sqrt{E_\theta(y)/N}|^2
     \le C_\theta [\log(2N)+B]W\qquad (\theta>0\text{ fixed}).                          \tag{8}
\]
Sum (7) over all dyadic $K$, using the extra $e^{-\theta K/N}$ at each block; $\sum e^{-\theta K/N}=O_\theta(\log(2N))$ and $\sum(K/N)e^{-\theta K/N}=O_\theta(1)$. No gap or global minimum spacing is needed for either configuration.

## Sharpness and scope of asymptotic implications

Starting with the regular $N$-clock ($B=1$ suffices), move $1\ll k\ll N$ consecutive points into a simple cluster of diameter $O(N^{-2})$ in unfolded units at their center. Here $W_1\asymp k^2/N$ since filling such a cluster requires order $k^2$ total distance from distinct unit-spaced points, attained in order by this explicit matching. Its prefix difference has squared norm $\asymp k^2\log k$: the removed geometric sum is small compared with the new size $k$ at $4N/k\le m<N/4$, while at low frequencies displacement gives the matching elementary upper bound. These are the earlier sharp cluster estimates, not a new scalar counterexample. At $k\asymp\sqrt N$ this shows the $\log N$ in (2) cannot generally be dropped, even for bounded reference discrepancy. At $k\asymp\sqrt{N/\sqrt{\log N}}$ one has $W_1\to0$ but $P(x)/N\to\infty$: the strong order-$N$ criterion is not a consequence. Macroscopic equidistribution and simplicity may both hold in these comparisons.

If a reference with $B=O(\log N)$ has $P(y)=o(N\log N)$, then unfolded $W_1=o(1)$ implies the same weak prefix for $x$. This special corollary must **not** be presented as an affirmative route to weak Sine statistics via the bare comb: the existing [prime-power transport obstruction](critical_prime_power_transport_20261129.md) proves that even a *bounded mean* unfolded distance to that reference prevents a weak-Sine subsequence. The following genuinely stronger criterion permits a growing mean and is not subject to that bounded-mean obstruction. Neither its hypotheses nor weak Sine statistics are asserted for the literal fixed-coupling tower.

## Sharp growing displacement cutoff for the weak harmonic criterion

Suppose in addition that the squared occupancies of the $N$ equal unit cells of the **reference** obey $\sum n_C^2\le C_0N$. For every $L\ge1$,
\[
 {D_P(x,y)^2\over N}\ \le\ C C_0 L\log(2+L)+2(558J+198B){1\over N}\sum_{s_a>L}s_a,                     \tag{10}
\]
with $C$ absolute. To see the sharper first term, consider only the matches with $s_a\le L$. At any intermediate time, any two such labels in a common cell of length $t=N/K\ge4$ started within circular distance $t+2L$. The number of all reference ordered pairs with distance at most $H$ is at most $C(1+H)\sum n_C^2$: on the unit cyclic grid this counts index offsets of distance at most $H+1$, and $\sum_u n_un_{u+h}\le\sum_u n_u^2$. The same bound trivially covers $H\ge N/2$. Consequently the **sum** of coarse squared counts at any time, including either endpoint, is at most $C C_0 N(t+L)$. This uses the pair cap, not an unjustified maximum occupancy. If $t\ge L$, bound the speeds by $L$ in the derivative/large-sieve calculation (5); this gives $C C_0 N L^2/t$ per octave, whose geometric sum is $O(C_0NL)$. If $4<t<L$, use (4) separately at the two endpoints, not differentiation: the cost is $O(C_0NL)$ on each of at most $C\log(2+L)$ such octaves. The large-arc subset still satisfies (7) with the original upper discrepancy, since thinning cannot increase reference counts. The squared triangle inequality gives (10).

In particular, suppose $B=O(\log N)$, $C_0=O(1)$ and there is a cutoff $L_N\ge1$ such that
\[
 L_N\log(2+L_N)=o(\log N),\qquad N^{-1}\sum_{s_a>L_N}s_a=o(1).                  \tag{11}
\]
Then the two sets of angles have $D_P^2=o(N\log N)$ and $P(x)=o(N\log N)$ holds if and only if $P(y)=o(N\log N)$. This allows *diverging* typical unfolded displacements, for example displacements uniformly $O((\log N)^{3/4})$, and does not assume Palm UI, independence or a vanishing mean. Uniform integrability of an entire matched displacement array is a more restrictive sufficient condition (use fixed $L$ in (10), take limsup in $N$, then $L\to\infty$). The phrase 'if and only if' here is for the weak energies of the two arrays **under** (11), not necessity of a particular transport criterion.

The order of (11)'s maximal uniform size is sharp in general, even on the required dimensions. Let $k\mid N$, $k\to\infty$, $q=N/k\to\infty$. Start from the regular $N$-clock, group consecutive $k$ sites in each of $q$ translated identical cells, and move each group near its midpoint, placing the $k$ sites at distinct offsets less than $N^{-2}$ in unfolded units; use the same offsets in every translated cell. The displacement is at most $k$, all angles are simple, and the smooth macroscopic limit is uniform. The new trace vanishes unless $q\mid m$ by summing the translated groups. For $m=jq<N/4$, the phases of each group lie in an arc of size $O(N^{-2})$ after multiplication, and the group centers have common phase, so $N/2\le |p_{jq}|\le N$ for large $N$. The old prefix is zero. Hence $P(x)/N\asymp k\log k$, with exactly the same localization cost as the order in (10). On $N=41^n$ take $k=41^{\lfloor\log_{41}(n/\log n)\rfloor}$ for sufficiently large $n$. Then $k\asymp\log N/\log\log N$, and one already has $P(x)\asymp N\log N$ at the critical displacement order. These comparisons do not give native spectral displacements or make a claim about a limiting numerical prefactor.

## Literal isolated level $N=41^{33}$ from an existing, correctly scaled matching

For the bare $M_N$, TRACE-1458 gives its cycle decomposition: one singleton and eight copies of a regular clock of each length $5\cdot41^{s-1}$, $1\le s\le n$, up to a shared rotation. A clock component of length $L$ contributes at most $1+L|I|/N$ labels to a circular interval; summing sizes gives (1) with $B=8n+1$. The unit-bin squared counts are at most the bare tooth multiplicity sum $1+(42/5)(N-1)<9N$, since the distinct bare teeth are more than one unfolded unit apart. The earlier finite-prefix companion (exact bare harmonic formula (3), source digest `59c8f132da4ca4889327c41cbe09f358e4930c3064081d95a13ae04d78799717`) gives $P(M_N)/N<14$ throughout the tower.

At the *actual* positive-coupling $U_N$, $n=33$ only, TRACE-1600 §3, equation (5) explicitly gives a **single** common-seam matching from these bare angles to the true angles via onsite intermediates with unfolded $N^{-1}\sum a_i^2<(.233)^2$ and $N^{-1}\sum b_i<.01614$. The short direct distances obey $s_i\le a_i+b_i$. These are not two unrelated optimal couplings or the older headline $.355$ bound; the source itself also records the implied $.24914$ upper bound on the same origin. Here $B=265$ and $J=175$ (equivalently $2^{174}<41^{33}/4<2^{175}$). Equation (3) gives
\[
 D_P^2/N < 8(279+33\cdot265)(.233)^2+2(558\cdot175+198\cdot265)(.01614)
       =8765.105088 .
\]
Together with $P(M_N)/N<14$, in particular
\[
               0\le P(U_{41^{33}})/41^{33}<9500 .                                      \tag{9}
\]
For elementary roundoff-free verification, $8765.105088<(937/10)^2$ and $14<(15/4)^2$, while $(937/10+15/4)^2<9500$. This is a coarse **finite upper bound**, not an evaluation, a lower bound, a claim for $31,32$ or for $n>33$, or evidence that the actual value is near the displayed cap. It does not follow by replacing $W_2$ with $W_1$ in the earlier RMS crossing lemma, which would be invalid.
