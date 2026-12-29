# The true Heisenberg-stride clock: quantitative folded-spectrum discrepancy, near-full physical time register, and exact half-capacity

**Scope and input.** This is a statement about angles on the entire circle **after** applying the actual map to a high power, not about unfolded mean-spacing statistics of its unpowered spectrum. Write $V=U_N^d$, where $U_N=e^{iN\tau A_N}M_N$ has zero twist and the literal $\tau=10^{-80}$, $N=41^n$. Fix any orthonormal generator eigenbasis. Set $L=\lfloor a\log N\rfloor$ with the TRACE-1380 short-time constant, $q=\lfloor\sqrt{\log\log L}\rfloor$, and $H=\lfloor L^{1/2-5/q}\rfloor$ for large $N$. Strides $d$ range over any interval of $B\ge L$ consecutive integers, however late, including a Heisenberg band. Exceptions below are a fraction tending to zero uniformly over these intervals. The imported arithmetic input is the translated multiplicative sampling lemma, (4) of the native scalar-stride histogram note, derived there from the actual TRACE-1380 squared generator returns.

**Theorem.** For all but a vanishing fraction of these strides, the normalized actual spectral counting measure of $V$ has arc discrepancy at most $L^{-1/2+2/q}$. More precisely the mean, over strides and generator rows, of the maximal arc discrepancy of their individual true $V$-spectral probabilities is $O(L^{-1/2+1/(2q)+o(1/q)})$. For every tracially good stride the following hold for the *unchanged* propagator:

1. There is an isometry $J_0:\mathbb C^{\lfloor N/(H+1)\rfloor}\to\mathbb C^N$ for which the **entire** orbit synthesis $S_0:(x_t)_{t=0}^H\mapsto\sum_t V^t J_0x_t$ is $o(1)$ in operator norm from an isometry of that same domain. This rank is the largest compatible with an isometric orbit and the register covers $N-O(H)$ independent physical dimensions, with all singular values $1+o(1)$. This does **not** make its true columns exactly orthogonal.
2. There is another isometry $J_1:\mathbb C^{\lfloor N/(2H+1)\rfloor}\to\mathbb C^N$ for which $J_1^* V^h J_1=0$ **exactly** for every $1\le |h|\le H$, hence $(x_t)\mapsto\sum_t V^t J_1x_t$ is exactly isometric. Its rank is at least $(1/2-o(1))$ times the dimensional upper bound $N/(H+1)$; the factor is not claimed optimal. In disjoint spectral supports it has positive quadrature weights $(1+o(1))/(2H+1)$ uniformly. Neither of these two near-capacity physical encodings is asserted localized in a prescribed generator packet.

## 1. An actual weighted-return discrepancy estimate

Write $a_h=N^{-1}\sum_i|\langle e_i,U_N^he_i\rangle|^2$. The scalar-stride lemma gives, for $M\le L$, averaged over the prescribed interval $D$,
$$
 {1\over B}\sum_{d\in D}\sum_{k\le M}a_{kd}
      \le C M L^{-1+1/q+o(1/q)}.                                     \tag{1}
$$
Restrict to a dyadic block $M/2<k\le M$ (use a truncated last block), divide by $k$, and apply Cauchy over rows, strides and frequencies. The mean of $\sum_{M/2<k\le M}|\phi_i(kd)|/k$, $\phi_i(h)=\langle e_i,U_N^he_i\rangle$, is at most $C L^{-1/2+1/(2q)+o(1/q)}$, since there are at most $M$ terms, and $1/k\le 2/M$. There are $O(1+\log L)$ blocks, absorbed by the $o(1/q)$ exponent.

For completeness no discrepancy black box is needed. Let $n_0=\lfloor L/4\rfloor$ and choose $K=F_{n_0}^2/\int F_{n_0}^2$ for the normalized mean-one Fejér kernel. This is a positive probability kernel, has Fourier support inside $[-L,L]$, and satisfies $K(x)\le C L(1+L\operatorname{dist}(x,\mathbb Z))^{-4}$: the usual geometric-sum envelope and a central interval of width $c/L$ and height $cL$ for $F_{n_0}$ give this directly. Its mass outside radius $u=L^{-2/3}$ is $O((Lu)^{-3})=O(L^{-1})$. For a half-open arc $I$ and any row probability $\sigma$, its convolution with this kernel satisfies $(1-O(L^{-1}))\sigma(I)\le\int_{I^+}K*\sigma$, with $I^+$ the circular $u$-enlargement or the full circle. Each nonconstant Fourier coefficient of the indicator of $I^+$ has modulus at most $1/(\pi |k|)$. Applying this upper bound to $I$ and its complementary half-open arc gives
$$
  \sup_I |\sigma(I)-|I||\le C\left(L^{-2/3}+
                    \sum_{1\le k\le L}|\phi_i(kd)|/k\right).          \tag{2}
