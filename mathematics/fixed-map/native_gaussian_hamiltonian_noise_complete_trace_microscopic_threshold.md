# Complete microscopic Gaussian Hamiltonian noisy trace and qualitative enhanced mixing

**Registry:** BGS-TRACE-1405.

# Complete physical Hamiltonian-noise trace mixing at shrinking time amplitudes

For the actual fixed map write $Q=\operatorname{Ad}U_N$ and $L=N\operatorname{ad}A_N$ on normalized Hilbert--Schmidt space. The unrestricted Hamiltonian-observation estimate gives $\|(Q-\zeta)X\|+\|[A_N,X]\|\ge c\|X\|/\log N$ for centered $X$ and $|\zeta|=1$. This estimate is quantitative without a Planck-band restriction. The Gaussian filter $J_\sigma=e^{-\sigma^2 L^2}$ is the exact average of $e^{itL}$ against a real centered Gaussian of variance $2\sigma^2$, and $e^{itL}Q=\operatorname{Ad}(e^{iNt A_N}U_N)$.

::: theorem
[]{#thm:complete-physical-gaussian-noise-mixing label="thm:complete-physical-gaussian-noise-mixing"} For any chronological sequence $\sigma_j\ge\sigma>0$, there are fixed constants $K,c_1>0$ such that, for all sufficiently large $N$, $$\begin{aligned}
 \|J_{\sigma_m}Q\cdots J_{\sigma_1}Q|_0\|&\le 2^{-\lfloor m/M_N\rfloor},\qquad
 M_N=\lceil K\log^2N(1+(N\sigma)^{-2})\rceil,\\
 \big|\operatorname{Tr}(J_{\sigma_m}Q\cdots J_{\sigma_1}Q)-1\big|
 &\le 2N^2\exp\big[-c_1m/(\log^2N(1+(N\sigma)^{-2}))\big].
\end{aligned}$$ In particular the complete trace equals $1+o(1)$, uniformly on compact positive Heisenberg bands, if $N^3\sigma_N^2/(\log N)^3\to\infty$. This permits physical time standard deviations much smaller than $N^{-1}$, for example $N^{-3/2+\epsilon}$ for every fixed $\epsilon>0$.
:::

::: proof
*Proof.* For centered $\|x_0\|=1$, let $x_{j+1}=J_{\sigma_{j+1}}Q x_j$, $e_j=Qx_j-x_{j+1}$, $\ell_j=\|x_j\|^2-\|x_{j+1}\|^2$. Positivity gives $\sum\|e_j\|^2\le\sum\ell_j\le1$. The scalar inequality $2u e^{-2u}\le1-e^{-2u}$ for $u\ge0$, applied by the spectral theorem of $L$ and $\sigma_{j+1}\ge\sigma$, gives $$\sigma^2\|Lx_{j+1}\|^2\le \tfrac12\ell_j.$$ This is an exact full-spectrum moment bound on each outgoing vector. Put $Z_\zeta=\sum_{j=1}^m\zeta^{-j}x_j$, omitting the arbitrary input. Telescoping gives $$(Q-\zeta)Z_\zeta=\sum_{j=1}^{m-1}\zeta^{-j}e_j+\zeta^{-m}Qx_m-x_1.$$ Circle Parseval and contractivity yield $\int\|(Q-\zeta)Z_\zeta\|^2d\zeta\le6$ and $\int\|[A_N,Z_\zeta]\|^2d\zeta=N^{-2}\sum_{j=1}^m\|Lx_j\|^2\le(2N^2\sigma^2)^{-1}$. Applying the unrestricted observation estimate, squaring and integrating therefore shows $$\frac{c^2}{\log^2N}\sum_{j=1}^m\|x_j\|^2\le 12+(N\sigma)^{-2}.$$ The norms decrease, yielding a contraction by $1/2$ at length $M_N$ for sufficiently large fixed $K$. Contractivity on the remainder gives the first assertion; the scalar is fixed exactly, and the centered dimension is $N^2-1$. This proves the trace bound. Indeed the assumed scale gives $$\frac{N}{\log^3N(1+(N\sigma_N)^{-2})}
 =\left(\frac{\log^3N}{N}+\frac{\log^3N}{N^3\sigma_N^2}\right)^{-1}\longrightarrow\infty,$$ so the exponential beats every fixed inverse power of $N$ on the stated bands. ◻
:::

Independence and the identity $\operatorname{Tr}_{\rm HS}\operatorname{Ad}V=|\operatorname{Tr}V|^2$ identify this trace with the exact expectation of $|\operatorname{Tr}[(e^{iNt_m A_N}U_N)\cdots(e^{iNt_1 A_N}U_N)]|^2$, where the $t_j$ are independent centered Gaussians of variances $2\sigma_j^2$. Thus the result concerns a genuinely randomized clock sequence. It is distinct from common-time averaging and from isotropic translation noise; it is not a fixed-time unmarked trace theorem.

::: corollary
[]{#cor:full-planck-gaussian-o-noise-time label="cor:full-planck-gaussian-o-noise-time"} For any sequence $\sigma_N\to0$, the full Planck adjacent-phase exclusion implies uniform centered norm convergence to zero for every $m\ge a/\sigma_N^2$, fixed $a>0$, and all chronological sequences of scales at least $\sigma_N$. For constant filters their centered spectral radii $r_N$ satisfy $(1-r_N)/\sigma_N^2\to\infty$.
:::

::: proof
*Proof.* Otherwise a sequence of unit trajectories has end norm at least $q>0$. The same $Z_\zeta$ as above satisfies $\int\|Z_\zeta\|^2\ge mq^2$, $\int\|LZ_\zeta\|^2\le(2\sigma_N^2)^{-1}\le m/(2a)$, and $\int\|(Q-\zeta)Z_\zeta\|^2\le6$. Weight circle measure by $\|Z_\zeta\|^2/\int\|Z_\zeta\|^2$. Markov's inequality selects normalized centered $Z_\zeta$ with bounded full $L$-moment and vanishing phase residual, contradicting the full Planck theorem. A bounded subsequential ratio $(1-r_N)/\sigma_N^2$ would leave $r_N^{\lceil a/\sigma_N^2\rceil}$ bounded below, proving the last assertion. ◻
:::

The qualitative corollary alone does not imply a noiseless or noisy trace limit in the weaker corridor, since the centered dimension may diverge. The quantitative theorem supplies the separate complete trace statement above, with its explicit scale condition.
