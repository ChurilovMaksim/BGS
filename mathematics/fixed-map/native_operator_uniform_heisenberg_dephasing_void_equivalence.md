# The true unit void is equivalent to uniform bounded-operator Heisenberg dephasing at the literal pin

Retain the actual $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, zero characteristic, $N=41^n$. Let $Q=\operatorname{Ad} U_N$ on $M_N(\mathbb C)$, with normalized HS norm $\|X\|_{2,N}^2=N^{-1}\operatorname{Tr}X^*X$. Write the eigenphases as $e^{2\pi i u_i/N}$, with cyclic gaps $d_i=u_{i+1}-u_i$ in unfolded units; simplicity on the native tower is the existing FM008 result. Set $H=N^{-1}\sum_i(d_i-1)_+=\frac1{2N}\sum_i|d_i-1|$, the actual true unit void. Denote by $\mathcal E_U$ the exact spectral diagonal conditional expectation (orthogonal projection onto the commutant, not a randomized pin). For $m\ge1$ set
$$
\mathcal A_m=\frac1m\sum_{s=0}^{m-1}Q^s,\qquad
\Delta_m=\sup_{\|X\|_{\rm op}\le1}\|\mathcal A_m X-\mathcal E_U X\|_{2,N}^2.
$$

**Theorem.** For every $q\ge1$ integer and integer $j$ with $|j|\le qN/2$, writing $m=qN+j$, one has
$$
\boxed{\quad \frac4{\pi^2}H^2\le\Delta_N,\qquad
\Delta_m\le(8\pi^3+2)H+2\pi^2\Big(\frac{j}{qN}\Big)^2.\quad}        \tag{1}
$$
In particular $H_N\to0$ if and only if $\Delta_N\to0$. The forward implication holds simultaneously for **all** integer Heisenberg carriers and all $|j|=o(qN)$, uniformly even for growing $q$; it does not require the stricter $H=o(N^{-1/3})$ hard-carrier/complete angular recurrence threshold. The test is in operator-to-normalized-HS norm, over the complete bounded-operator unit ball, not an ensemble average of selected Weyl modes and not the operator-to-operator norm.

**1. Exact upper estimate.** Select a deterministic shifted partition of the unfolded circle into unit bins with $h\le M:=NH$ empty cells; such a partition exists because the average empty count over one unit of origin is $NH$. Keep one point in each occupied cell. Call the retained points good and the other $h$ points bad. Their cyclic good gaps $g_a$ satisfy
$$
G=\sum_a|g_a-1|\le2M+h\le3M.
$$
Indeed removing one point merges adjacent gaps $x,y$, and $|x+y-1|\le |x-1|+|y-1|+1$. This estimate applies through the wrap, while the retained list is nonempty.

In an eigenbasis of $U$, the multiplier of $\mathcal A_m$ on an off-diagonal matrix unit is the scalar clock kernel
$$
f_m(t)=m^{-1}\sum_{s<m}e^{2\pi i s t/N},\qquad
|f_m(t)|=\frac{|\sin(\pi m t/N)|}{m|\sin(\pi t/N)|}.
$$
It always has modulus at most one. For a good-good distinct pair choose its shorter directed arc, of length $0<\delta\le N/2$, with $k\ge1$ directed good-label steps. Because each bin has at most one retained point, $\delta>k-1$. In the chosen orientation let $S$ be the sum of the $k$ corresponding $g-1$'s; then $\delta=k+S$. The two orientations give the same multiplier modulus.

If $\delta\ge1/2$, then $\delta\ge k/2$, and $m|\sin(\pi\delta/N)|\ge q\delta$ from $m\ge qN/2$ and the elementary chord inequality. The sine addition estimate and integer $qk$ give
$$
\begin{split}
|\sin(\pi m\delta/N)|
  &\le|\sin(\pi q S)|+\pi |j|\delta/N,\\
|\sin(\pi q S)|^2&\le \min(1,\pi^2q^2 S^2)\le\pi q|S|.
\end{split}
$$
After squaring the first inequality with $(a+b)^2\le2a^2+2b^2$, we obtain
$$
|f_m(\delta)|^2
  \le 8\pi\,\frac{|S|}{k^2}
           +2\pi^2\Big(\frac{j}{qN}\Big)^2.                       \tag{2}
$$
For $0<\delta<1/2$, necessarily $k=1$ and $|S|>1/2$; the bound $|f_m|\le1$ proves (2) also in this case.

In either directed orientation,
$$
\frac{|S|}{k^2}
 \le\sum_{r=0}^{k-1}\frac{|g_{a+r}-1|}{(r+1)^2}
 \le\sum_{r\ge0}\frac{|g_{a+r}-1|}{(r+1)^2},
