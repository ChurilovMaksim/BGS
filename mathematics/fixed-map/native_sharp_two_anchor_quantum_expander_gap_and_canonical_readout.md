# Sharp native one-copy quantum expander gap and short-word canonical readout

**Registry:** BGS-TRACE-1316.

## Sharp logarithmic mixing of a two-anchor conjugation channel

Let $Q=\operatorname{Ad}U_N$ act on $\mathcal H_N=\operatorname{End}(\mathbb C^N)$, with inner product $\langle X,Y\rangle=\operatorname{tr}_N(X^*Y)$. The fixed holonomy operators $$V_1=W_{(7,0)}(0),\qquad V_2=W_{(0,1)}(0),\qquad
 R_i=\operatorname{Ad}V_i$$ are evaluated in the distinguished zero-twist fibre. Write $P_{\rm sc}X=\operatorname{tr}_N(X)I$ for the orthogonal scalar projection.

::: theorem
[]{#thm:native-sharp-two-anchor-expander label="thm:native-sharp-two-anchor-expander"} For the literal fixed map, there are constants $c,C>0$, independent of $N=41^n$ and $\zeta\in\mathbb S^1$, such that $$\frac{c}{\log N}
 \le
 \inf_{\substack{\operatorname{tr}_N X=0\\\|X\|_{2,N}=1}}
 \left(\|(Q-\zeta I)X\|_{2,N}+
 \sum_{i=1}^2\|(R_i-I)X\|_{2,N}\right)
 \le \frac{C}{\log N}.
 \tag{1}$$ The self-adjoint lazy channel $$\mathcal M_N=\tfrac12 I_{\mathcal H_N}
  +\tfrac1{12}(Q+Q^*+R_1+R_1^*+R_2+R_2^*)$$ has eigenspace $\mathbb CI$ at eigenvalue one, is positive semidefinite, and has spectral gap $$\Delta_N=1-\|\mathcal M_N|_{\mathcal H_N\ominus\mathbb CI}\|,
 \qquad c'(\log N)^{-2}\le\Delta_N\le C'(\log N)^{-2}.
 \tag{2}$$ For each fixed $D>0$, a product $G$ of $L=\lceil C_D(\log N)^3\rceil$ independent letters, chosen as identity with probability $1/2$ and as each of $U_N,U_N^*,V_1,V_1^*,V_2,V_2^*$ with probability $1/12$, satisfies $$\|\mathbb E_G\operatorname{Ad}G-P_{\rm sc}\|_{\mathcal H_N\to\mathcal H_N}
 \le N^{-D}.
 \tag{3}$$ This order of the word length for inverse-power accuracy is sharp for the specified walk. The bound in (3) is unchanged when tensored with the identity on an arbitrary finite Hilbert spectator.

In particular, uniformly in every integer $m$, $$\left|\mathbb E_G\operatorname{tr}_N(U_N^mG U_N^{-m}G^*)
              -|\operatorname{tr}_NU_N^m|^2\right|
 \le N^{-D}.
 \tag{4}$$ For the complete canonical statistic with its prescribed weight $w_0$, $$V_N=\sum_m w_0(m/N)\,\mathbb E_G
       \operatorname{tr}_N(U_N^mG U_N^{-m}G^*)+O(N^{1-D}).
 \tag{5}$$ The result is a one-copy conjugation design and does not evaluate the right side of (5) at the Heisenberg clock.
:::

::: proof
*Proof.* *Lower gap.* The uniform two-anchor, degree-one gap at arbitrary unit Floquet phase, proved above, gives the first inequality in (1). For a traceless unit vector $X$, the exact real unitary-deficit formula yields $$1-\langle X,\mathcal M_NX\rangle
 =\tfrac1{12}
 \left(\|(Q-I)X\|_{2,N}^2+
       \|(R_1-I)X\|_{2,N}^2+\|(R_2-I)X\|_{2,N}^2\right).
 \tag{6}$$ Cauchy--Schwarz and (1) at $\zeta=1$ show that this is bounded below by $c'(\log N)^{-2}$. The six-term symmetric nonlazy average has norm at most one, hence $\mathcal M_N$ is positive semidefinite. It fixes the scalar matrix and preserves its orthogonal complement. Formula (6) therefore proves simplicity of the scalar eigenspace and the lower inequality in (2).

*Classical detector density and actual short-time Gram.* Let $A=W_{(1,-2)}^{\rm phys}$ be the ordinary midpoint Weyl observable, distinct from the homoclinic loop of that index. It has unit normalized Hilbert--Schmidt norm and is exactly traceless. The rank-one gap-return calculation gives its classical limiting correlations $$c_t=\lim_{N\to\infty}\langle A,Q^tA\rangle,\quad c_0=1,\quad
 c_{-t}=\overline{c_t},\qquad
 g_\infty(z)=1+\sum_{t\ge1}c_tz^t
             =\frac1{1-zf_\infty(z)}.$$ For this detector the explicit classical Schur estimate gives $\sup_{|z|\le1}|f_\infty(z)|<1/2$; the correlation series is absolutely convergent by exponential classical mixing. The density $$\rho(\theta)=2\Re g_\infty(e^{-i\theta})-1
       =\frac{1-|f_\infty(e^{-i\theta})|^2}
                   {|1-e^{-i\theta}f_\infty(e^{-i\theta})|^2}$$ therefore satisfies $$\tfrac13\le\rho(\theta)\le3,\qquad
 c_t=\int_{-\pi}^{\pi}e^{it\theta}\rho(\theta)\,\frac{d\theta}{2\pi}.
 \tag{7}$$ Indeed for $|b|\le r<1/2$, $(1-r)/(1+r)\le (1-|b|^2)/|1-b|^2\le (1+r)/(1-r)$.

We need the correlation comparison on a logarithmic, not just fixed, time interval. For fixed smooth physical $a$, the actual one-step unitary Egorov error is bounded by $C N^{-1}$ times a fixed finite derivative norm of the current symbol. The derivatives of $a$ composed with a signed $t$-step physical map grow at most $C_k\exp(C_k'|t|)$ in each fixed order $k$ by the chain rule and compactness. Telescoping through the actual unitary steps therefore bounds the operator correspondence error by $C N^{-\beta_0}\exp(C_2|t|)$ for fixed positive $\beta_0,C_2$. For the normalized trace pairing with $A$, the additional Fourier alias terms occur at distances at least $N-O(1)$ in the ordinary Fourier lattice. They are bounded by the same exponential derivative growth times a fixed inverse power using Fourier integration by parts. Negative times follow by conjugation. Thus choose a fixed $c_0>0$ sufficiently small and set $T=\lfloor c_0\log N\rfloor$, with also $T\le\log N/(2\log\lambda)$. Uniformly for $|t|\le2T+4$, $$|\langle A,Q^tA\rangle-c_t|\le C N^{-\beta}
 \tag{8}$$ for some fixed $\beta>0$.

The Gram matrix of the vectors $Q^sA$, $-T-1\le s\le T+1$, consequently differs from the classical Toeplitz Gram $(c_{t-s})_{s,t}$ in operator norm by at most $C(2T+3)N^{-\beta}=o(1)$. The quadratic form of the latter matrix equals the integral of the squared absolute value of a trigonometric polynomial against $\rho(\theta)\,d\theta/(2\pi)$. Equation (7) and Parseval imply, uniformly for any coefficient array supported in this interval, $$c_2\sum_s|b_s|^2
   \le\left\|\sum_s b_s Q^sA\right\|_{2,N}^2
   \le C_2\sum_s|b_s|^2 .
 \tag{9}$$

*Logarithmic approximate phase eigenvectors.* Fix a nonzero smooth real function $f$ compactly supported in $(-1,1)$, extended by zero. For arbitrary $|\zeta|=1$, define $$a_s=\zeta^{-s}f(s/T),\qquad
 Z_{\zeta,T}=\sum_s a_sQ^sA,\qquad
 X_{\zeta,T}=\frac{Z_{\zeta,T}}{\|Z_{\zeta,T}\|_{2,N}}.$$ Riemann sums and (9) show $\|Z_{\zeta,T}\|_{2,N}\asymp\sqrt{T}$, uniformly in $\zeta$. The vector is exactly traceless because $Q$ preserves trace. In the difference $(Q-\zeta I)Z_{\zeta,T}$, the coefficient at $Q^sA$ is $$a_{s-1}-\zeta a_s
 =\zeta^{1-s}\{f((s-1)/T)-f(s/T)\}.$$ There are $O(T)$ potentially nonzero coefficients, each of modulus $O(T^{-1})$, including those at the ends, since the zero extension is smooth. Their squared Euclidean norm is $O(T^{-1})$. Applying (9) and normalizing gives $$\|(Q-\zeta I)X_{\zeta,T}\|_{2,N}=O(T^{-1}).                \tag{10}$$

For either fixed anchor $V_i=W_{l_i}(0)$, exact winding covariance at the zero twist implies $$R_iQ^sA-Q^sA
 =Q^s(\operatorname{Ad}W_{B^{-s}l_i}(0)A-A).$$ For $|s|\le T$ the transformed winding has magnitude at most $C\lambda^T\le C\sqrt N$. The actual superlinear holonomy centrality theorem, applied to the fixed ordinary physical harmonic $A$, bounds each displayed difference in normalized Hilbert--Schmidt norm by $CN^{-\gamma}$, for fixed $\gamma>0$. Consequently the triangle inequality before normalization yields $$\|(R_i-I)X_{\zeta,T}\|_{2,N}
 \le C\sqrt T N^{-\gamma}=o(T^{-1}).                       \tag{11}$$ Equations (10)--(11) prove the matching upper inequality of (1), uniformly in phase. At $\zeta=1$ they also give an upper bound $C'T^{-2}$ for the Rayleigh quotient in (6). This proves (2).

*Finite random-word readout.* Independence of the letters and composition of adjoints show exactly $\mathbb E_G\operatorname{Ad}G=\mathcal M_N^L$. By positivity, self-adjointness and the scalar/traceless decomposition, $$\|\mathcal M_N^L-P_{\rm sc}\|=(1-\Delta_N)^L
 \le\exp[-c'L/(\log N)^2].$$ This proves (3) with the specified length. Conversely the upper bound in (2) gives $(1-\Delta_N)^L\ge\exp[-2C'L/(\log N)^2]$ for all sufficiently large $N$, requiring $L\ge c_D(\log N)^3$ to achieve $N^{-D}$ accuracy for this walk. Tensoring with a Hilbert space identity preserves the operator norm.

Put $D_m=U_N^m$. The exact cyclic trace formula is $$\mathbb E_G\operatorname{tr}_N(D_mG D_m^*G^*)
   =\langle D_m^*,\mathcal M_N^L(D_m^*)\rangle.$$ The scalar pairing equals $\langle D_m^*,P_{\rm sc}D_m^*\rangle
 =|\operatorname{tr}_ND_m|^2$, and $\|D_m^*\|_{2,N}=1$ uniformly in $m$. Apply (3) to prove (4). Since the channel power is positive on the Hilbert space, this averaged complex trace is in fact real and nonnegative. Equivalently, $$\mathbb E_G\|[D_m,G]\|_{2,N}^2
  =2(1-|\operatorname{tr}_ND_m|^2)+O(N^{-D}).$$ There are $O(N)$ nonzero terms in the canonical weighted sum, with bounded weights. This proves (5), for the actual fixed twist and with no unobserved charge sector. ◻
:::
