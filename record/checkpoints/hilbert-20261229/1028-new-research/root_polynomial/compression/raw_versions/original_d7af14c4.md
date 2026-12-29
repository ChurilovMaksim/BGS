# Actual polynomial-clock diagonal transport under arbitrary polynomial demodulation: a simultaneous two-sided operator bulk

## Setup and result

Keep the original literal fixed map $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, on $N=41^n$, with any orthonormal eigenbasis $(e_i)$ of its actual Hermitian generator $A_N$. On the Hilbert space of matrices with unnormalized Hilbert--Schmidt inner product let $T(X)=U_N X U_N^*$ and let $J:\mathbb C^N\longrightarrow\mathrm{HS}_N$ send the coordinate vector $e_i^{\rm std}$ to $|e_i\rangle\langle e_i|$. Thus $J$ is isometric and
\[
 P(t)=J^*T^tJ,\qquad P(t)_{ij}=|\langle e_i,U_N^te_j\rangle|^2.
\]
All times are true powers; in particular this is not $P(1)^t$. TRACE1380 gives the bounded logarithmic positive return prefix $\sum_{t=1}^L a_t\le C_0$, $a_t=N^{-1}\operatorname{Tr}P(t)$, $L\asymp\log N$. Other dimensions are covered only conditionally on that prefix. The following theorem extends to any isometry $J$ into a finite-dimensional unitary space, provided the normalized compression trace has nonnegative Fourier coefficients and the same prefix; the actual one-body diagonal setting satisfies this.

Fix degree bound $D\ge1$, coefficient exponent $0\le\beta<1$, and $\kappa=(1-\beta)/(8(C_D+1))$, where $C_D$ is the constant in Green--Tao Lemma 4.4 (see the joint polynomial-clock source, exact SHA256 7c0f0ee1fdfee4a31f8549e0ce08dcc017e79723ccc093810daf0eff71176e61). Allow a collection of at most $L^{\kappa/4}$ schedules indexed by $b$; for each one independently choose any contiguous integer window $I_b$ of length $B_b\ge L$, any nonconstant integer polynomial $p_b$ with degree $r_b\le D$ and $0<|\operatorname{lc}p_b|\le C L^{\beta+\kappa/4}$, and **any real demodulating polynomial $q_b$ of degree at most $r_b$**, with no bounds on its coefficients. Define exact compressed transport matrices
\[
 K_b=\frac1{B_b}\sum_{d\in I_b}e(q_b(d))P(p_b(d)),\qquad e(x)=e^{2\pi i x}.
\]
There is a single subspace $E\subset\mathbb C^N$ of codimension $O(N L^{-\kappa/2})$ with orthogonal projector $\Pi_E$, such that for every complex choice of coefficients $z_b$ (even selected after the matrices are observed),
\[
 \left\|\sum_b z_bK_b\Pi_E\right\|,\quad
 \left\|\sum_b z_b\Pi_E K_b\right\|
 \le L^{-\kappa/2}\left(\sum_b|z_b|^2\right)^{1/2}.                 \tag{1}
\]
The matrix operator norm is the ordinary $\ell^2$ norm. For each schedule separately, uniformly even over arbitrary later blocks and real polynomial demodulation, we prove the normalized stronger Hilbert--Schmidt estimate
\[
 N^{-1}\|K_b\|_{\rm HS}^2=O(L^{-2\kappa}),\qquad
 N^{-1}|\operatorname{Tr} K_b|=O(L^{-\kappa}).                    \tag{2}
\]
Thus arbitrary polynomial clocks and demodulated transports have a common asymptotically full-dimensional operator bulk on both sides, with true fixed $U_N$. It is a subspace of coherent **diagonal observable coefficients**; it need not be a positive coordinate subset, an eigenvector law, or a gap at every clock. The scalar invariant diagonal is not claimed to disappear in the full operator. A uniform family of ALL demodulations with a single good subspace is not asserted: the common subspace is built for the finite selected collection.

## Proof

The normalized spectral measure $\mu$ of $T$ in the projector $JJ^*$ is characterized by $\int e(t\theta)d\mu(\theta)=a_t$. Explicitly it is the average of row spectral autocorrelations $N^{-1}\sum_i\sigma_i*\check\sigma_i$, where $\sigma_i$ is the eigenphase law seen by $e_i$. It is positive and has total mass one. The short prefix and nonnegative Fourier coefficients imply the uniform arc cap $\mu(J')\le C_1(|J'|+1/L)$ from the exact Fejér lower envelope (proved in the separate polynomial-clock theorem). Notice that the spectral measure here is of the adjoint acting on the genuine diagonal projection; it is not the independent-coordinate spectral law of a changed unitary.

