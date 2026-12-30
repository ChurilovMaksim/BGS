# Signed cumulative rectangle criterion at the native lower character channel

Use the exact lower rational-character expansion for any finite deterministic unitary $U_N$, in particular the literal fixed map. Let $P=2N,\ H=N-2$, with $N\ge2$, and set
$$
B(i,j)=\sum_{p=1}^i\sum_{L=0}^j c_{p,L}(U_N),\quad
a_{p,L}=w(p/N)-w((p+N-1-L)/N).
$$
Here $c_{p,L}$ is the true signed mixed-hook character shell established in the exact lower-channel theorem. Extend $B$ by zero at $i=0$ or $j=-1$; extend $a$ by zero at $p=P+1$ or $L=H+1$. These rectangular boundaries are algebraic conventions, not physical cutoffs. The complete canonical signed deviation is
$$
D_N=N^{-2}\sum_{p=1}^P\sum_{L=0}^H a_{p,L}c_{p,L}.
$$
Indeed $p>P$ makes both canonical weights zero.

## Deterministic bound

Twice telescoping the exact difference $c_{p,L}=B(p,L)-B(p-1,L)-B(p,L-1)+B(p-1,L-1)$ gives
$$
N^2 D_N=\sum_{p=1}^P\sum_{L=0}^H B(p,L)
 [a_{p,L}-a_{p+1,L}-a_{p,L+1}+a_{p+1,L+1}].
$$
The complete absolute mixed difference sum is bounded by an absolute constant uniformly in $N$. To see this, write $h=1/N,\ t=(p+N-1-L)/N$. At interior indices $p<P,L<H$ the bracket equals $w(t+h)+w(t-h)-2w(t)$, as the first term $w(p/N)$ cancels. The tent-square $w$ is absolutely continuous, with $\|w'\|_\infty\le128$ and derivative of total variation $512$ (take the piecewise derivative, zero outside the support; its values at the finitely many corners are irrelevant). For each fixed $L$, the points $t$ are integer grid points:
$$
\begin{aligned}
\sum_{p=1}^{P-1}|w(t+h)+w(t-h)-2w(t)|
&\le\int_0^h\sum_{k\in\mathbb Z}|w'(kh+s)-w'((k-1)h+s)|\,ds\\
&\le512h.
\end{aligned}
$$
There are $H<N$ interior rows. On the right edge $p=P$, $a=0$ everywhere since $p/N=2$, so the bracket is zero. On the top edge $L=H$ the bracket is $a_{p,H}-a_{p+1,H}$, of absolute value at most $256h$ by Lipschitz continuity; summing at most $2N$ terms costs at most 512. Thus, for the complete signed sum,
$$
|D_N|\le 1024 N^{-2}\max_{1\le i\le2N,0\le j\le N-2}|B(i,j)|.                 \tag{1}
$$
In particular a genuinely sufficient deterministic target is uniform signed rectangle cancellation $\max|B|=o(N^2)$. This loses no physical degrees of freedom and asks for no independent control of each shell. It is not asserted necessary.

## Haar reference diagnostic (not a fixed-map estimate)

For the reference Haar law, shell coefficients are orthogonal with $\mathbb E|c_{p,L}|^2=n_{p,L}$, the number of admissible mixed-hook pairs; distinct shells have distinct irreducible highest weights. Consequently the sum of variances on this rectangle is at most $4N^3$ (there are at most $2N^2$ sites, each with at most $2N$ hooks).

Embed the array with zero padding in a rectangle of dyadic side lengths $M_1,M_2$, the smallest powers of two at least $2N,N-1$ respectively. Put $h_i=1+\log_2 M_i$. A dyadic interval of length $2^a$ consists of consecutive grid indices from $k2^a+1$ to $(k+1)2^a$. Each prefix interval can be partitioned into at most $h_i$ such intervals by the binary expansion of its length. Every prefix rectangle therefore splits into at most $h_1h_2$ disjoint dyadic rectangles. For every realized unitary, Cauchy--Schwarz gives
$$
\max |B|^2\le h_1h_2\sum_{R\text{ dyadic rectangle}}\left|\sum_{(p,L)\in R} c_{p,L}\right|^2.
$$
Each index belongs to exactly $h_1h_2$ rectangles, one per pair of side-length levels. Taking Haar expectation and using orthogonality inside each block yields
$$
\mathbb E\max |B|^2 \le (h_1h_2)^2\sum_{p,L}n_{p,L}
=O(N^3\log^4 N).
$$
The criterion's normalized maximum tends to zero in reference Haar $L^2$, unlike an unweighted coefficient HS $o(N)$ requirement in reference $L^2$. This is only a scale check, not a random replacement, quenched Haar estimate, or proof of native cancellation. The actual deterministic signed rectangle estimate in (1) remains open, as does the full canonical and BGS conclusion.
