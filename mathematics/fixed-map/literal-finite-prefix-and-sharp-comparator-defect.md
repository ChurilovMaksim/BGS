# The literal prefix through level 25 and the sharp weak-prefix defect of the compatible comparator

**Registry:** BGS-TRACE-1848. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

Write $P_N(V)=\sum_{1\le m<N/4}|\operatorname{Tr}V^m|^2/m$ and $N=41^n$, $n\ge1$. For the **unchanged literal** $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, the following rigorous finite statements hold:
$$ 12.2<P_N(U_N)/N<14.1\quad(1\le n\le24),\qquad P_N(U_N)/N<264\quad(n=25).\tag{1} $$
The proof does not extrapolate (1) to $n\to\infty$. At zero coupling the full tower has instead a positive limiting constant given explicitly below. In the separate, determinant-, short-trace- and actual-grid-preserving analytic comparisons of TRACE-1829, the same prefix has the sharp asymptotic $P_N(U_b)/(N\log N)\to b/2$. Thus the native weak-prefix condition $o(N\log N)$ is not a consequence of those exact short traces, determinant and off-pin matrices alone. The bound at $n=25$ is intentionally coarse.

## Exact bare energy, not a prime-power random-phase ansatz

Use TRACE-1458's existing exact ordinary metaplectic classification: apart from a global phase, $M_N$ is a permutation consisting of a singleton and eight cycles of each length $L_s=5\cdot41^{s-1}$, $1\le s\le n$. Each trace is the number of fixed positions multiplied by the power of the common unit scalar phase; its squared modulus is therefore exactly the square of that position count. Since the cycle lengths are nested,
$$ |\operatorname{Tr}M_N^m|^2=1+\sum_{s=1}^n (41^{2s}-41^{2s-2})\mathbf1_{L_s\mid m}.\tag{2} $$
Indeed $1+8\sum_{t=1}^s L_t=41^s$. Write $H_t=\sum_{v=1}^t v^{-1}$, $H_0=0$. Reindex (2) by $u=n-s$ to obtain
$$ {P_N(M_N)\over N}={H_{\lceil N/4\rceil-1}\over N}
       +{336\over41}\sum_{u=0}^{n-1}{H_{\lceil41^{u+1}/20\rceil-1}\over41^u}.
                                                                  \tag{3} $$
The $u=0$ term alone is $504/41>12.29$. The harmonic upper bound $H_t\le1+\log t$, $\log41<4$ and $\log(41/20)<0.8$ show that the $u\ge1$ part of the sum before multiplying by $336/41$ is $\le\sum_{u\ge1}41^{-u}(1.8+4u)=0.1475$. Also $H_{\lceil N/4\rceil-1}/N\le(1+\log N)/N\le(1+\log41)/41<0.12$, by monotonicity of $(1+\log x)/x$ for $x>1$ and $\log41<3.8$. Together the stated geometric sum gives $(504/41)+(336/41)(0.1475)+0.12<14$ at every level. At $n\to\infty$ it tends to the infinite series in (3) without the separate first term, numerically $13.33893059909154\ldots$. The series, not the decimal, is its exact specification.

Similarly for $r=e^{-\theta/N}$ and fixed $\theta>0$ the complete bare Abel energy satisfies the exact identity
$$ {1\over N}\sum_{m\ge1}{r^m\over m}|\operatorname{Tr}M_N^m|^2
  ={ -\log(1-r)\over N}+{336\over41}\sum_{u=0}^{n-1}41^{-u}
                 [-\log(1-e^{-5\theta/41^{u+1}})].\tag{4} $$
Thus it also has a finite limiting constant for every real $\theta>0$ (for $\theta=1$ it is about $18.9494993$). The underlying bare spectrum has degeneracies; it is not Sine. Neither (3) nor (4) by itself evaluates the literal action beyond the finite transport range.

## Positive short-band transport at intrinsic resolution

Along the actual unitary path $e^{itN\tau A_N}M_N$, $0\le t\le1$, choose absolutely continuous phase lifts of the endpoints from their original labels. Their velocities at regular times are $N\tau\langle f,A_N f\rangle$ in radians, also bounded at crossings by the compression bound. Equivalently subdivide into local Hermitian logarithms. By the actual finite Fourier bound TRACE-522, every endpoint displacement $\Delta_a$ in radians along this unwrapped matching satisfies
$$ N|\Delta_a|\le\delta=(117/100)N^2\tau. $$
The following proof now uses the linear interpolation of those endpoint displacements, not an assumption of unchanged Floquet basis. The distinct bare teeth are separated by $1/L_n$ of a circle, i.e. $41/5$ units of the $N$-bin grid. At $n\le25$, $\delta<5.098$ in unfolded **radians**, less than one bin width $2\pi$. Each label moves by at most $\delta/(2\pi)<1$ in units of the bin width at every interpolation date. Thus two labels from distinct initial teeth retain circular separation greater than $41/5-2>1$ in those units; they cannot occupy the same $1/N$-circle cell. Let $n_b(t)$ be the current cell counts and $r_\omega$ the bare tooth multiplicities. Then $\sum_b n_b(t)^2\le\sum_\omega r_\omega^2$: each tooth merely divides its labels amongst its own cells. Parseval on the $L_n$ clock and (2) give exactly
$$ \sum_\omega r_\omega^2={1\over L_n}\sum_{m=0}^{L_n-1}|\operatorname{Tr} M^m|^2
 =1+\sum_{s=1}^n{41^{2s}-41^{2s-2}\over L_s}
 =1+8.4(N-1)<9N.\tag{5} $$
