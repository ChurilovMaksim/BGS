# A vanishing raw low-frequency slope forces genuine pair uniform integrability: full weak-plus-pair Lévy retrospection

## Statement

For arbitrary deterministic or random finite $N$-label circular spectra of unfolded circumference $N$, with independent common uniform root, put
$$
q_{m,N}=N^{-1}\operatorname{Tr}U_N^m,\quad
A_{m,N}=\mathbb E|q_{m,N}|^2,\quad
S_N(\eta)=\sum_{1\le m\le\eta N}A_{m,N},\quad
B=\limsup_{\eta\downarrow0}\eta^{-1}\limsup_{N\to\infty}S_N(\eta).
$$
The expectation includes any randomness in the input matrix but no independent origins per trace. Let $X_{N,R}$ be the positive unmarked circular Poisson density at radial height $R>0$ (explicitly below), normalized so that its exact finite mean is one.

**General compactness theorem.** The condition $B=0$ is equivalent to
$$
\limsup_{R\to\infty} R\limsup_{N\to\infty}\mathbb E(X_{N,R}-1)^2=0.
\tag{1}
$$
Either condition forces local square-count uniform integrability for every fixed bounded interval, without first assuming any weak law, stationarity of an auxiliary flow, or count moments. All stationary weak limits have component density one and have vanishing $R$-scaled Poisson variance at broad height; their ordinary pair integrals are true limits. More generally $B<\infty$ suffices for bounded local second counts and component density one, but need not imply their square uniform integrability.

**Full retrospective and forward theorem.** For any bounded nonnegative microscopic times $t_N$, the original rooted arrays converge weakly to unit-density Sine₂ **and** have all local square-count uniform integrability if and only if their full cot-level Lévy outputs at $t_N$ have these same two properties. In particular a genuine fixed-positive microscopic-time output with weak and pair Sine₂ gives the original weak Sine₂ and the ordinary pair uniform integrability needed for the canonical $J_2$ transfer. No separate positive logarithmic energy cap is required.

