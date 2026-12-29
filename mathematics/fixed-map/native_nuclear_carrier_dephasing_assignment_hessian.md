# Exact assignment norm of the physical carrier response and its signed Hessian and adjacent-clock tests

Keep the simple actual $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, zero characteristic, $N=41^n$. Let $Q=\operatorname{Ad} U_N$, let $\mathcal E_U$ be its exact fixed-space spectral diagonal expectation, and use normalized Schatten norms $\|X\|_{p,N}=(N^{-1}\operatorname{Tr}|X|^p)^{1/p}$. Write $e^{2\pi i u_i/N}$ for the actual eigenvalues in circular order, $d_i=u_{i+1}-u_i$, and $H=N^{-1}\sum_i(d_i-1)_+$. For $m\ge1$ set
$$
\mathcal A_m=m^{-1}\sum_{s=0}^{m-1}Q^s,\quad
\Delta_m=\|\mathcal A_m-\mathcal E_U\|_{{\rm op}\to 2,N}^2,\quad
\Theta_m=\|\mathcal A_m-\mathcal E_U\|_{{\rm op}\to 1,N}.
$$
The following supplements the uniform carrier operator--HS criterion, using exact assignment and a sharper nuclear response.

## 1. Exact finite optimum and nearly linear void criterion

For $i\ne j$, put $w_{ij}=|m^{-1}\sum_{s<m}\exp(2\pi i s(u_i-u_j)/N)|$, and $w_{ii}=0$. Then
$$
\Delta_m=N^{-1}\max_{\pi\in S_N}\sum_i w_{i,\pi(i)}^2,\qquad
\Theta_m=N^{-1}\max_{\pi\in S_N}\sum_i w_{i,\pi(i)}.             \tag{1}
$$
Indeed in the actual eigenbasis the map is an entrywise multiplier with these moduli. For the squared HS norm, the matrix of squared entries of any contraction is doubly substochastic. For the normalized nuclear norm use duality against any contraction $B$: the entry weights $|X_{ij}B_{ji}|$ are likewise doubly substochastic by row and column Cauchy--Schwarz. Any such nonnegative matrix is dominated entrywise by a doubly stochastic matrix: add the product of its row and column deficits divided by their common sum, unless that sum is zero. The Birkhoff theorem bounds either objective by its maximum over permutations. Conversely insert a permutation unitary $X$ attaining the indicated maximum; the multiplier output is a weighted monomial matrix with singular values the indicated weights. This attains each upper bound exactly (one need not choose the same permutation for the two optima).

For all integers $q\ge1,\,j$ with $|j|\le qN/2$, writing $m=qN+j$, one has
$$
\boxed{\quad \frac2\pi H\le\Theta_N,\qquad
\Theta_m\le4H+12\pi H\log(2e/H)+\pi |j|/(qN).\quad}             \tag{2}
$$
Here $H\log(2e/H)$ means zero at $H=0$. In particular $\Theta_N\to0$ if and only if the true unit void vanishes. The estimate holds uniformly for growing carriers as well. Unlike a bound obtained by HS-to-nuclear Cauchy--Schwarz, its upper order is $H\log(e/H)$, much smaller than $\sqrt H$.

For the upper, use the same deterministic shift into unit bins with $h\le M=NH$ holes and retain one point from each occupied cell. The cyclic good gaps $g_a$ satisfy $G=\sum_a|g_a-1|\le2M+h\le3M$, by the gap-merger inequality; pay bad rows and bad columns in full, as below. For a directed shorter arc between distinct good points, let $\delta\le N/2$ be its length, $k\ge1$ its good label offset, $S=\delta-k$ the directed sum of $g-1$'s. Then $\delta>k-1$. If $\delta\ge1/2$, use $m|\sin(\pi\delta/N)|\ge q\delta$, $|\sin(\pi qS)|\le\pi q|S|$, and the sine addition inequality. If $0<\delta<1/2$, then $k=1,\,|S|>1/2$ and use the trivial bound one. In both cases
$$
|f_m(\delta)|\le 2\pi |S|/k+\pi |j|/(qN),\qquad
|f_m(\delta)|\le 2/k.
$$
The second inequality follows from the same denominator when $k\ge2$, and is trivial at $k=1$.