This uses squared occupancy, not a nonexistent uniform cap on individual bare multiplicities.

For $F_N(x)=N^{-1}|\sum_{k=0}^{N-1} e(kx)|^2$ and coordinates modulo one, same-bin through adjacent-bin differences cost at most $N$. At cyclic bin distance $d\ge2$, $F_N(x-y)\le N/[4(d-1)^2]$ by $|\sin\pi u|\ge 2\|u\|$. Thus after summing the cyclic offsets their scalar weight sums to at most $3+\pi^2/12<4$. Using $2n_i n_j\le n_i^2+n_j^2$, at every $t$ one has $\sum_{a,b} F_N((\varphi_a(t)-\varphi_b(t))/(2\pi))\le4N\sum_b n_b(t)^2$. For the **real** $\Delta_a$ let $q_m(t)=\sum_a \Delta_a e^{im\varphi_a(t)}$; then $|q_{-m}|=|q_m|$. The positive and negative frequencies in the Fejér expansion and $1-m/N>3/4$ on the tested prefix give
$$ \sum_{1\le m<N/4}|q_m(t)|^2\le\tfrac23\sum_{|m|<N}(1-|m|/N)|q_m(t)|^2
       \le\tfrac23(\delta/N)^2 4N\cdot 9N=24\delta^2 . $$
Since $\partial_t p_m(t)=imq_m(t)$, the squared weighted norm of the derivative is $\sum m|q_m|^2\le6N\delta^2$. Apply the path-length bound to the vector with entries $p_m(t)/\sqrt{mN}$ on the prefix. Its squared derivative norm is at most $6\delta^2$, hence
$$ |\sqrt{P_N(U_N)/N}-\sqrt{P_N(M_N)/N}|\le\sqrt6\,\delta .\tag{6} $$
For $n\le24$, $\delta<0.003033$; for $n=25$, $\delta<5.098$ by direct integer powers of $41$. Use $3.506^2<504/41$, $3.742^2>14$, and $2.45^2>6$ in (6). The resulting first-level-range lower and upper bounds are $(3.506-2.45\cdot0.003033)^2>12.2$ and $(3.742+2.45\cdot0.003033)^2<14.1$. The last-level upper bound is $(3.742+2.45\cdot5.098)^2<264$. This verifies (1) entirely by rational comparisons. No operator norm at Heisenberg time was presumed. At $n=26$ the elementary same-tooth argument fails; the stronger averaged transport at $n=33$ in TRACE-1600 is not a maximum-displacement guarantee and cannot be substituted in (5).

## Exact near-indistinguishable comparator obstruction at the $N\log N$ threshold

Take the already constructed TRACE-1829 $U_b$, $b$ fixed. Apart from a common rotation, its initial comparison is an $N$-clock; $k=\lfloor\sqrt{bN}\rfloor$ consecutive sites are collapsed into a radius $N^{-3}$, and a separate $M\asymp N^{1/3}$-site reserve is moved to match the native logarithmic positive and negative trace prefix and determinant exactly. Use the same comparison cocycle, not a separately designed angular family.

For $b=0$ the prefix sees only the $M$ moved sites, hence $P_N(U_0)\le4M^2(1+\log N)=o(N)$. For $b>0$, first collapse the $k$ sites exactly to their mean; rotation is harmless. For $m<N/k$ each trace differs from zero by $O(k\,m k/N)$ from individual displacements from the old clock, so the total weighted cost there is $O(k^2)$. For $N/k\le m<N/4$, the removed geometric sum is at most $N/(2m)$, whereas the new one has modulus $k$. Consequently the difference of the squared trace from $k^2$ is at most $kN/m+N^2/(4m^2)$, whose total after division by $m$ is $O(k^2)$. The harmonic weight of this upper frequency interval is $\log k+O(1)$. Thus this intermediate model has $P_N=k^2\log k+O(k^2)$. The uncoupling to distinct sites within $N^{-3}$ changes each $m$th trace by $O(kN^{-2})$; the exact-prefix reserve correction changes it by at most $2M$. By the weighted triangle inequality the induced change in prefix energy is at most $O_b((kM+M^2)\log N)=o(N)$ (including that negligible site separation). Therefore
$$ \lim_{n\to\infty}{P_N(U_b)\over N\log N}=b/2\qquad(b\ge0).\tag{7} $$
These nonnative analytic comparators do not preserve the fixed Fourier Hamiltonian or a controlled complex-strip modulus. They show explicitly why the exact native det-everywhere and logarithmic power traces, the common native eigenbasis, all compatible-grid nonzero-twist words, and even the near-indistinguishability of all scalar moment degrees proved for suitable $b$, cannot certify the weak pin-specific prefix by themselves.

## Complete finite prefix at three further isolated levels

At the unchanged literal coupling $\tau=10^{-80}$, the [complete finite prefix refinement](native_finite_harmonic_prefix_through32.md) proves strict two-sided bounds for $P_N(U_N)/N$ at $N=41^{30},41^{31},41^{32}$ respectively: $(13.338930599090,13.338930599206)$, $(13.338930561728,13.338939685110)$, and $(13.337174310083,14.137808192485)$. The proof uses the real paired harmonic kernel, exact primitive Weyl cancellation and a row remainder controlled by the affine occupancy discrepancy of the actual bare comb, without imposing a maximum individual displacement. This is the entire original logarithmic prefix, not the squared-tent raw statistic. It does not fill the intervening levels 26–29, control $n\ge33$, or prove a weak-prefix asymptotic. Prior finite statements and nonnative comparison scope remain unchanged.
