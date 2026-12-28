# A channel-level outcome-volume dispersion inequality and the full giant-outcome crossover

The following absolute obstruction does not require the torsion discriminator,
an ordered anchor pair, approximate commutation, or repair of a permutation.
It is an elementary theorem for any ensemble with a one-copy traceless
Hilbert--Schmidt contraction. In the actual broad winding box it distinguishes
outcome laws that genuinely need the more delicate almost-equal-rank argument
from laws already forced to lose a fixed amount of two-way decoding accuracy.

Let $E_i,F_j$ be two arbitrary finite POVMs on $\mathbb C^N$. Ignore their zero
effects. Use normalized trace $\operatorname{tr}$, positive marginal masses
$r_i=\operatorname{tr}E_i$, $s_j=\operatorname{tr}F_j$, and joint table
$p_{ij}(W)=\operatorname{tr}(F_j W E_iW^*)$. Let $W$ have any fixed probability
law on unitaries; assume $\Phi X=\mathbb E WXW^*$ restricted to traceless
matrices has normalized HS norm as an operator at most $\rho<1$. Set
$$\mu=\tfrac12\sum_i r_i\delta_{r_i}+\tfrac12\sum_j s_j\delta_{s_j},\qquad
 D(u,v)=1-\frac{\min(u,v)}{\max(u,v)}.$$
Thus $\mu$ mixes the **size-biased outcome volumes**, not the uniformly
weighted list of rank values. Write $g(W)=\tfrac12\sum_{ij}p_{ij}
[(1-p_{ij}/r_i)+(1-p_{ij}/s_j)]$.

**General inequality.**
$$\boxed{\displaystyle
 \mathbb E g(W)\ \ge\ \frac{1-\rho}{2}
        \iint D(u,v)\,d\mu(u)d\mu(v).} \tag{1}$$
In particular there exists one attained value $v_*>0$ common as a reference
to both charts with
$$\mu\{u:\;u<v_*/(1+t)\text{ or }u>(1+t)v_*\}
      \le \frac{2(1+t)}{(1-\rho)t}\,\mathbb E g(W)\qquad(t>0).$$
The *same* $v_*$ works for all $t$, and each separate chart law satisfies
twice this bound. Hence in a hypothetical low-defect family, all but small
weighted mass of both measurements must lie in one common multiplicative
size shell. No bound on outcome count or minimal mass is needed.

**Proof.** For every nonnegative probability table and every cell,
$p_{ij}\le\min(r_i,s_j)$ implies
$$D(r_i,s_j)\le 1-p_{ij}/\max(r_i,s_j)
 \le (1-p_{ij}/r_i)+(1-p_{ij}/s_j).$$
It remains to compare the joint mass transport cost with its independent
mixture cost. On all distinct volume values $0<u_1<\dots<u_k$ choose correlated
random colors $B_a\in\{0,1\}$. Start with a fair color and at step $a\to a+1$
retain it with probability $u_a/u_{a+1}$, otherwise draw a fresh fair color,
using independent coins at every step. For any two endpoints the probability
of *no redraw* telescopes to $\min(u,v)/\max(u,v)$; conditional on at least
one redraw the last color is independent of the first and fair. Thus
$$\mathbb E_B |B(u)-B(v)|^2=D(u,v)/2.\tag{2}$$
This avoids all logarithmic binning losses and even the need for calculus.

For one fixed coloring write $x_i=B(r_i),y_j=B(s_j)$, $m_r=\sum r_i x_i$,
$m_s=\sum s_j y_j$. Define the effects $X=\sum x_iE_i$, $Y=\sum y_jF_j$,
which satisfy $0\le X,Y\le I$ since all coefficients are binary. Then
$\|X-m_r I\|_2^2\le m_r(1-m_r)=V_r$ and similarly for $V_s$.
Actual cross covariance of the two random colors under the mean joint table
is $\operatorname{tr}((Y-m_sI)\Phi(X-m_rI))\le\rho\sqrt{V_rV_s}$.
Consequently
$$\mathbb E_W\sum p_{ij}(x_i-y_j)^2
 \ge(1-\rho)(V_r+V_s)+(m_r-m_s)^2
 \ge(1-\rho)\iint (B(u)-B(v))^2\,d\mu(u)d\mu(v).$$
