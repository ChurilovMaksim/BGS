# Actual polynomial-clock diagonal transport under arbitrary bounded clock weights: a simultaneous two-sided operator bulk

## Setup and result

Keep the original literal fixed map $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, on $N=41^n$, with any orthonormal eigenbasis $(e_i)$ of its actual Hermitian generator $A_N$. On the Hilbert space of matrices with unnormalized Hilbert--Schmidt inner product let $T(X)=U_N X U_N^*$ and let $J:\mathbb C^N\longrightarrow\mathrm{HS}_N$ send the coordinate vector $e_i^{\rm std}$ to $|e_i\rangle\langle e_i|$. Thus $J$ is isometric and
\[
 P(t)=J^*T^tJ,\qquad P(t)_{ij}=|\langle e_i,U_N^te_j\rangle|^2.
\]
All times are true powers; in particular this is not $P(1)^t$. TRACE1380 gives the bounded logarithmic positive return prefix $\sum_{t=1}^L a_t\le C_0$, $a_t=N^{-1}\operatorname{Tr}P(t)$, $L\asymp\log N$. Other dimensions are covered only conditionally on that prefix. The following theorem extends to any isometry $J$ into a finite-dimensional unitary space, provided the normalized compression trace has nonnegative Fourier coefficients and the same prefix; the actual one-body diagonal setting satisfies this.

Fix degree bound $D\ge1$, coefficient exponent $0\le\beta<1$, and $\kappa=(1-\beta)/(8(C_D+1))$, where $C_D$ is the constant in Green--Tao Lemma 4.4 (see the joint polynomial-clock source, exact SHA256 7c0f0ee1fdfee4a31f8549e0ce08dcc017e79723ccc093810daf0eff71176e61). Allow a collection of at most $L^{\kappa/4}$ schedules indexed by $b$; for each one independently choose any contiguous integer window $I_b$ of length $B_b\ge L$, any nonconstant integer polynomial $p_b$ with degree $r_b\le D$ and $0<|\operatorname{lc}p_b|\le C L^{\beta+\kappa/4}$, and **any complex clock weights $w_b(d)$ with $|w_b(d)|\le1$**, without a polynomial, continuity, randomness, or independence condition. They may depend on the actual operator and chosen clock list. Define exact compressed transport matrices
\[
 K_b=\frac1{B_b}\sum_{d\in I_b}w_b(d)P(p_b(d)),\qquad e(x)=e^{2\pi i x}.
\]
There is a single subspace $E\subset\mathbb C^N$ of codimension $O(N L^{-\kappa/2})$ with orthogonal projector $\Pi_E$, such that for every complex choice of coefficients $z_b$ (even selected after the matrices are observed),
\[
 \left\|\sum_b z_bK_b\Pi_E\right\|,\quad
 \left\|\sum_b z_b\Pi_E K_b\right\|
 \le L^{-\kappa/2}\left(\sum_b|z_b|^2\right)^{1/2}.                 \tag{1}
\]
The matrix operator norm is the ordinary $\ell^2$ norm. For each schedule separately, uniformly even over arbitrary later blocks and all bounded clock weights, we prove the normalized stronger Hilbert--Schmidt estimate
\[
 N^{-1}\|K_b\|_{\rm HS}^2=O(L^{-2\kappa}),\qquad
 N^{-1}|\operatorname{Tr} K_b|=O(L^{-\kappa}).                    \tag{2}
\]
Thus arbitrary polynomial clocks and complex-weighted transports have a common asymptotically full-dimensional operator bulk on both sides, with true fixed $U_N$. It is a subspace of coherent **diagonal observable coefficients**; it need not be a positive coordinate subset, an eigenvector law, or a gap at every clock. The scalar invariant diagonal is not claimed to disappear in the full operator. A common subspace for the entire uncountable coefficient family is not asserted: the common subspace is built for the finite selected collection.

## Proof

The normalized spectral measure $\mu$ of $T$ in the projector $JJ^*$ is characterized by $\int e(t\theta)d\mu(\theta)=a_t$. Explicitly it is the average of row spectral autocorrelations $N^{-1}\sum_i\sigma_i*\check\sigma_i$, where $\sigma_i$ is the eigenphase law seen by $e_i$. It is positive and has total mass one. The short prefix and nonnegative Fourier coefficients imply the uniform arc cap $\mu(J')\le C_1(|J'|+1/L)$ from the exact Fejér lower envelope (proved in the separate polynomial-clock theorem). Notice that the spectral measure here is of the adjoint acting on the genuine diagonal projection; it is not the independent-coordinate spectral law of a changed unitary.