$$
Endpoint atoms, repeated eigenvalues and arcs crossing the angle origin cause no loss. The dyadic bound proves the stated mean. The tracial probability is the average of these row probabilities; convexity and Markov give the assertion for good strides, uniformly in the initial interval. This is an averaged statement about a fixed map, not an independence assumption on its spectrum.

## 2. Sorting and the true near-capacity time register

Fix a good stride and denote its tracial arc discrepancy by $D_*\le L^{-1/2+2/q}$. Sort the true eigenangles in turns $0\le \theta_0\le\cdots\le\theta_{N-1}<1$, with multiplicity and orthonormal eigenvectors $v_j$. The empirical cumulative probabilities immediately to the left and right of each value give $|\theta_j-j/N|\le D_*+1/N$ even at ties. For any positive integer $P\le2H+1$, put $r=\lfloor N/P\rfloor$. Choose disjoint spectral sets indexed by $0\le a<r$:
$$
 j_{a,b}=\lfloor bN/P\rfloor+a,\qquad
 y_{a,b}=b/P+a/N,\qquad 0\le b<P .
$$
Each segment between successive floors contains at least $r$ distinct indices. The angle of each selected vector differs from $y_{a,b}$ by at most $D_*+2/N=:\Delta$. Crucially, $H\Delta\log(2H)=o(1)$.

Use $P=H+1$. In the selected eigenbasis define a comparison unitary $V_0v_{j_{a,b}}=e^{2\pi i y_{a,b}}v_{j_{a,b}}$, leaving the unused eigenvectors unchanged. The physical unitary stays $V$; the comparison is used only in an error estimate. Let $J_0 e_a=P^{-1/2}\sum_b v_{j_{a,b}}$. The corresponding synthesis $T_0(x_t)=\sum_t V_0^tJ_0x_t$ is exactly isometric by the root sum on each row. Write $V=e^{iA}V_0$ with $A$ selfadjoint, diagonal in that same basis, $\|A\|\le2\pi\Delta$. The exponential series and the isometry of $T_0$ give the sharp dimension-free comparison
$$
 \left\|\sum_{t=0}^H (V^t-V_0^t)J_0x_t\right\|
 \le \sum_{u\ge1}{\|A\|^u\over u!}
           \left\|\sum_t (it)^u V_0^tJ_0x_t\right\|
 \le (e^{2\pi H\Delta}-1)\|(x_t)\|_{\ell^2}.
$$
An extra square-root-of-height factor from a per-column union bound would unnecessarily destroy the scale. This proves part 1.

## 3. Exact positive quadrature on the native jittered nodes

Now take $P=2H+1$. On each disjoint row with shift $a/N$, write $y_b=y_{a,b},\;x_b=\theta_{j_{a,b}}$ and use the cardinal trigonometric polynomials
$$
 L_l(x)=P^{-1}\sum_{h=-H}^H e^{2\pi i h(x-y_l)},\qquad C_{lb}=L_l(x_b).
$$
They are real and $L_l(y_b)=1_{l=b}$; they form a basis for degree-$H$ trigonometric polynomials, with Haar integrals $1/P$. If $l\ne b$, let $m=\operatorname{dist}(b-l,P\mathbb Z)\ge1$. For $P\Delta<1/2$, the Dirichlet formula bounds the numerator of $L_l(x_b)$ by $\pi P\Delta$ and its denominator $P|\sin\pi(x_b-y_l)|$ below by $c m$: circular distance differs by at most $\Delta$ from $m/P$. On the diagonal, the finite sum gives $|L_b(x_b)-1|\le 2\pi H\Delta$. Consequently
$$
 \|C-I\|_{\ell^\infty\to\ell^\infty}\le C_0P\Delta(1+\log P)=o(1).
$$
The real solution $w=C^{-1}(\mathbf1/P)$ satisfies $\|Pw-\mathbf1\|_\infty=o(1)$. In particular all weights are positive. Exactness for every $L_l$ proves exactness for every degree-$H$ trigonometric polynomial, including the constant one. Set $J_1 e_a=\sum_b\sqrt{w_b}v_{j_{a,b}}$ with that row's own weights. Distinct rows have disjoint eigenvectors; within each row the first $H$ nonconstant moments vanish exactly and the norm is one. This proves part 2 without a change of actual eigenphases. It does not assert that a whole near-maximal register in part 1 is exactly correctable.

Earlier exact zero-twist charge-wandering codes and time–frequency towers at consecutive short times give different local and band-conditioned statements. Here the fractional and almost-full capacities refer to genuine multiples of individual Heisenberg or arbitrarily late strides on the individual physical one-body system, derived from the native arithmetic averaging and the actual sorted eigenangles. None of these global folded estimates implies order-one microscopic tightness at the physical pin, the signed $-4/3$, or a Sine-two local limit.
