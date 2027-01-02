# Balancing the true starts recovers absolute cold trace moduli nearly to the full Lyapunov time

Use the true fixed-strength odd quantization and $I^\sharp=[.503L,2L]\cap\mathbb Z$, $L=\log_\lambda N$, of 0950bfbd. Whereas its absolute accuracy for **squared** spectral traces was proved for $d\le .49L$, the genuinely measured **modulus** has summable absolute accuracy up to $d\le .98L$:
$$
 \sup_{5N/4\le m\le7N/4}
 \sum_{1\le d\le .98L} e^{d/1000}
 \left|H_{N,m}(d)-|\mathrm{Tr}\,U_N^d|\right|\longrightarrow0 .             \tag{1}
$$
This is stronger than an error relative to a worst-case exponentially large orbit count. It makes no absolute-error claim on the *squares* above the earlier range, and it does not reach Heisenberg-time traces or settle the local Sine law.

The observable is computed from actual two-flag data, without any phase tag. For each $(r,s)\in(I^\sharp)^2$ choose a nearest integer
$$ k=k_m(d;r,s)=\operatorname{nint}\big((m+s-d-r)/2\big) $$
using any fixed tie rule. Keep the two original starts $(0,0),(k,k+d)$ and their original lengths $k+r,m-k+s-d$. Write $B_m(d;k,r,s)$ for the signed full-root coefficient before placements. Put
$$
 Q_{N,m}(d)=N^2\sum_{r,s\in I^\sharp}rs B_m(d;k_m(d;r,s),r,s),
 \qquad H_{N,m}(d)=\sqrt{\max(0,\Re Q_{N,m}(d))}.
$$
The clipping is not an implicit positivity assumption on the finite measured $Q$. This same readout also gives
$$
 \sup_m\sum_{d\le .98L}e^{d/1000}
 \frac{|Q_{N,m}(d)-|\mathrm{Tr}\,U_N^d|^2|}{1+|\mathrm{Tr}\,U_N^d|}
 \longrightarrow0.                                                         \tag{2}
$$

**Proof.** Each new true length differs by at most $1/2$ from $(m+r+s-d)/2$. Since $r+s-d\ge .026L$ for every retained pair, both are at least $\lceil m/2\rceil$ for $N$ large, even at odd $m$. Both starts and ends stay in the required $O(\log N)$ neighborhood; $d\ll m$. Had we kept $k=\lfloor m/2\rfloor$ at all pairs, the second would fall below half for some of the enlarged slips. In bd53b09d (2) we now have $o_1=r$, $o_0=s-d$ possibly negative, $E=r+s-d$, $Q_*=d+(d-s)_+\le2d$ and $B_*=(d+r)_++\max(d,s-d)\le r+s+2d$. That theorem has the SAME $G_{d,h}$ and the SAME real positive $b_{m,h}=1+O(1/N)$ independent of the chosen $k$. With $\omega<10^{-5}$, $\beta>1-10^{-7}$, after multiplying by $N^2$ its additive error per pair is bounded by
$$
 O((1+\log N)^2\lambda^{-[1-2(1-\beta)](r+s)}
       \lambda^{d[1+4(1-\beta)]}e^{2\omega d})+O_M(N^{2-M})
   =O(N^{-.0258}).
$$
Uniformity follows from the fixed coefficient-range constant and the strictly positive $.026L$ excess. The two dates, weights and their sums cost at most four logarithms. Consequently, with $T_d=N\sum_{t\in I^\sharp}tG_{d,h}(t)$, uniformly,
$$ Q_{N,m}(d)=b_{m,h}|T_d|^2+O(N^{-.025}).                                 \tag{3}$$
Proper and equal primitive geometry corrections are still exponentially small by the same prescribed-mask comparison of 65ef97c7 (1) (distinct lags, true macroscopic durations, $d,r,s,|k-m/2|=O(\log N)$). Clipping in (3) and $|\sqrt{x}-\sqrt{y}|\le\sqrt{|x-y|}$ for $x,y\ge0$ give $|H_{N,m}-\sqrt b\,|T_d||=O(N^{-.0125})$ even if the true component vanishes.

We detail the enlarged slip uniformity in the one-endpoint analysis. No $s-d\ge0$ assumption occurs in the normalized **single positive-$d$** root charts of 4d36fddb §1 and 0950bfbd §§1–2. Their fixed-size outer axes have $1\le c_d\le(1-\lambda^{-1})^{-1}$ and $R_d^{-1}\le1/5$. The $d$ intervening steps start with a $1/R_d$-reduced unstable displacement and end bounded; the stable one only contracts. By the exact moving-chart formulas this holds for $1\le d\le L$. All the resolving $t\in I^\sharp$ have the very same cutoff, and the imaginary insertion now has size $O((d+t+\log N)/N)=O((1+\log N)/N)$. The proof of the per-root nonlinear integral in 0950bfbd therefore has its same $O((1+\log N)N^{-.4920})$ error throughout our range. The sum of prefactors is $\le C e^{a d}$, $a=(H+10^{-5})/2$, and the target is its same unmarked $Z_{d,N}$. Thus
$$ |T_d-Z_{d,N}|\le C(1+\log N)N^{-.4920}e^{ad},
 \qquad |T_d|\le C e^{ad}.                                                  \tag{4}$$
Here $ad\le .490004\log N$, so this is a genuinely small *absolute amplitude* error even at the largest slip. The factor $\sqrt b-1=O(1/N)$ in (3) is harmless with this bound.

By the zero-coordinate supertrace comparison derived on $|w|=2/5$ in 0c3b4d90 §1 (valid for $d\le CN$), removing the original tiny feedback as there gives
$$ \big||Z_{d,N}|-|\mathrm{Tr}\,U_N^d|\big|
 \le C\big((d+1)e^{ad}/N+(2/5)^d\big) .                                    \tag{5}$$
The first term weighted by $e^{d/1000}$ is summably negligible. The second is bounded by a summable geometric sequence, but its fixed-$d$ values are not an asymptotic error: for every fixed $d$ separately, use genuine odd-period stationary phase in 226ed1d8 §2. A finite-prefix/tail split proves weighted $\ell^1$ convergence of the left side of (5). In (3)–(4) the factor $e^{d/1000}$ costs at most $N^{.000557}$, leaving a strict positive margin in every algebraic term, even after summing the slips. This proves (1).

Finally write $y=|\mathrm{Tr}U_N^d|$, $x=\sqrt{b_{m,h}}|T_d|$. We have shown $\sum e^{d/1000}|x-y|=o(1)$ uniformly, so also $\sup|x-y|=o(1)$. For all sufficiently large $N$ the bound $(x+y)/(1+y)\le2$ holds, giving $|x^2-y^2|/(1+y)\le2|x-y|$. The complex approximation (3), not a tacit assertion that $Q$ is positive or real, handles its residual at summable error. This proves (2). The balanced readout is allowed to use different original start labels at different entries; the physical unitary, its strength, the two trivial pins, and the long clock $m$ have not changed.