$$
where the reversed orientation instead uses $g_{a-1-r}$ and all indices are cyclic. This inverse-square weighted cumulative defect bounds the maximum over every good partner in one row (summing both orientations gives a valid bound for the union). Summing those two orientation bounds over all good rows gives $2G\sum_{r\ge1}r^{-2}=\pi^2G/3$, including arbitrary wraps in the extended infinite sums.

Now let $\|X\|_{\rm op}\le1$. Each squared matrix-entry row sum and column sum of $X$ is at most one. Diagonal units make no contribution to $\mathcal A_m X-\mathcal E_U X$. The sum of squared entries in bad rows and bad columns is at most $2h$; with the clock multiplier at most one, their total normalized error is at most $2H$. On the good rows, multiply the row bound (2) by the squared entry row sums, sum and divide by $N$. The cumulative part is at most $(8\pi/N)(\pi^2G/3)\le8\pi^3H$, and the jitter part is at most $2\pi^2(j/(qN))^2$. This proves the upper inequality in (1). In particular there is no factor $\log N$, no maximum local count assumption and no discarded spectral mass in the final norm; the bad-row contribution is paid in full.

**2. Exact reverse criterion.** In the actual eigenbasis let $X$ be the unitary cyclic spectral successor: it sends each eigenvector to the next in circular phase order. Simplicity and $N>1$ guarantee its diagonal is zero. Its normalized squared response is exactly $N^{-1}\sum_i |f_N(d_i)|^2$. For $0<d\le1$,
$$
|f_N(d)|=\frac{|\sin\pi d|}{N|\sin(\pi d/N)|}
 \ge \frac{\sin\pi d}{\pi d}\ge \frac2\pi(1-d).
$$
The last step follows from $\sin\pi d\ge 2\min(d,1-d)$, separately on $d\le1/2$ and $d\ge1/2$. Thus
$$
\Delta_N\ge\frac{4}{\pi^2N}\sum_i (1-d_i)_+^2
          \ge\frac4{\pi^2}H^2
$$
by Cauchy--Schwarz and the exact cyclic gap sum. This proves the equivalence. The chosen witness is an operator of the actual finite matrix algebra, but is not assumed to be a smooth ordinary physical symbol.

**3. Direct physical response at the literal coupling.** For the true analytic family $U_N(t)=e^{iNtA_N}M_N$ the Hermitian normalized left logarithmic velocity of the whole chronological power is exactly
$$
L_m(\tau)=\frac{1}{iNm}\bigl(\partial_t U_N(t)^m\bigr)_{t=\tau} U_N(\tau)^{-m}
         =\mathcal A_m(A_N).
$$
No derivative in an auxiliary independent kick or twist appears. Its spectral diagonal is the normalized eigenphase slope, with entries $\theta_a'(\tau)/N=(A_N)_{aa}$ in the actual instantaneous eigenbasis. The genuine off-diagonal physical velocity therefore satisfies
$$
\|L_{qN+j}(\tau)-\mathcal E_U A_N\|_{2,N}^2
 \le \|A_N\|_{\rm op}^2\left[(8\pi^3+2)H+
                      2\pi^2\Big(\frac{j}{qN}\Big)^2\right].    \tag{3}
$$
The native finite generator has uniformly bounded operator norm. At the canonical critical void $H=O(N^{-1/2})$, the *squared normalized off-diagonal response* is $O(N^{-1/2})$ uniformly for fixed integer carriers and $|j|\le N^{2/3}$. More generally an actual positive lower bound for the left side in (3) at any integer carrier would imply a positive true unit void; a dimensional lower bound parametrically larger than $N^{-1/3}$, at $j=0$, already excludes the $o(N^{-1/3})$ corridor. These are measurable literal-generator implications, not estimates of that lower response. One may also apply (1) to any actual bounded physical Weyl word instead of the generator, or directly to the complete unit ball.

**4. Precise gap to an unconditional native result.** TRACE2284 supplies scalar Bragg prediction. The multi-carrier convolution and complete angular recurrence companions concern carrier width or averaged angular-band rank and have the $o(N^{-1/3})$ corridor. Here the exact Cesàro kernel is a different chronological observable, applies uniformly to each chosen bounded matrix, and has the full vanishing-void equivalence without that restriction. The ordinary trace pressure-prefix upper bound and all-Bloch marked Gram do not control the required pinned norm $\Delta_N$ from below. Actual fixed-time mixing and generator commutant bounds show no exact invariant nonconstant smooth generator, but do not lower-bound its Heisenberg normalized off-diagonal velocity. In particular qualitative phase independence only makes the off-diagonal multipliers nonzero, not dimension-uniformly large. No strict actual positive dimension-independent $\liminf H_N$, order-one $\Delta_N$, full canonical plateau or Sine law is proved.
