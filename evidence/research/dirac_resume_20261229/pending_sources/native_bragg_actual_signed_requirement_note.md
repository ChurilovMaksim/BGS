# Fixed-action Bragg-band test: exactly what the current pressure and rank inputs do not control

Working note, not a new registered theorem. Literal $N=41^n$, $\tau=10^{-80}$, fixed integer $q>0$. Let $B_N=[qN-K_N,qN+K_N]\cap\mathbb Z$ where $K_N=o(N)$ is chosen by the signed Bragg necessity theorem if $H_N\to0$. Its bound is $\sum_{m\in B_N}|p_m|^2/N^2\ge1-o(1)$. Inputs below are actual native equal-clock primitive trace, all-clock zero pressure TRACE1249, primitive repeat cap TRACE1237, same-charge TRACE1229, and cross-tower TRACE1230/1227. No independent rephasing or comparison operator.

For $m\in B_N$ write $b_m=(\beta_{\gamma,m})_{\gamma\in\Gamma_m}$, exact full first-lap trace coefficients over primitive geometric orbits of least period $m$. Then $p_m=m\sum_{\gamma\in\Gamma_m}\beta_{\gamma,m}+O(e^{-c m})$ uniformly, $m\|b_m\|_2^2=1+O(e^{-cm})$. This follows from the actual all-clock W6 inputs; the repeat sum has $O(\sum_{d\mid m,d<m}d\sum_\gamma |\alpha_\gamma|^{m/d})$, with $m/d=2$ possibly only bounded. For the precise exponential first-clock repeat cap use the signed primitive TRACE1237 cancellation (not an absolute r=2 inequality). Even the absolute repeat $O(1)$ is enough here: by unitarity $|p_m|\le N$, its band square error is $O(K_N/N)=o(1)$. The complete diagonal is $D_m=m^2\|b_m\|_2^2=m(1+O(e^{-cm}))$. Therefore its contribution in the shrinking band is $O_q((1+K_N)/N)=o(1)$. The assumed vanishing void would require the *actual* signed distinct-orbit contribution

$$
 \liminf_N N^{-2}\sum_{m\in B_N}m^2\sum_{\gamma\ne\eta}\beta_{\gamma,m}\overline{\beta_{\eta,m}}\ge1.
$$

Even an adaptively phase-selected Hermitian weighted orbit graph $C_m$ with zero diagonal and norm $\|C_m\|\le r_m$ cannot account for this if $N^{-1}\sum_{m\in B_N}r_m\to0$: its absolute contribution is at most

$$N^{-2}\sum_{m\in B_N}m^2 |b_m^* C_m b_m|\le C_q N^{-1}\sum_{m\in B_N}r_m.$$ 

This applies to a bounded-degree union of actual reroot-invariant pair selections by the elementary maximum absolute row sum bound. The complete graph has norm $|\Gamma_m|-1$, exponential in $m$; the controlled low-rank monitored Green blocks in TRACE1315 act on a different physical tensor aperture and their rank is not a bound for the above full distinct-orbit graph norm. Any transfer requires an actual factorization of the unweighted all-one vector through those blocks with controlled norm, not rank alone.

Cross-tower literal action compatibility *is* available. At a common primitive clock $m\asymp N$ let $N_j=41^jN$, fixed finitely many $j$. For $v_j=\sqrt m (\beta_{\gamma,N_j})_{\gamma\in\Gamma_m}$ we have $\|v_j\|^2=1+O(e^{-cm})$, $|\langle v_j,v_k\rangle|\le C_{j,k} N e^{-c'm}$ by the actual shared-action TRACE1230 §1, not a phase-randomization model. Hence the finite Gram is $I+o(1)$. But the direct Bessel estimate for the actual unweighted trace is only

$$\sum_j \frac{|m\sum_\gamma\beta_{\gamma,N_j}|^2}{m} =\sum_j |\langle\mathbf1,v_j\rangle|^2\le(1+o(1))|\Gamma_m|,$$

whose right side is exponential even before dividing by $N^2/m$. Weighting by a normalized positive pressure law does not fix this: it moves the exponentially large norm of the target into reciprocal amplitudes, because the actual unweighted trace is an $\ell^1$ sum of complex amplitudes rather than a bounded statistic under its squared-modulus Gibbs probability. Complete phase-matched cross-tower rank estimates only provide the small off-diagonal Gram on the coefficient vectors, not their projections onto the actual unweighted vector. Nor can signed doubled-charge cancellation $m|\sum\beta^2|\le CN e^{-cm}$ be substituted for $m^2|\sum\beta|^2$: the former controls a different diagonal bilinear moment. Exact $p$-adic congruences and algebraic multiplicative nonresonance currently give no Archimedean norm estimates in this band.

Thus the pressure and shared-action rank method, at its presently proved strength, leaves precisely the necessary large *unweighted* projection unbounded. A strict subunit Bragg upper on a fixed narrow macroscopic interval, or a sufficiently uniform bound on the complementary signed orbit graph, remains real missing input. The calculation does not prove that these future signed estimates are impossible, nor does it claim a BGS solution. It only identifies the exact failure of using existing positive pressure, matched Gram, and graph-rank bounds without another transfer estimate. Earlier TRACE2265 already gives the stronger finite phase-retuning obstruction, so no additional comparator is needed.