For any integer $K\ge1$ and $k\le K$,
$$
|S|/k\le \sum_{r=0}^{K-1}\frac{|g_{a+r}-1|}{r+1},
$$
or the reversed version with $g_{a-1-r}$. Extend cyclically even when $K$ exceeds the good list length. For $k>K$ use the bound $2/K$. The sum of both directed row envelopes over all good rows is exactly $2G\sum_{r=1}^K 1/r$. The dual products of contraction entries used in (1) have row and column sums at most one, so bad rows and columns contribute at most $2h/N\le2H$; on good rows multiply by the row maximum. Thus
$$
\Theta_m\le 2H+12\pi H(1+\log K)+2/K+\pi|j|/(qN).
$$
Choose $K=\lceil1/H\rceil\le2/H$ if $H>0$, or let $K\to\infty$ if $H=0$, to prove (2)'s upper. For the reverse use the actual circular successor permutation in (1). When $0<d\le1$, $|f_N(d)|\ge\sin(\pi d)/(\pi d)\ge 2(1-d)/\pi$. Summing those terms proves the lower.

This gives an actual nonzero, but only dimension-dependent, response floor at the original fixed coupling: the native gap-shift bound of TRACE2284 at $m=1$ implies $H\ge |p_1|\sin(\pi/N)/(2\pi)$, where $p_s=\operatorname{Tr}U^s$. The actual one-step magnitude in TRACE2282 in fact has $\liminf|p_1|\ge1+(12297/250)\pi\tau$. Consequently
$$
\liminf N\Theta_N\ge\frac{1+(12297/250)\pi\tau}{\pi},\qquad
\liminf N^2\Delta_N\ge\frac{[1+(12297/250)\pi\tau]^2}{\pi^2}, \tag{3}
$$
the latter by the squared-HS companion. These lower bounds select actual finite-algebra contractions; they do not prove an order-one response or a positive limiting void.

## 2. Literal trace Hessian and diagonal transport separation

For the true family $U_N(t)=e^{iNtA_N}M_N$, define its normalized Hermitian left logarithmic velocity
$$
L_m(\tau)=(iNm)^{-1}(\partial_t U_N(t)^m)_{t=\tau}U_N^{-m}
         =\mathcal A_m A_N,\qquad A_0=\mathcal E_U A_N .
$$
Thus (2) bounds the normalized nuclear transverse derivative of the actual power relative to its exact spectral diagonal advection: $\|L_m-A_0\|_{1,N}\le\|A_N\|_{\rm op}\Theta_m$.

Write $\operatorname{tr}_N=N^{-1}\operatorname{Tr}$. Differentiating the true finite matrix product and applying only cyclicity of trace gives
$$
-\frac{p_m''(\tau)}{N^3m^2}=\operatorname{tr}_N(A_N L_m U_N^m),\qquad
\left|\frac{p_m''(\tau)}{N^3m^2}+
           \operatorname{tr}_N(A_0^2 U_N^m)\right|
 \le\|A_N\|_{\rm op}^2\Theta_m.                               \tag{4}
$$
The equality uses $p_m'=iNm\operatorname{Tr}(A_N U_N^m)$; the diagonal term follows from the trace-preserving conditional expectation. The inequality is normalized nuclear duality. For normalized scalar trace $t_m=p_m/N$, it also yields
$$
\begin{split}
\frac{(|t_m|^2)''}{2N^2m^2}
 &=|\operatorname{tr}_N(A_0 U_N^m)|^2
       -\Re\{\overline{t_m}\operatorname{tr}_N(A_0^2 U_N^m)\}
       +\varepsilon_m,\\