The proofs use the exact finite quadratic production estimate in the previously maintained \`gauge_free_levy_raw_low_band_slope_conservation.md\`, SHA256 \`5aa4a53887756f27c962c3ceeb01ed0f7bdc6227e2923ee69b70d537788c687e\`, Eqs. (1)–(4), and the all-component full weak semigroup theorem (same exact inputs as the new independent no-large-jump retrospection, source SHA \`4ff73335a6d302a6b8bacd5f4df006193517fd40c0d448a1405570dc2b6e099a\`). The original physical BGS weak-plus-pair conclusion requires establishing an actual premise, which is not established by this theorem.

## 1. Broad Poisson variance and the raw Fourier slope

In unfolded distance $x$ use the positive kernel
$$
k_{N,R}(x)=\frac{1}{N}\frac{1-e^{-2R/N}}
              {|1-e^{-R/N}e^{2\pi i x/N}|^2},
\qquad X_{N,R}(u)=\sum_{j=1}^N k_{N,R}(u-x_j).
$$
For each finite array its uniform-root mean is one. Parseval for its Fourier series gives the exact nonnegative relation
$$
V_N(R):=\mathbb E(X_{N,R}-1)^2
    =2\sum_{m\ge1}e^{-2Rm/N}A_{m,N}.
\tag{2}
$$
In particular for $R=1/\eta$,
$$
S_N(\eta)\le\frac{e^2}{2}V_N(1/\eta).
\tag{3}
$$
This immediately gives one direction of (1). For the converse and for finite $B$, write $S^*(u)=\limsup_N S_N(u)$. If $B$ is finite, then for every $b>B$ there exists a fixed $\eta_0>0$ such that $S^*(u)\le b u$ for all $0<u\le\eta_0$. For $B=0$ the number $b$ can be taken arbitrarily small. For all sufficiently large $N$, $S_N(\eta_0)$ is uniformly bounded.

The shifted Fejér estimate, unchanged under expectation over an arbitrary random input, controls all high clocks by this one fixed low block. Indeed $q_m=\int e^{2\pi i m x/N}d\mu(x)$ with $\mu$ the normalized empirical measure. For any positive integer $K$ and integer $c$,
$$
0\le \sum_{|k|<K}(1-|k|/K)|q_{c+k}|^2
  =\iint e^{2\pi i c(x-y)/N}F_K((x-y)/N)d\mu(x)d\mu(y)
  \le \sum_{|k|<K}(1-|k|/K)|q_k|^2
$$
where $F_K\ge0$ is the usual Fejér kernel; the final inequality is the absolute-value bound under this nonnegative kernel. Taking $K=\lfloor\eta_0N\rfloor$, the right side is at most $1+2S_N(\eta_0)$ after expectation. Any consecutive interval of at most $K$ integer clocks has a midpoint with weights bounded below by a uniform positive constant (for large $K$, at least $1/3$), so the total $A_{m,N}$ mass in every such interval is uniformly bounded for all sufficiently large $N$.

Consequently, for the high part $m>\eta_0N$, the exponential weights in (2) give an upper bound $C_{\eta_0}\sum_{j\ge1}e^{-R j\eta_0}$ for all sufficiently large $N$ (split into consecutive length-$K$ blocks beginning at $K+1$, use $K/N\ge\eta_0/2$). Multiplication by $R$, dimension limsup, then $R\to\infty$ makes this high tail vanish. For the low part, Stieltjes integration by parts of the nondecreasing step function $S_N(u)$ gives
$$
\sum_{1\le m\le\eta_0N}e^{-2Rm/N}A_{m,N}
=e^{-2R\eta_0}S_N(\eta_0)+
 \int_0^{\eta_0}2Re^{-2Ru}S_N(u)\,du.
\tag{4}
$$
For fixed $R$, the integrable dominating function in that integral follows from the uniform $S_N(\eta_0)$ bound. Reverse Fatou for a bounded nonnegative family gives a dimension limsup at most
$$
be^{-2R\eta_0}\eta_0+b\int_0^{\eta_0}2Re^{-2Ru}u\,du\le
be^{-2R\eta_0}\eta_0+\frac{b}{2R}.
$$
Together with the high tail and factor two in (2) this gives
$$
\limsup_{R\to\infty}R\limsup_NV_N(R)\le b.
\tag{5}
$$
Send $b\downarrow B$ (or $b\downarrow0$ if $B=0$). This proves (1) with the orders of limits as stated. In particular finite $B$ gives a finite dimension-limsup variance at every sufficiently large fixed height $R$, with broad variance tending to zero.

## 2. Positive tiling recovers the escaped square-count tails

Fix a window length $a>0$, and choose $R\ge\max(1,2a)$. For all sufficiently large $N$ depending on this fixed $R$, the displayed kernel obeys
$$
k_{N,R}(x)\ge c/R\quad\text{for }|x|\le R
\tag{6}
$$
with an absolute $c>0$: use $1-e^{-2R/N}\ge c_0 R/N$ for $R/N\le1$ and the triangle inequality $|1-e^{-R/N}e^{2\pi i x/N}|\le R/N+2\pi|x|/N$. Choose $M=\lfloor R/a\rfloor$ disjoint half-open intervals of length $a$ within $[-R,R]$, and let $C_j$ be the counts in these intervals relative to the common root. Each has the same count law as $C_a$ by root stationarity, with no independence. Let $K\ge 2R/c$. If some $C_j>K$, positivity and (6) give $X_{N,R}\ge2$. On this event,
$$
(X_{N,R}-1)^2\ge\tfrac14 X_{N,R}^2
 \ge \frac{c^2}{4R^2}\sum_{j=1}^{M} C_j^2{\bf1}_{\{C_j>K\}}.
$$
The last inequality uses the positive sum of disjoint-cell counts before squaring; on the complement the right side is zero. Taking expectation and using $M\ge R/(2a)$ yields the finite uniform bound
$$
\mathbb E C_a^2{\bf1}_{\{C_a>K\}}
 \le \frac{8a}{c^2} R\,V_N(R),\qquad K\ge2R/c.
\tag{7}
$$
For each fixed $R$ take dimension limsup, then $K\to\infty$; under (1), subsequently send $R\to\infty$. This proves the claimed square-count uniform integrability. Any fixed finite initial segment of the array sequence has bounded counts because each finite dimension has exactly $N$ labels, so the limsup criterion indeed yields uniform integrability. In the case $B<\infty$, a single fixed large $R$ in (6) bounds $C_a^2\le c^{-2}R^2 X_{N,R}^2$, providing a uniform local second-moment cap even if (7) does not tend to zero.

For every weak subsequential limit $P$, bounded local first moment uniform integrability follows already from that second-moment cap. It has intensity one. For each fixed $R$, $X_{N,R}$ converges in law to the line field $X_R(\xi)=\int k_R(x)d\xi(x)$ with $k_R(x)=2R/(R^2+4\pi^2x^2)$: fixed-window compact convergence of the kernel and uniform integrable inverse-square first-count tails justify the truncation. Hence $\mathbb E_P (X_R-1)^2\le\liminf_N V_N(R)$ along the chosen weak subsequence. By the stationary ergodic theorem the normalized line Poisson density $X_R$ tends in probability to the invariant component density $\Lambda$ as $R\to\infty$ (the positive decreasing kernel is an average of uniform centered interval densities with mass escaping to broad lengths). If $B<\infty$, (5) gives $V_N(R)$ dimension-limsup tending to zero, so $\Lambda=1$ almost surely. Under $B=0$, (5) further gives the stated vanishing broad line Poisson variance after scaling by $R$. Under the already proved square-count UI, the standard bounded compact factorial test and truncation argument yields ordinary pair convergence to the limiting law. This step neither assumes ergodicity nor claims that intensity-one hyperuniformity alone makes a weak law Sine₂.

## 3. Weak Sine₂ plus pair UI implies zero raw slope

Suppose rooted spectra converge weakly to unit Sine₂ and $C_a^2$ is uniformly integrable for every fixed $a>0$. For each fixed $R$, the same kernel truncation now holds in second moment. In detail the circular and line kernels on the shortest representatives satisfy $k_{N,R}(x)\le C_R/(1+x^2)$ and $k_R(x)\le C_R/(1+x^2)$; this follows from $\sin(\pi|x|/N)\ge2|x|/N$ for $|x|\le N/2$ and the explicit denominator, for all large $N$ at the fixed height. Minkowski over unit intervals bounds the $L^2$ norm of the omitted spatial tail outside $[-D,D]$ by $C_R\sum_{j\ge D-1}(1+j^2)^{-1}$ times the uniform bound on the unit count $L^2$ norm. Root stationarity makes that bound independent of interval location; the finite circle's two terminal partial bins cost no more than complete bins. The Sine₂ limit also has this finite count bound. A continuous compact truncation converges in law, and its square is uniformly integrable by the assumed square UI of the enclosing compact-window count. Therefore
$$
V_N(R)\longrightarrow \operatorname{Var}_{\mathrm{Sine}_2}(X_R).
$$
The Sine₂ determinantal pair formula has structure factor $\min(|u|,1)$ for turns Fourier transform (the Fourier transform of the squared sine kernel is $(1-|u|)_+$), and $\widehat{k_R}(u)=e^{-R|u|}$. Thus the line variance is
$$
\int_{\mathbb R}e^{-2R|u|}\min(|u|,1)\,du
 \le 2\int_0^\infty e^{-2Ru}u\,du=\frac{1}{2R^2}.
\tag{8}
$$
Apply (3) and send $\eta\downarrow0$: $S^*(\eta)\le e^2\eta^2/4$, so $B=0$. In combination with §2, conditional on weak Sine₂, zero raw slope is exactly equivalent to all local square-count uniform integrability. It is not assumed to be equivalent to bounded soft logarithmic energy: (1) needs only a vanishing broad slope, not its integral in height.

## 4. Full Lévy weak-plus-pair equivalence at bounded times

For the auxiliary actual central cot-level microscopic flow, the exact finite quadratic production and drift estimate in the pinned source gives, for any time $t$ and any finite starting array (also after averaging independent random starting arrays),
$$
e^{-4\pi t\eta}S_N^{\rm in}(\eta)
 \le S_N^{\rm out}(\eta)
 \le S_N^{\rm in}(\eta)+\pi e^2 t\eta^2.
\tag{9}
$$
At any $0\le t_N\le T<\infty$ the same comparison with $T$ holds dimensionwise. Divide by $\eta$, take dimension limsup, then $\eta\downarrow0$: the raw slope $B$ (as extended number) is unchanged, and in particular vanishes on one side exactly when it vanishes on the other.

If the actual output at $t_N$ has weak Sine₂, the independently established full ergodic retrospection theorem gives weak Sine₂ for the input, without any count assumption. If the output additionally has square-count UI, §3 gives output $B=0$, (9) gives input $B=0$, and §2 gives input square-count UI. Conversely, if the input has weak Sine₂, the realization-independent full weak semigroup (Sine₂ invariant) gives weak Sine₂ at every fixed time. For bounded varying times, extract a subsequence $t_N\to t\in[0,T]$; the exact finite truncation/time continuity comparison on bounded positive probes used in the retrospective proof identifies the same Sine₂ output, including $t=0$. Thus the entire output sequence has weak Sine₂. Input square UI gives $B=0$ by §3; (9) transfers it, §2 supplies output square UI. This proves both directions with the actual same finite input arrays and flow, not a resampled equilibrium comparison.

Consequently, where the maintained canonical pair-to-$J_2$ transfer applies to the actual original pin, a genuine positive-age output with weak Sine₂ and its local square-count UI suffices for the original canonical pair target. This is strictly a new equivalence of criteria; neither native output weak Sine₂ nor the actual native zero raw slope is proved here. Mere output weak Sine₂, with no pair uniform integrability or zero raw slope, remains insufficient for this strengthened conclusion.

## 5. Two exact scope controls

**Finite nonzero slope is not enough for square UI.** On a unit clock of $N$ labels, replace $k=\lfloor\sqrt N\rfloor$ consecutive labels by $k$ repeated labels at their barycenter, changing no others. The rooted law still tends weakly to the uniformly shifted unit clock, because a fixed local observation window meets any changed label only on a set of roots of length $O(k)$, hence probability $o(1)$. For every fixed $0<\eta<1$, the old clock trace vanishes at $1\le m\le\eta N$. The new trace there equals the collapsed $k$-term phase minus the sum of the $k$ old phases. Over all $1\le m<N$ the latter sum has squared mass at most $Nk$ by discrete Fourier Parseval. Therefore its contribution divided by $N^2$ is $o(1)$ in the entire low prefix, and the cross term tends to zero by Cauchy–Schwarz against the collapsed term, whose squared low-prefix mass tends to $\eta$. Thus $S_N(\eta)\to\eta$ and exactly $B=1$. But a fixed root window of positive length $a$ contains the repeated cluster with probability $a/N$ in large dimensions, so its squared-count tail has liminf at least $a$ for every fixed cutoff. This is a nonnative adverse comparator, not an assertion that the literal BGS has such clusters.

**Zero slope is strictly weaker than bounded soft logarithmic energy.** Let $\delta_N=N^{-1/4}$, and choose a deterministic circular spectrum by the inverse distribution map of the strictly positive smooth density $1+\delta_N\cos(2\pi y)$ on the turn circle: $y_j=F_N^{-1}(j/N)$, $0\le j<N$. Its consecutive unfolded gaps lie between $(1+\delta_N)^{-1}$ and $(1-\delta_N)^{-1}$, including the wrap gap. Thus they tend uniformly to one; the independent common root sees the uniformly shifted unit clock in the weak limit, and local counts are uniformly bounded. More explicitly, on each fixed observation window consecutive distances differ from the unit clock's by $O_D(\delta_N)$; the root's position within its chosen gap has asymptotically uniform point-offset distribution because each gap length tends uniformly to one. The compact-truncation second-moment argument of §3 applies to this weak clock limit (not Sine) and its broad line Poisson variance is $2\sum_{j\ge1}e^{-2Rj}=O(e^{-2R})$ by Poisson periodization over unit lattice. Equation (3) then gives $B=0$. On the other hand $q_{1,N}=\delta_N/2+O(N^{-1})$ by the ordinary Lipschitz Riemann sum for $e^{2\pi i F_N^{-1}(u)}$ (uniform Lipschitz bound since $F'_N\ge1-\delta_N$), whose integral against $du$ is exactly $\delta_N/2$. Consequently for each fixed $s>0$ the positive soft log-trace series obeys
$$
N^{-1}\sum_{m\ge1}\frac{e^{-2sm/N}}m|p_m|^2
  \ge N e^{-2s/N}|q_{1,N}|^2\sim \tfrac14\sqrt N\to\infty .
$$
This gives an exact nonnative separation of the new weak-plus-pair slope criterion from the earlier stronger soft energy cap, without changing any random-origin convention.
