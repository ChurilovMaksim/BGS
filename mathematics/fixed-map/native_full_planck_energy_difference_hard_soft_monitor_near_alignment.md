# Full-aperture nonstationary hard and soft Planck energy-difference monitors

**Registry:** BGS-TRACE-1402.

# Uniform mixing for chronological Planck-energy monitors

The full-aperture adjacent-phase exclusion implies a dimension-independent decay estimate for time-dependent restrictions. Write $Q=\operatorname{Ad}U_N$ on normalized Hilbert--Schmidt space and $B=\mathbf1_{[-C,C]}(N\operatorname{ad}A_N)|_0$ on its centered subspace. For fixed $C<\infty$ the preceding exclusion gives $\|(Q-\zeta)x\|\ge c_C\|x\|$ for $x\in\operatorname{ran}B$ and $|\zeta|=1$, uniformly for sufficiently large $N$.

::: theorem
[]{#thm:chronological-planck-monitor label="thm:chronological-planck-monitor"} Let $J_j$ be arbitrary positive selfadjoint contractions preserving the centered space and commuting with $B$, with $\|J_j|_{\operatorname{ran}(I-B)}\|\le w<1$. Put $\delta=1-w^2$. For a fixed constant $K_C<\infty$, $$\|J_mQ\cdots J_1Q|_0\|\le 2^{-\lfloor m/\lceil K_C/\delta\rceil\rfloor}.$$ If the complete operators additionally act as identity on the scalar, the ordinary operator trace equals $1+O(N^2 2^{-\lfloor m/\lceil K_C/\delta\rceil\rfloor})$.
:::

::: proof
*Proof.* For a centered unit initial vector $x_0$ set $x_{j+1}=J_{j+1}Qx_j$, $e_j=Qx_j-x_{j+1}$, and $\ell_j=\|x_j\|^2-\|x_{j+1}\|^2\ge0$. The positivity inequality $(I-J)^2\le I-J^2$ gives $\sum_{j<m}\|e_j\|^2\le\sum_{j<m}\ell_j\le1$. By commutation with $B$, the loss is at least $\delta\|(I-B)Qx_j\|^2$, whence $\|(I-B)x_{j+1}\|^2\le w^2\ell_j/\delta$ and $\sum_{j<m}\|(I-B)x_j\|^2\le1+\delta^{-1}$.

Set $Z_\zeta=\sum_{j<m}\zeta^{-j}x_j$. Direct telescoping gives $$(Q-\zeta)Z_\zeta=\sum_{j<m}\zeta^{-j}e_j+\zeta(\zeta^{-m}x_m-x_0).$$ Normalized circle Parseval gives $\int\|(Q-\zeta)Z_\zeta\|^2d\zeta\le 6$. Applying the adjacent-phase bound to $BZ_\zeta$, using $\|Q-\zeta\|\le2$, yields $$\begin{aligned}
 c_C^2\sum_{j<m}\|Bx_j\|^2
 &\le \int\|(Q-\zeta)BZ_\zeta\|^2d\zeta\\
 &\le2\int\|(Q-\zeta)Z_\zeta\|^2d\zeta+8\int\|(I-B)Z_\zeta\|^2d\zeta\\
 &\le12+8(1+\delta^{-1}).
\end{aligned}$$ Adding the complementary sum shows $\sum_{j<m}\|x_j\|^2\le C_C/\delta$. These norms decrease, so $m\|x_m\|^2\le C_C/\delta$. Hence for sufficiently large fixed $K_C$ the product over any block of length $\lceil K_C/\delta\rceil$ has norm at most $1/2$. Iteration with the remaining contractions gives the bound without a $\delta^{-1}$ prefactor. The trace statement follows from the one-dimensional scalar summand and the centered dimension $N^2-1$. ◻
:::

In the exact generator eigenbasis, with energies $a_i$, the full band projection retains precisely the pair coordinate $E_{ij}$ if $|a_i-a_j|\le C/N$. The matrix of $Q$ has entries $U_{ri}\overline{U_{sj}}$ in these coordinates. Thus the complete signed sum of closed path pairs constrained at every clock to this microscopic energy band equals $\operatorname{Tr}(BQ)^m=1+O(N^2e^{-c_C' m})$, where here $B$ includes the scalar. Unequal indices are allowed. Finer chronological positive pair-coordinate filters supported in the band and preserving the scalar obey the same estimate. For Gaussian Hamiltonian randomization the full filter is $J_\sigma=\exp[-\sigma^2(N\operatorname{ad}A_N)^2]$, exactly the average of generator conjugation against a centered Gaussian of variance $2\sigma^2$. Its complement norm for fixed $C>0$ is at most $e^{-\sigma^2 C^2}$. In particular, $$|\operatorname{Tr}(J_\sigma Q)^m-1|\le C' N^2\exp[-c_C' m(1-e^{-2\sigma^2 C^2})].$$ For shrinking $\sigma_N$ this converges uniformly to zero on compact positive Heisenberg time bands when $N\sigma_N^2/\log N\to\infty$. This is noise in the physical Hamiltonian alone, not isotropic torus translation noise.

::: corollary
[]{#cor:planck-energy-hamming-fixed label="cor:planck-energy-hamming-fixed"} For sufficiently small fixed $\varepsilon>0$ the complete signed sum of actual closed path pairs whose contemporaneous energies differ by more than $C/N$ at no more than $\varepsilon m$ clocks equals $1+O(N^2(m+1)e^{-cm})$ at a fixed alignment, uniformly on compact positive Heisenberg bands. Summing these fixed-alignment contributions over the $m$ relative cyclic shifts *with multiplicity* gives canonical weighted limit $4$.
:::

::: proof
*Proof.* Let $E=I-B$ on the complete space. Each pair determines a unique set of violation dates, giving the exact expansion in $BQ$ and $EQ$. The empty violation set gives the scalar and exponentially small centered error. Every other set kills the scalar. For $j$ violating clocks there are at most $j+1$ consecutive runs of good clocks, of total length $m-j$. The preceding theorem with $w=0$, $M=\lceil K_C\rceil$, bounds the centered product norm by $2^{-(m-j)/M+(j+1)}$. There are at most $(m+1)e^{mH(\varepsilon)}$ such sets for $j\le\varepsilon m$, with binary entropy $H$. Choose $\varepsilon$ so that $H(\varepsilon)+\varepsilon\log 2-(1-\varepsilon)\log 2/M<0$. The trace estimate follows by multiplying the norm bound by $N^2$. Cyclic re-rooting preserves the full physical path weights, so the sum over all $m$ shifts counts $m$ times this subtotal. The canonical normalization $N^{-2}\sum_m w(m/N)$ then yields $\int t w(t)\,dt=4$. ◻
:::

This last conclusion is not a once-counted union over alignments: a pair may qualify under several shifts without having the same labels. Neither these overlapping masks nor the unrestricted unequal-energy sector have been estimated here. The critical noise scale $\sigma_N^2=O(1/N)$ and the unmarked canonical limit remain open.
