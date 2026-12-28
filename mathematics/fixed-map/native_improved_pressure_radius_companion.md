# Extending the genuine interior resonance law beyond the half-pressure radius

**Companion to TRACE-2042.** Its unconditional interior determinantal law for the true $d$-port compression of the fixed pinned native map, together with the frozen-one-basis empirical version, holds on an explicitly larger disk using the actual improved pressure-clock theorem TRACE-651 as an additional input. The original pressure-only theorem and its pressure-only obstruction are retained in their original scopes. The improvement here relies on the genuine fixed-map cancellation in TRACE-651, rather than a stronger statement about the Haar frame.

Write $P=P_F(-\phi/2)>0$. Use the actual positive constants $a,b$ of [TRACE-651, §1 (L1) and §5 conclusion](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/physical_native_raw_leclerc_pressure_prefix.md): they are fixed for the present literal kick $\tau=10^{-80}$ and all sufficiently large odd $N$, with
$$
 |q_m|=|\operatorname{Tr}U_N^m|/N\le C N^{-b},
 \qquad 1\le m\le \lfloor (1/P+a)\log N\rfloor.
 \tag{C1}
$$
This is the actual raw pinned trace bound, not a phase-averaged one. The constants need not be numerically large; no claimed numerical value of $a,b$ is required. Put $\beta=\min(b,1/2)$ and define
$$
 u=(1-\beta)/P,\qquad v=1/P+a,\qquad
 R_{\rm imp}=
  \min\left\{
       \exp\left[-P\frac{1/2-\beta}{1-\beta}\right],
       \ \exp\left[-\frac{1}{2(1/P+a)}\right]
       \right\}.
 \tag{C2}
$$
Then $e^{-P/2}<R_{\rm imp}<1$, since $a,\beta>0$ and the strict upper bound follows from the second radius. For any fixed $0<r<R_{\rm imp}$, the deterministic coherent field of TRACE-2042 (4) satisfies the stronger uniform estimate
$$
 \begin{split}
 \sup_{|z|\le r}|C_N(z)|&\le
           C_{r,P,a,b}(1+\log N)N^{-\delta_{\rm imp}(r)},\\
 \delta_{\rm imp}(r)&=
   \min\{1/2,\,-(1/2-\beta)-u\log r,\,-1/2-v\log r\}>0 .
 \end{split}                                                    \tag{C3}
$$
Consequently the true native resonance law in TRACE-2042 (1) holds on the entire open disk $|z|<R_{\rm imp}$ for each fixed $d$ under the same one-pulse preparation, both in law over the pulse and almost surely as the empirical law of its disjoint prepared $d$-frames. This is a strictly improved unconditional disk of genuine resonance universality.

To prove (C3), take $k_0=\lceil u\log N\rceil$ and $k_1=\lfloor v\log N\rfloor$. Since $0<\beta\le1/2$, for all sufficiently large $N$ we have $1<k_0<\lfloor(\log N)/P\rfloor<k_1$. At $1\le m<k_0$ use the absolute pressure bound $|q_m|\le C e^{Pm}/N$ of TRACE-632 §2 (C4), at $k_0\le m\le k_1$ use (C1) with $\beta\le b$, and at $m>k_1$ use only unitarity $|q_m|\le1$. Negative clocks have the same modulus. Thus the series $\sqrt N\sum_{m\ge1}q_{-m}z^{m-1}$ has uniform modulus on that disk at most
$$
 C N^{-1/2}\sum_{m<k_0}e^{Pm}r^{m-1}
 + C N^{1/2-\beta}\sum_{k_0\le m\le k_1} r^{m-1}
 +\sqrt N\sum_{m>k_1} r^{m-1}.
$$
Each sum is geometric. If $e^P r\le1$, the first is $O((1+\log N)N^{-1/2})$ after its prefactor; otherwise it is $O_{P,r}(N^{-1/2+(P+\log r)u})$. Its exponent equals $1/2-\beta+u\log r$, exactly the exponent of the bound for the second sum. The third is $O_r(N^{1/2+v\log r})$. All rounding errors contribute bounded constant factors. The two strictly negative exponent conditions are precisely the two strict radius conditions in (C2). This uses the optimal intersection of the old exponential absolute envelope and the new constant power-saving envelope, whose equality scale is $u\log N$, not the old pressure clock $(\log N)/P$.

All stochastic analytic tightness, coefficient moment comparison, two-frame covariance, frozen empirical tail estimate and genuine determinant zero readout of TRACE-2042 are unchanged: the centered field was already proved convergent on every fixed compact subdisk of $|z|<1$. Substituting (C3) for the old coherent estimate proves the result on the improved disk. The previous pressure-only counterexample is not claimed to obey (C1). No sharpness of (C2) is asserted under the additional native trace input, and no statement at its exact critical circle or at radii tending to one is made. In particular this improvement does not evaluate the still-open Planck-scale joint resonance law of TRACE-2036 or the closed canonical energy.
