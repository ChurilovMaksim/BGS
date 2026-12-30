# The full physical canonical current, its exceptional-clock deficit, and no-count symmetric stability

**Actual observable, without a microscopic hypothesis.** Use the native $N=41^n$, $U=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, and the same actual generator at each nearby strength,
$$ S(z)=e^{iz A_N/N}U,\qquad
 q_m(z)=N^{-1}\operatorname{Tr}S(z)^m,\qquad
 V_G(s)=\sum_m G(x_m)|q_m(s)|^2,\quad x_m=m/N,\quad s\in\mathbb R. $$
Thus real $s$ means a physical coupling increment $s/N^2$; a derivative with respect to the original coupling is $N^2\partial_s$, not $\partial_s$. Use $w(x)=16(1-4|x-3/2|)_+^2$ and $\boldsymbol q=(\sqrt{w(x_m)}q_m)_m$. There is **no** $1/N$ in its squared norm: $\|\boldsymbol q(s)\|^2=V_w(s)$ is the complete canonical observable on the actual spectrum.

Let $T=\lfloor\kappa\log N\rfloor$ be a safe native Ehrenfest averaging time as in the companion shrinking-charge proof, $L=\lfloor c\log N\rfloor$ a safe short-frame length from TRACE113/1829. Fix $0<\alpha<1$. Uniformly for $|s|\le N^\alpha$ one has
$$
 \|\boldsymbol q'(s)\|^2\le
 \big(\sigma_g^2+o(1)\big)\frac{N}{LT}\int x^2w(x)\,dx
 =\big(\sigma_g^2+o(1)\big)\frac{361N}{60LT},                       \tag{1}
$$
where $\sigma_g^2$ is the actual area Green–Kubo variance. In fact for **every** $m$ in the band, including all exceptional return times,
$$ \big|\arcsin |q_m(s_1)|-\arcsin |q_m(s_0)|\big|
 \le x_m |s_1-s_0|\sqrt{(\sigma_g^2+o(1))/T}.                       \tag{2}
$$
Large true normalized traces near one must persist on the more accurate arcsine scale, with a quadratic deficit at a saturated clock. No such nearly maximal clock is assumed or asserted to occur.

There is also a full current bound with a deficit at both ends. With $G(x)=x w(x)$ and the exact positive frame norm $K_G(s)$ defined below,
$$
 |\partial_s V_w(s)|\le 2\sqrt{v_N(s)\,V_G(s)[K_G(s)-V_G(s)]},\qquad
 v_N(s)\le(\sigma_g^2+o(1))/T,\quad
 K_G(s)\le(4+o(1))N/L.                                                \tag{3}
$$
The second factor is the actual energy at the weight $xw$; this is not an estimated local count or an arbitrary normalized baseline. The inequality and (1) apply also to any deterministic nonnegative weights on the clock band, using the corresponding exact $K$ or the sum of maxima over the occupied $L$-blocks, with the appropriate $x$ factors. In particular removing all but selected exceptional clock blocks costs no uncontrolled factor for *unselected* blocks.

For each fixed $k\ge0$, uniformly on the same real interval (and a fixed neighborhood of its endpoints),
$$ \|\boldsymbol q^{(k)}(s)\|\le C_k\sqrt{N/L}\,T^{-k/2},\qquad
 |V_w^{(k)}(s)|\le C'_k (N/L)\,T^{-k/2}.                             \tag{4}
$$
Consequently with $e=|h|\sqrt{(\sigma_g^2+o(1))361N/(60LT)}$,
$$
 |\sqrt{V_w(s+h)}-\sqrt{V_w(s)}|\le e,\qquad
 |V_w(s+h)-V_w(s)|\le2e\sqrt{V_w(s)}+e^2,\qquad
 \left|\tfrac12[V_w(s+h)+V_w(s-h)]-V_w(s)\right|
 \le C Nh^2/(LT).                                                       \tag{5}