For one schedule put $S_w(\theta)=B^{-1}\sum_{d\in I}w(d)e(p(d)\theta)$ and $S_1$ for unit weights. The exact positivity of all $a_t$ yields the crucial uniform domination, not a weighted Weyl estimate:
\[
 \int|S_w|^2d\mu=B^{-2}\sum_{d,e\in I}w(d)\overline{w(e)}a_{p(d)-p(e)}
 \le B^{-2}\sum_{d,e\in I}a_{p(d)-p(e)}=\int|S_1|^2d\mu.
\]
The sum on the left is real and nonnegative; taking absolute values termwise gives the inequality since every $a_t\ge0$ and $|w|\le1$. This works for arbitrary weights selected from the physical operator and requires no regularity or independent phases. Hence it suffices to estimate the unweighted exponential sum. Apply the exact one-parameter Green--Tao inverse Weyl bound for $p(d)\theta$ with $A=\operatorname{lc}p\ne0$. At every $\theta$ with $|S_1|\ge\delta$ we have $\|kA\theta\|_{\mathbb R/\mathbb Z}\le Q/B^r$ for some $1\le k\le Q$, $Q=\lceil C_D\delta^{-C_D}\rceil$ (at $\theta=0$ the relation is immediate). Translation of the start of $I$ does not change $A$. The $k$-set is at most $k|A|$ arcs of length $2Q/(k|A|B^r)$, so the cap applies. Therefore uniformly for all weights,
\[
 \int|S_w|^2d\mu\le\int|S_1|^2d\mu\le\delta^2+C_2 Q^2(B^{-r}+|A|/L).                 \tag{3}
\]
With $\delta=L^{-\kappa}$ and the stated coefficient threshold the last term is $O(L^{-2\kappa})$: indeed $-1+\beta+(2C_D+1/4)\kappa\le-2\kappa$, and $-1+2C_D\kappa\le-2\kappa$. For large $L$, $Q/B^r<1/2$. Thus arbitrary phase demodulation follows without ever applying Weyl to the modulated polynomial or imposing any smoothness on the weights. The only external number-theoretic result is the already reviewed Lemma 4.4, not a multiparameter Weyl theorem.

By unitary spectral calculus, $K=J^*S_w(T)J$. The isometry gives the precise inequality
\[
 \|K\|_{\rm HS}^2\le\|S_w(T)J\|_{\rm HS}^2
 =\operatorname{Tr}(J^*|S_w(T)|^2J)=N\int|S_w|^2d\mu.
\]
The normalized trace inequality follows from HS Cauchy against the identity. This proves (2). For the selected collection let $G=\sum_b(K_b^*K_b+K_bK_b^*)\ge0$. Then $\operatorname{Tr}G=O(N L^{-7\kappa/4})$. Cut its spectral subspace at eigenvalue $L^{-\kappa}$: define $E=1_{[0,L^{-\kappa}]}(G)\mathbb C^N$. Its codimension is bounded by $L^\kappa\operatorname{Tr}G=O(N L^{-3\kappa/4})$, stronger than the claimed bound. On every $v\in E$,
\[
 \sum_b\|K_bv\|^2+\sum_b\|K_b^*v\|^2\le L^{-\kappa}\|v\|^2.
\]
Apply vector Cauchy over $b$ to $\sum z_bK_bv$ and its adjoint on $E$; this proves (1), including simultaneous adaptive coefficient selection. The result is a common two-sided cutoff, not separate unrelated input/output exceptional sets. No averaging of the physical map itself is performed: only deterministic lists of genuine clock powers are combined mathematically.

## Dimension-free noncommutative auxiliary controls