|\varepsilon_m|&\le |t_m|\|A_N\|_{\rm op}^2\Theta_m .
\end{split}                                                     \tag{5}
$$
All derivatives are at the literal pin, with the original generator in every chronological word. Equations (2), (4) and (5) provide a signed Hessian test of the void, with actual nuclear error $O(H\log(2e/H)+|j|/(qN))$ in the integer-carrier corridor.

TRACE2282, its actual insertion bound, gives $|\operatorname{Tr}(A_N U_N)|\ge1/2$ for large $N$ uniformly along its literal parameter path. At the endpoint this implies $\|A_0\|_{1,N}\ge1/(2N)$. In fact that theorem's intrinsic unfolded rotation-quotient speed is exactly $N^2/(2\pi)$ times the minimum mean absolute deviation of the diagonal $A_0$ eigenvalues from a common scalar. The path lower is therefore **purely diagonal**. At a single coupling, $\|L_m\|_{1,N}\ge\|\mathcal E_U L_m\|_{1,N}=\|A_0\|_{1,N}$, so even a total power velocity of order at least $m/2$ in normalized nuclear norm could be supplied entirely by the diagonal. This path-length theorem alone cannot force a positive transverse Hessian defect: the needed new estimate is a lower bound for the residual in (4) or (5), not the total derivative.

## 3. Actual adjacent carrier lower and its exact limitation

There is a separate unconditional local-in-clock lower for the true generator. Set $A^\perp=A_N-A_0$ and $L_m^\perp=L_m-A_0=\mathcal A_m A^\perp$. The literal checkerboard generator has ordinary $q$-Fourier coefficients $9/20$ at the labels $\pm7$ with $p$-frequency zero, directly from $\cos(14\pi q)+r(q)/10+r(q)\sin(2\pi q)/100$; the last term's contributions cancel there because the $r$-coefficients at $6,8$ are equal. The remaining $p$-dependent terms have nonzero $p$-frequency and no alias for large $N$. Exact Weyl Parseval gives $\|A_N\|_{2,N}^2\ge81/200$. The actual TRACE1506 uniform logarithmic physical-Weyl diagonal bound, applied to this fixed finite nonzero Fourier sum, gives $\|A_0\|_{2,N}^2=O(1/\log N)$. Therefore
$$
\|A^\perp\|_{2,N}^2\ge81/200-o(1).
$$
The exact chronological relation $(m+1)L_{m+1}^\perp-m L_m^\perp=Q^m A^\perp$ and the Hilbert-space parallelogram identity give, for every $m\ge1$,
$$
 m^2\|L_m^\perp\|_{2,N}^2+(m+1)^2\|L_{m+1}^\perp\|_{2,N}^2
       \ge\tfrac12\|A^\perp\|_{2,N}^2.                         \tag{6}
$$
In particular at every $m=qN$ (fixed or growing $q$), at least one of the true normalized squared transverse velocities at $qN$ and $qN+1$ is at least $(81/800-o(1))/(qN)^2$. The same adjacent relation and normalized nuclear triangle inequality give $\max(\|L_m^\perp\|_{1,N},\|L_{m+1}^\perp\|_{1,N})\ge\|A^\perp\|_{1,N}/(2m+1)$, and $\|A^\perp\|_{1,N}\ge\|A^\perp\|_{2,N}^2/(2\|A_N\|_{\rm op})$ is bounded below. These are actual finite-power lower responses with no interpolation in coupling.

They do not single out the exact integer carrier: algebraically the complete adjacent defect can reside in the $+1$ clock, and the bound is on the same polynomial scale as the jitter term of the carrier response upper bound. TRACE632 pressure-prefix controls a positive scalar clock average, not the actual angularly selected matrix-element response in (4); TRACE1254 all-Bloch marked Gram is averaged over exponentially many twists. Neither establishes the missing order-one lower in (2), an order-one transverse velocity at an exact carrier, or a nonvanishing signed Hessian defect. No such lower, strictly positive limiting void, canonical plateau, or Sine law is asserted.