$$
Use segments in the uniform interval. The last bound is **additive even if $V_w(s)$ diverges**: the symmetric average of the two literal physical kicks has the same energy up to $o(1)$ for $h=o(\log N/\sqrt N)$, i.e. for coupling displacements $o(\log N/N^{5/2})$. More generally a bounded-support centered real displacement within this interval costs $C N\mathbb E h^2/(LT)$ in absolute mean. At a single endpoint the same small $h$ suffices for absolute transfer when either endpoint's energy is bounded; unconditionally $h=o((\log N)^{3/2}/N)$ suffices for single-endpoint additive transfer by the absolute budget $V_w=O(N/L)$. None of these statements supplies a benchmark with known $8/3$.

**An exact finite current inequality.** Let $S(s)\psi_j=e^{i\theta_j}\psi_j$ in any orthonormal eigenbasis and set $a_j=\langle\psi_j,A_N\psi_j\rangle$. On label space give $\mathbb C^N$ the normalized inner product $\langle u,v\rangle=N^{-1}\sum\bar u_jv_j$. The real vector $a$ is perpendicular to $\mathbf1$ for large $N$ since the fixed ordinary generator has zero trace (no zero Fourier alias). Put $v_N=\|a\|^2$, $e_m=(e^{-im\theta_j})_j$, and $C_G=\sum_m G(x_m)|e_m\rangle\langle e_m|$, $K_G=\|C_G\|$. Cyclic differentiation of the actual power is exact, with no derivative of eigenvectors:
$$ q_m=\langle e_m,\mathbf1\rangle,\qquad
 q_m'=ix_m\langle e_m,a\rangle,\qquad
 V_w'=-2\Im\langle\mathbf1,C_{xw}a\rangle .                          \tag{6}
$$
In a degenerate eigenspace the individual $a_j$ can change; (6) does not. The follow-up bounds hold in every such basis. The variance inequality $0\le C_G^2\le K_G C_G$ gives
$\|(C_G-\langle\mathbf1,C_G\mathbf1\rangle)\mathbf1\|^2\le V_G(K_G-V_G)$. Cauchy with $a\perp\mathbf1$ gives (3). For a single clock project $e_m$ off $\mathbf1$: $|q_m'|\le x_m\sqrt{v_N(1-|q_m|^2)}$. At possible zeros and unit moduli first compose $|q_m|$ with $\arcsin((1-\varepsilon)\,\cdot)$, use the almost-everywhere bound for this Lipschitz composition, integrate and let $\varepsilon\downarrow0$. This gives (2) without dividing by zero.

Short flatness for $S(s)$ is uniform: for $1\le h<L$ the normalized trace differs from that of $U^h$ by at most $C h|s|/N$. Hence each consecutive $L$-block has label-frame Gram norm $1+o(1)$ by absolute row sums; only intra-block differences are used. Thus $K_G\le(1+o(1))\sum_{\rm blocks}\max_{\rm block}G$. For fixed continuous nonnegative compactly supported $G$, this is $(N/L)(\int G+o(1))$ by upper Riemann sums. The diagonal expectations of $A_N$ equal those of $H_T(s)=T^{-1}\sum_{h<T}S(s)^{-h}A_N S(s)^h$, so $v_N\le\operatorname{tr}_N H_T(s)^2$. Replacing $s$ by zero in this last operator costs $O(T|s|/N)=o(T^{-1})$. At zero logarithmic Egorov and the normalized torus trace give
$\operatorname{tr}_N H_T(0)^2=T^{-2}\int(\sum_{h<T}g\circ F^h)^2=(\sigma_g^2+O(T^{-1}))/T$ up to a power-small operator/trace error. Exponential area correlation summability makes the classical boundary correction $O(T^{-2})$. This verifies the variance input uniformly. Finally
$\|\boldsymbol q'(s)\|^2=\langle a,C_{x^2w}a\rangle\le K_{x^2w}v_N$, proving (1). Direct integration gives $\int w=8/3,\ \int xw=4,\ \int x^2w=6+1/60$.

**Why all derivatives of the full band cost inverse powers of $\sqrt T$.** The vector $z\mapsto\boldsymbol q(z)$ is entire. For any fixed $R<\infty$ it satisfies the more precise physical strip envelope
$$
 \frac LN\|\boldsymbol q(s+\sqrt T\,\zeta)\|^2
 \le \int w(x)\exp[2\sigma_g^2 x^2(\Im\zeta)^2]\,dx+o(1)
 \quad(|s|\le N^\alpha,\ |\zeta|\le R).                               \tag{7}