In fact for each schedule allow an arbitrary common Hilbert space $\mathcal H$ and replace the scalar weights by arbitrary contractions $W(d)$ on $\mathcal H$, with no commutation, dimensional bound or regularity. Put $\mathcal K=B^{-1}\sum_{d\in I}P(p(d))\otimes W(d)$. Then, with the system partial trace over the $N$ observation coordinates, the following operator inequalities hold on the entire auxiliary space:
\[
 N^{-1}\operatorname{Tr}_{\mathbb C^N}(\mathcal K^*\mathcal K),\quad
 N^{-1}\operatorname{Tr}_{\mathbb C^N}(\mathcal K\mathcal K^*)
 \preceq C L^{-2\kappa}I_{\mathcal H}.                              \tag{4}
\]
Indeed let $\mathcal S=B^{-1}\sum T^{p(d)}\otimes W(d)$ and $V=J\otimes I$. Since $VV^*$ is an orthogonal projector, $\mathcal K^*\mathcal K\preceq V^*\mathcal S^*\mathcal S V$; partial trace is positive. Its normalized right side is exactly
\[
 B^{-2}\sum_{d,e}a_{p(e)-p(d)}W(d)^*W(e)\preceq
 B^{-2}\sum_{d,e}a_{p(e)-p(d)}I_{\mathcal H}.
\]
The last inequality follows by testing on each vector $v$: the left quadratic form is real, and $|\langle W(d)v,W(e)v\rangle|\le\|v\|^2$; all scalar coefficients are nonnegative. The scalar sum equals $\int|S_1|^2d\mu$, already bounded in (3). Apply the same proof to $\mathcal K^*$ for the other side. There is no assumption of a product input vector in the original operator inequality. For finite auxiliary dimension $R$, tracing (4) gives an HS estimate with $NR$ in place of $N$. The same simultaneous two-sided cutoff argument supplies a subspace of $\mathbb C^N\otimes\mathcal H$ of codimension $O(NR L^{-\kappa/2})$, with bound (1) on its entire superposition space for any selected finite list of such controls. No tensor-factor form of this subspace is guaranteed. Indeed in the cyclic-shift comparator below, choose a single diagonal auxiliary control $W(d)$ with orthonormal auxiliary labels $u_j$ and eigenvalues $e(-jp(d)/N)$. Then $\mathcal K^*(v_j\otimes u_j)=\mathcal K(v_j\otimes u_j)=v_j\otimes u_j$ for every $j$; imposing the right bound on a tensor-factor space $E_{\rm sys}\otimes\mathcal H$ would force $\|\Pi_{E_{\rm sys}}v_j\|\le\epsilon$ for every $j$, contradicting $\dim E_{\rm sys}/N\to1$ and $\epsilon\to0$. This distinguishes the dimension-free partial-trace statement from a universal system-only operator gap.

## Sharp scope safeguards

If $w\equiv1$, each $P(t)$ and its normalized clock average preserve the constant vector exactly. Thus no full-space operator-norm conclusion can be inferred from the HS estimate alone, even though the exceptional fraction of dimensions vanishes. The abstract comparator of the joint polynomial theorem (simple spectrum near an $O(L)$-root comb, flat Fourier observation basis) shows that the coefficient regime cannot be removed: polynomial dates $p(d)=Q_0d^r$ with $Q_0>L$ then make $P(p(d))$ nearly identity over a finite physical-size window. For negative example without simplicity one may use the exact comb, in which $U^{p(d)}=I$ and $P(p(d))=I$ identically, while the length-$L$ diagonal return prefix is zero up to the rounding error when the multiplicities are nearly equal. Our conditional theorem excludes it by the leading coefficient bound. There is also a sharp obstruction to a single good subspace for the entire weight family, even using polynomial unit-modulus weights. In the nonnative cyclic shift $U$ on $\mathbb C^N$ with the standard observation basis, $P(t)$ is the cyclic shift by $t$ and $a_t=0$ for $1\le t\le L<N$. Choose its Fourier eigenvectors $v_j$ with $P(t)v_j=e(jt/N)v_j$. For any nonconstant schedule and each $j$ choose $w_j(d)=e(-jp(d)/N)$, obtaining $K_jv_j=v_j$ and also $K_j^*v_j=v_j$. For any common subspace $E$, $\|K_j\Pi_E\|\ge\|\Pi_E v_j\|$, whose squared values sum over all $j$ to $\dim E$. Thus an asymptotically full-dimensional common $E$ cannot satisfy a vanishing bound for the unrestricted collection, even though each individual matrix has the stated small normalized HS bulk. For any $m$ distinct choices with individual bound $\epsilon$, Bessel on the removed subspace gives $\operatorname{codim}E\ge m(1-\epsilon^2)$. This establishes the need for a list-size limitation. The bounded weights need not be polynomial; positivity supplies the integrated domination even when individual weighted exponential sums have no Weyl bound. Without nonnegative autocorrelation coefficients this direct domination is not justified. None of these bulk statements evaluates the unweighted deterministic Heisenberg scalar energy or its signed $-4/3$ remainder, and the original fixed BGS claim remains open.