For one schedule put $S(\theta)=B^{-1}\sum_{d\in I}e(p(d)\theta+q(d))$. Use the exact one-parameter Green--Tao inverse Weyl bound for the real polynomial inside this exponential. Denote $A=\operatorname{lc}p\ne0$, and $c$ the coefficient of degree $r=\deg p$ of $q$ (zero if absent). At all $\theta$ outside the single possible leading cancellation $A\theta+c=0$ on a real lift, a large exponential average $|S|\ge\delta$ puts $\theta$ in an arc union $\|k(A\theta+c)\|_{\mathbb R/\mathbb Z}\le Q/B^r$ for some $1\le k\le Q$, $Q=\lceil C_D\delta^{-C_D}\rceil$. At the point of degree cancellation this relation holds with $k=1$ anyway. Translation of the start of $I$ does not change $A\theta+c$. The $k$-set is at most $k|A|$ arcs of length $2Q/(k|A|B^r)$, now shifted by $c$, so the cap applies without any dependence on $c$ or on lower coefficients. Therefore
\[
 \int|S|^2d\mu\le\delta^2+C_2 Q^2(B^{-r}+|A|/L).                 \tag{3}
\]
With $\delta=L^{-\kappa}$ and the stated coefficient threshold the last term is $O(L^{-2\kappa})$: indeed $-1+\beta+(2C_D+1/4)\kappa\le-2\kappa$, and $-1+2C_D\kappa\le-2\kappa$. For large $L$, $Q/B^r<1/2$. This reasoning also covers arbitrary real coefficients in the phase shift in the linear schedule, since the exceptional rational arcs merely translate. The only external number-theoretic result is the already reviewed Lemma 4.4, not a multiparameter Weyl theorem.

By unitary spectral calculus, $K=J^*S(T)J$. The isometry gives the precise inequality
\[
 \|K\|_{\rm HS}^2\le\|S(T)J\|_{\rm HS}^2
 =\operatorname{Tr}(J^*|S(T)|^2J)=N\int|S|^2d\mu.
\]
The normalized trace inequality follows from HS Cauchy against the identity. This proves (2). For the selected collection let $G=\sum_b(K_b^*K_b+K_bK_b^*)\ge0$. Then $\operatorname{Tr}G=O(N L^{-7\kappa/4})$. Cut its spectral subspace at eigenvalue $L^{-\kappa}$: define $E=1_{[0,L^{-\kappa}]}(G)\mathbb C^N$. Its codimension is bounded by $L^\kappa\operatorname{Tr}G=O(N L^{-3\kappa/4})$, stronger than the claimed bound. On every $v\in E$,
\[
 \sum_b\|K_bv\|^2+\sum_b\|K_b^*v\|^2\le L^{-\kappa}\|v\|^2.
\]
Apply vector Cauchy over $b$ to $\sum z_bK_bv$ and its adjoint on $E$; this proves (1), including simultaneous adaptive coefficient selection. The result is a common two-sided cutoff, not separate unrelated input/output exceptional sets. No averaging of the physical map itself is performed: only deterministic lists of genuine clock powers are combined mathematically.

## Sharp scope safeguards

If $q=0$, each $P(t)$ and its normalized clock average preserve the constant vector exactly. Thus no full-space centered assertion can be inferred from the HS estimate alone, even though the exceptional fraction of dimensions vanishes. The abstract comparator of the joint polynomial theorem (simple spectrum near an $O(L)$-root comb, flat Fourier observation basis) shows that the coefficient regime cannot be removed: polynomial dates $p(d)=Q_0d^r$ with $Q_0>L$ then make $P(p(d))$ nearly identity over a finite physical-size window. For negative example without simplicity one may use the exact comb, in which $U^{p(d)}=I$ and $P(p(d))=I$ identically, while the length-$L$ diagonal return prefix is zero up to the rounding error when the multiplicities are nearly equal. Our conditional theorem excludes it by the leading coefficient bound. Demodulation is polynomial in the same one variable, not an arbitrary sequence of phases; arbitrary phases could cancel each exponential separately and destroy the Weyl inverse argument. None of these bulk statements evaluates the unweighted deterministic Heisenberg scalar energy or its signed $-4/3$ remainder, and the original fixed BGS claim remains open.
