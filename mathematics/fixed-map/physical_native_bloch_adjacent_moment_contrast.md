# Two adjacent finite Heisenberg clocks with very different *true* compatible moments

**BGS-TRACE-524 (scoped).**

The clock average in the [higher native moment theorem](physical_native_bloch_higher_moment_floor.md) cannot be interpreted as a pointwise fourth-moment lower bound. Let \(a_r(m;t)\) be the mean of \(|\operatorname{Tr}V^{(t)}_{\theta,m}|^{2r}\) on the corresponding full compatible grid \(\Theta_m\). At zero kick, in every odd dimension \(N\ge3\) and every clock,
\[
           a_r(m;0)=K_m^{r-1},\qquad
           K_m=|\ker(T^m-I:(\mathbb Z/N)^2\to(\mathbb Z/N)^2)|.                   \tag{1}
\]
At the literal nonzero kick \(t=10^{-80}\), let \(p\) be **any odd prime \(3\le p\le10^{24}\)**, and \(m_*=p-(2/p)\), where \((2/p)\) is the Legendre symbol. Then, with the dimension \(N=p\), set
\[
               E_p=\frac{117}{100}p^2(p+1)10^{-80}<2\cdot10^{-8}.
\]
At the adjacent Heisenberg clocks \(p,m_*\) the true fourth moments obey
\[
  (1-E_p)^4\le a_2(p;10^{-80})\le(1+E_p)^4<1.0000001,
\quad p^2(1-E_p/p)^4\le a_2(m_*;10^{-80})\le p^2+E_p^4.                            \tag{2}
\]
A fraction exactly \(1/p^2\) of the grid at \(m_*\) has actual trace modulus at least \(p-E_p\), and the remainder has modulus at most \(E_p\). At \(m=p\), *every* compatible point has modulus between \(1-E_p\) and \(1+E_p\). These claims concern all twists on each of two generally **different** finite compatible grids. The prime range is a finite perturbative certificate at fixed physical coupling, not an infinite-subsequence claim. Nothing here proves or disproves a fixed-map local spectral law as \(N\to\infty\).

## Exact bare characters and elementary stability

For each compatible \(\theta\) the bare adjoint at clock \(m\) maps a Weyl basis carrier to a scalar multiple of the carrier indexed by \(T^mv\bmod N\). In its trace only the subgroup \(G=\ker(T^m-I\bmod N)\) survives. The eigenvalues on this subgroup are a single multiplicative character of \(G\): indeed \(W_vW_w\) is a nonzero scalar times \(W_{v+w}\), and conjugation preserves the product. Therefore \(|\operatorname{Tr}V^{(0)}_{\theta,m}|^2\), which is the trace of that adjoint, is either \(K_m\) or zero. Its compatible-grid mean is **exactly one**: in the [integer deck expansion](physical_native_bloch_near_grid_energy.md) averaging keeps the zero deck, and a bare integer lift fixed by \(T^m\) must be zero. Thus precisely a proportion \(1/K_m\) has the nonzero value, proving (1), including composite dimensions. At fixed \(N\), the ordinary time average of (1) is the number of orbits of the finite permutation \(T\) acting diagonally on \(((\mathbb Z/N)^2)^{r-1}\): \(K_m^{r-1}\) counts its fixed points, and averaging over its finite cyclic group is Burnside's formula. This illustrates why one must not assume the higher-moment integer always equals \(r!\).

For odd prime \(p\), the characteristic polynomial splits over \(\mathbb F_{p^2}\) into distinct roots \(3\pm2\sqrt2\), reciprocals because their product is one. Frobenius fixes both or interchanges them according to \((2/p)\), so \(T^{p-(2/p)}=I\pmod p\); on the other hand \(\operatorname{tr} T^p\equiv\operatorname{tr} T=6\pmod p\), hence \(\det(T^p-I)\equiv-4\not\equiv0\pmod p\). Thus \(K_p=1\) and \(K_{m_*}=p^2\) for every odd prime, with no primitivity assumption on \(3+2\sqrt2\bmod p\).

Choose the same cover lift and the same endpoint Weyl gauge for bare and actual monodromies. The true one-step operator is \(e^{ipt A(x)}M_p\), with \(\sup_x\|A(x)\|\le\sum|\widehat g_n|\le117/100\). Unitary telescoping gives the trace-modulus difference at every compatible \(\theta\) at most \(\tfrac{117}{100}mp^2|t|\le E_p\) for the two clocks. This is a direct comparison of the actual return and the bare quantization, not a differentiation surrogate. For \(m=p\) all bare moduli are 1. For \(m=m_*\), proportion \(1/p^2\) has bare modulus \(p\), the rest zero; on the large class use also the universal upper bound \(p\). This gives (2). The explicit bound \(E_p<2\cdot10^{-8}\) follows at \(p=10^{24}\) by monotonicity. The same argument bounds every fixed moment by replacing the exponent 4 by \(2r\) in the two-class comparison. No such approximation is used when proving the long-clock lower floor.

[Exact modular, Burnside and endpoint checks](../../computations/verification/replay_native_bloch_adjacent_moments.py); the phase-gauge calculation and numerical native returns at a resonance appear in the [separate finite cover replay](../../computations/verification/replay_native_equivariant_cocycle_trace.py).