The second step uses $2\operatorname{Var}_{\mu}B
=V_r+V_s+(m_r-m_s)^2/2$. Integrate the finite coloring, apply (2) twice
and the pointwise Gini inequality to obtain (1). Choose $v_*$ with conditional
expected $D(u,v_*)$ no greater than the double average; outside the stated shell
$D(u,v_*)\ge t/(1+t)$, proving the tail assertion. The random colors are only
an auxiliary exact identity for a finite set and do not randomize the physical
operator or assume anything about quantum trajectories.

**Sharp-order rare tails without any balancing assumption.** Put
$a=1-\max_i r_i$, $b=1-\max_j s_j$. If $a,b\le1/8$, the giant outcomes of
both charts have sizes at least $7/8$, all other sizes at most $1/8$.
Under $\mu$ their total masses are $1-(a+b)/2$ and $(a+b)/2$.
Independent opposite-type draws cost at least $6/7$ in $D$, so
$$\mathbb E g(W)\ge\tfrac{3}{8}(1-\rho)(a+b).\tag{3}$$
This uses $2\mu(\text{tails})\mu(\text{giants})\ge7(a+b)/8$.
Conversely $g(W)\le2(a+b)$ **for every W**, since the single giant-giant
cell misses mass at most $a+b$ and each directional Gini loss on a partial
matching is at most twice its missing mass (or use $R-z^2/R\le2(R-z)$
on its selected row/column). This is an exact order-of-magnitude law
down to arbitrarily small scales even for highly singular tail POVMs.
For example charts with block ranks $(1,N-1)$ have the correct $N^{-1}$
scale; scalar effects allow tails far below $N^{-1}$.

**Application to the unchanged native ensemble.** For $N=41^n$, physical
$\tau=10^{-80}$, every twist, translated true winding box of radius
$\lfloor b_*N^{1+10^{-62}}\rfloor$, the all-base one-copy gap bounds
$\rho\le1/2$ at sufficiently large fixed box inflation. The input is
TRACE2122/2124 and the all-base proof in checkpoint
`14785b600c` stage24/coherent/
`native_connected_group_and_full_irreducible_normalizer_escape.md` §4
(SHA256 `12cfb51da1a34c1438bbe4af04f13c06b12dc183e523595adfb8d4c48e7df16d`).
It holds also at any sufficiently larger fixed inflation by that estimate.
Thus (1) is an absolute one-copy floor without a negative power of log.
Combining (3) and its converse with the separate genuine arbitrary-ragged
POVM floor (root source `e47738cc…`, ragged `be02e65e…`) at the *single
fixed* balanced margin $1/8$ gives, for its broader native square, the
unconditional bound
$$\mathbb E g(W_l)\ge c\min\{a+b,(\log N)^{-P}\}$$
uniformly in all POVM pairs and N, alongside the dispersion bound (1).
The same lower bounds hold for total optimal two-way decoder error (which
dominates $g$) and, multiplied by two, for summed conditional Shannon entropy.
The labelwise upper bound $2(a+b)$ concerns collision and, up to constants,
decoder error, not Shannon entropy of potentially huge alphabets.

**Negative controls.** Equal-volume projective charts give zero on the
right of (1); excluding their near-deterministic routing needs the independent
native ragged argument. If $\rho=1$, the identity operator with the identical
unequal-rank PVMs gives $g=0$ and positive dispersion, so the gap cannot be
dropped. No estimate here determines the two-copy channel, signed native
encounter amplitude or fixed-pin form-factor value. The proof uses familiar
one-copy maximal-correlation and elementary random-cut ideas; no priority
is claimed for Hilbert--Schmidt contraction or random-cut embeddings.
