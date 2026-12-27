# The same literal gauge with its optimal finite orbit window

This is a numerical strengthening of the proved RMS/crossing prefix companion, not an all-level limit. In its equations (1),(2), one may replace $T$ by **any odd** $J=2K+1\le T$. For the exact bare action $\mathcal T$ put
$$ A_J=J^{-1}\sum_{l=-K}^K\mathcal T^l A,\quad
 G_J=\sum_{l=-K}^{K}c_l\mathcal T^l A,\quad
 c_l=\begin{cases}-(l+K+1)/J,&-K\le l<0,\\(K-l)/J,&0\le l\le K.\end{cases} $$
Set $c_l=0$ outside. Real coefficients give selfadjoint matrices. Their ordinary first differences are $c_l-c_{l-1}=\mathbf1_{l=0}-J^{-1}\mathbf1_{[-K,K]}(l)$; consequently $(I-\mathcal T)G_J=A-A_J$ exactly, also when the support wraps the full orbit. Each single supported Weyl label still has $J$ distinct orbit sites; hence $\|A_J\|_{2,N}\le a/\sqrt J$ and $\|G_J\|_{2,N}\le a\sqrt{(J^2-1)/(12J)}$ by $\sum_{l=-K}^Kc_l^2=2\sum_{l=1}^K l^2/J^2$. No orthogonality across different seed labels is required. The same unitary Lie-product comparison and exact crossing lemma now apply with
$$ w_J=\tfrac N4\left(a\epsilon/\sqrt J+2a^2\epsilon^2\sqrt{J/12}\right),\qquad
 |\sqrt{P_N(U)/N}-\sqrt{P_N(M)/N}|\le\pi\sqrt{(8n+1)(w_J+5w_J^2/41)}. $$
The near-minimizing explicit choice $J=\min(T,2\lfloor 3/(4\epsilon)\rfloor+1)$, $\epsilon=N10^{-80}$, yields the following strict literal intervals for $P_N(U_N)/N$ by the already certified bare harmonic series and rational budgets in the finite annex:
$$
\begin{array}{c|c}
25 &(13.3389305,13.3389307)\\
26 &(13.338924,13.338937)\\
27 &(13.338297,13.339564)\\
28 &(13.272,13.406)\\
29 &(7.212,21.334)\\
30 &[0,16884).
\end{array}
$$
In level 30 only the stated coarse upper estimate is new; it is not evidence that the actual value is large. In the optimizing intermediate regime the upper transport budget has size $O(\tau^{3/2}N^{5/2})$, and when $N\tau$ eventually exceeds one even the optimal short window has bounded length. Thus no fixed-positive-coupling asymptotic upper bound of order $o(N\log N)$ follows from this correction.

The full-period ramp is inherited from `eleven_power_clock_20261129.md`; `fejer_all_odd_void_20261129.md` already gives the same optimized weak-coupling exponent by a frequency-side Fejér filter. No novelty is claimed for that exponent or the necessity of growing bare transport under a Sine limit, already proved in `critical_prime_power_transport_20261129.md`. The elementary time-side symmetric coefficients here give the constants for the newly tested literal logarithmic prefix, not a new asymptotic fixed-coupling result.