$$
Indeed absorb $\sqrt T\Re\zeta$ into the real center $s_0$. Write $\lambda=-\sqrt T\,\Im\zeta$, so the *same* one-step matrix $W=e^{\lambda A_N/N}S(s_0)$ serves all powers in the band. If $v_j=\omega_j(W)/|\omega_j(W)|$ and a block has representative date $m_b$, replace $|\omega_j|^m$ on the block by $r_j=|\omega_j|^{m_b}$. Since $|\log|\omega_j||\le |\lambda|\|A_N\|/N$, this costs $O_R(L\sqrt T e^{C_R\sqrt T}/N)$ per normalized trace. The resulting block error in its sum of squared moduli is $o(1)$ uniformly, even multiplied by the trivial $e^{C_R\sqrt T}$. For $h<L$, the angularized short trace differs from $\operatorname{tr}_N U^h$ by $O(h(|s_0|+|\lambda|)e^{C h|\lambda|/N}/N)$; in particular each block's angular Gram is $1+o(1)$. Applying it to weights $r_j$ bounds the block's unweighted squared mass by $(1+o(1))N^{-1}\sum_j r_j^2+o(1)$.

For the last quantity apply (3) and its stop-loss implication of the companion central moderate-deviation proof, **on one shore**, with reference unitary $S(s_0)$, real tilt $x_b\lambda$, time $m_b$, and exponential multiplier $2|x_b\lambda|$ on all the ordered log-moduli. Here $x_b=m_b/N$. Replacing the Hermitian Birkhoff average by that of $U$ costs $O(T|s_0|/N)$ in norm and thus only $o(1)$ in the exponential even at $O(\sqrt T)$ multipliers. The companion's fixed-symbol coherent Jensen estimate and normalized Gibbs eigenprojection give
$$ N^{-1}\sum_j r_j^2\le
 \exp\{T p(2 x_b\lambda/T)+o(1)\}
 =\exp[2\sigma_g^2 x_b^2(\Im\zeta)^2+o(1)] .
$$
Here $p(t)=P_F(-\log J_F^u+t g)$ with $p(0)=p'(0)=0$; the sign of $\lambda$ is retained before taking the expansion. For $\lambda=0$ the radial mean is exactly one. Summing upper block weights and using continuity gives (7). Complex Cauchy in $\ell^2$ on the fixed-radius $\sqrt T$ circle proves (4) for the vector. The real Leibniz rule on $\|\boldsymbol q(s)\|^2$ proves (4) for the **actual** scalar; equivalently analytically extend via $\sum_m w q_m(z)\overline{q_m(\bar z)}$, not $\sum_m w|q_m(z)|^2$ off the real axis. Integrating (1) and the uniform $k=2$ estimate along the real segments proves (5). No assumption on local eigenphase counts, simple spectrum, an unfiltered limit, or the absence of exceptional dates entered.

**Inputs, distinction, and constants.** TRACE969 gives the exact nonvanishing algebraic tangent/convention and TRACE1044 gives the actual Hilbert–Schmidt kinetic bound and $O(|h|\sqrt{N/\log N})$ full-band square-root comparison; (1) improves that latter cost by $\sqrt{\log N}$ by using a single actual centered diagonal-energy vector across every short angular frame. TRACE1042 proves canonical transfer under an additional local square-UI assumption. The centered **angular** strain result perturbs by a spectral functional calculus, whereas $A_N$ here generally does not commute with $U$. TRACE416 already proves a Gibbs/quantum Gaussian velocity bound, and [TRACE418](physical_parametric_echo_brownian.md) proves for this same ordinary symbol $|\sigma_g^2-1650797/4000000|<1.3\cdot10^{-40}$ together with a short-burst Brownian echo law. These are prior inputs/priority, not new thresholds. Our bounds are inequalities, not proof of optimality or the value of the unfiltered canonical statistic. In the companion shell result the individual and averaged estimates may of course be intersected, giving the full per-clock $1/(4\sigma_g^2)$ even after averaged normalization when $T\delta^2\gg\log L$; no universal optimum for the $1/(8\sigma_g^2)$ bound at slower speed was asserted.

