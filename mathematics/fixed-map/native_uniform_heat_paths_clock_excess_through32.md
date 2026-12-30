# Uniform microscopic heat paths at all Bragg clocks and the actual native canonical excess through level 32

For normalized unitary Brownian motion $B_t$ with $\mathbb E B_t=e^{-t/2}I$, $f_m(V)=\mathrm{Tr}(V^m)/N$, define $\mu_m(t,U)=P_t f_m(U)$. Both statements below concern the **same path at all times and clocks** within each fixed dimension.

1. For fixed $M_0,\sigma>0$ the whole complex family $f_m(B_tU)$ at integers $1\le m\le M_0N,\ 0\le Nt\le\sigma$, about its deterministic mean surface $\mu_m(t,U)$, concentrates uniformly at scale $O_{M_0,\sigma,K}(\sqrt{\log(2N)/N})$ with exceptional probability $\le C_{M_0,\sigma,K} N^{-K}$ for each $K>0$, uniformly in deterministic $U$. At odd $N$, the mean at $t>0$ is exactly the signed moving-height Blaschke coefficient from TRACE2488, not a phase-independence approximation. This uniformly resolves order-one normalized coherent peaks, not the summed canonical energy of $O(N)$ small modes: an individual degree-$N^{-1/2}$ noise need not disappear after squaring and summing $N$ clocks.

2. At every **actual** $N=41^n$, $1\le n\le32$, on the unchanged zero-character physical family at the literal coupling, take every common time $0\le Nt\le1/200$. Then $P_t V_N(U_N)>4$ throughout. Stronger: for a single genuine Brownian trajectory, with probability **greater than 99%**,
\[
                     \inf_{0\le t\le 1/(200N)} V_N(B_tU_N)>3.                  \tag{1}
\]
The finite Haar mean is $<8/3$. For $2\le n\le32$ the failure bound is explicitly $32(N+1)e^{-N/100}$, and for $n=1$ it is $32(N+1)e^{-2N/3}$. These are probabilities in each fixed verified dimension, not an infinite-tower contradiction or a claim that individual Haar trajectories are always below 3. The common-time, expectation-only result on the later interval $1/50\le Nt\le1/25$ in the preceding packet applies through level 31, not level 32.

## 1. Pathwise spectral transport without a small-radius loss

For two finite spectra with unfolded circular mean transport $W_1$ in circumference $N$, take commuting diagonal representatives $U,M'$ in a common eigenbasis with optimally matched eigenvalues. Irrelevant rotations may only be made simultaneously when comparing spectra; the native/bare pair in TRACE2092 already shares the same phase origin. The trace-norm inequality $\|U-M'\|_1\le 2\pi W_1$ follows by bounding each unit-circle chord by its shortest angular distance. Left-multiplication by **any same unitary** $B$ leaves this trace norm unchanged. Telescoping noncommuting powers inside the trace gives
\[
 |f_m(BU)-f_m(BM')|\le 2\pi(m/N) W_1.                                         \tag{2}
\]
For the actual two prescribed initial matrices a simultaneous joint law of their individual heat observations is obtained by separately conjugating these representative paths: central unitary Brownian motion has the required marginal law and no eigenvectors are assumed shared by the original physical matrices. This gives the same bound on their complex means, at once for every $m,t$; scalar rotations of the bare product used solely for evaluating a modulus cause no problem.

For $t>0$, writing $B=tm$ now for the scalar radial parameter and $\beta_m$ for the physical Blaschke coefficient at radius $e^{-B/(2N)}$, the genuine conditional first-moment formula TRACE2488, Eq. (6) of its Poisson-pair proof, is
\[
 |\mu_m(t,U)|=\frac{|\beta_m|}{2N\sinh(B/(2N))}.                              \tag{3}
\]
This is stronger here than the second-moment inequality alone: the later path argument is centered at a conditional *complex mean*, not at the square root of a second moment.

Use $u=5/41,\ T=uN,\ m=jT,\ j=11,12,13,14$. For the bare $M_N$ the complete multiplicity-eight $T$-gon and the degree-$N/41$ residual in the preceding native fixed-time theorem give, directly before applying any transport loss, for $0<B\le B_j^+=ju/200$, $x_j=uB_j^+$,
\[
 \frac{|\beta_m(M_N)|}{B}\ \ge\
 K_j=(1-B_j^+/82)8u(1-x_j)(1-(j+6)x_j/2)
     \left(1-\tfrac72(j-1)x_j/(1-x_j)\right)-\frac{15}{4\cdot41}.              \tag{4}
\]
For completeness, write the principal power as $[(R-z^T)/(1-Rz^T)]^8$, $R=e^{-Bu/2}$; the remaining inner product has constant modulus $e^{-B/82}$ and every nonconstant coefficient bounded by $1-e^{-B/41}$ by root-rotation averaging and Schwarz. At $jT$ the sum of absolute principal coefficients with smaller index is at most $\sqrt j$. In the principal binomial expansion the first summand has modulus $8(1-R^2)R^{j+6}$ and the next-to-first ratio is $\tfrac72(j-1)(e^{Bu}-1)<1$, decreasing thereafter. Discarding the rest after the second alternating summand and applying the elementary exponential bounds in that proof gives (4), uniform all the way down to $B\downarrow0$.

Since $B/[2N\sinh(B/(2N))]\ge e^{-B/(2N)}\ge1-B_j^+/(2\cdot41)$, apply (2) to the **heat means** in (3), not to their undivided coefficients. With $W=43/1000$, TRACE2092 supplies $W_1<W$ for all $n\le32$, and
\[
 |\mu_{jT}(t,U_N)|\ \ge\ D_j(W)
    :=K_j(1-B_j^+/(2\cdot41))-\tfrac{44}{7}juW.                              \tag{5}
\]
At $t=0$ the inequality extends by continuity. The four exact rational values exceed, respectively, $.48610,.44650,.40633,.36560$. Their weighted square sum exceeds $4.03856>4$. For $W'=39/10^6$ (all $n\le31$), all four $D_j(W')>0.82$. The squared means alone prove the expected canonical claim. In addition
\[
 \sum_{j=11}^{14} w(ju)(D_j(W)-1/20)^2>3.1678,\qquad
 \sum_{j=11}^{14}w(ju)(.82-.36)^2>4.48.                                    \tag{6}
\]
The partner factors need not be real or aligned; these bounds concern the moduli of genuine individual complex means.

## 2. Brownian concentration, with explicit time-grid bookkeeping

The Brownian normalization can be written $dX=i\,dH\,X-X\,dt/2$, with $H$ Hermitian and covariance $\mathbb E[\mathrm{Tr}(A\,dH)\overline{\mathrm{Tr}(C\,dH)}]=N^{-1}\mathrm{Tr}(AC^*)dt$. Thus the real part along any fixed unit phase of the martingale part of $f_m(X)$ has bracket rate at most $(m/N)^2$. More invariantly for $V$ perturbed by $i J V$, its real derivative has norm at most $(m/N)\sqrt N$ on Hermitian Hilbert-Schmidt directions $J$, by cyclicity and Cauchy. Averaging over a future Brownian increment in $P_s f_m$ preserves this derivative bound, since $J$ is merely unitarily conjugated in a left translation. For any deterministic terminal time $t$ the backwards martingale $(P_{t-v}f_m)(X_v)$, $0\le v\le t$, has each real/imaginary bracket $\le(m/N)^2t$. The exponential martingale bound applied in both signs and coordinates therefore gives
\[
 \mathbb P(|f_m(X_t)-\mu_m(t,U)|\ge z)
 \le4\exp[-z^2/(4(m/N)^2t)].                                                    \tag{7}
\]
The same bound with $t$ replaced by $\Delta$ controls the maximum on a time interval of length $\Delta$ of the modulus of the **martingale part increment** of $f_m(X)$; this uses the stopped real martingale inequalities, not marginal independence at different times.

The normalized split-join drift is
$\mathcal L f_m=-\tfrac m2 f_m-\tfrac m2\sum_{j=1}^{m-1}f_jf_{m-j}$.
It follows by differentiating $X^m$ using the above SDE and $dH A\,dH=\mathrm{Tr}(A)I\,dt/N$: each time separation $j$ has $m-j$ ordered pairs, and symmetrizing $j$ with $m-j$ yields the $m/2$ coefficient. Hence its absolute magnitude is at most $m^2/2$, and the absolute variation of the deterministic mean over a mesh step is also bounded by $m^2\Delta/2$.

For the general all-clocks claim, cover $[0,\sigma/N]$ by steps of length $\le N^{-3}$, numbering $O_\sigma(1+N^2)$. At all such grid times and all $m\le M_0N$, apply (7) with $z=D\sqrt{\log(2N)/N}$. The hatched increment on each mesh is at most $z$ with the same exponentially small bound (indeed a stronger one by the shorter time), apart from deterministic drift $O_{M_0}(N^{-1})$. Include the equally small mean drift and sum the $O_{M_0,\sigma}(1+N^3)$ marginal probabilities. Taking $D=D(M_0,\sigma,K)$ large proves the stated uniform rate. The constants do not depend on $U$; every grid calculation is on one actual path, with no union over initial spectra and no interchange with a within-path time average.

For (1) use the $N$ equal steps of length $\Delta=1/(200N^2)$ and the four actual clocks. At their $N+1$ endpoints require complex deviations from the means $<1/40$ and within each step require martingale part increment $<3/200$. For $j=11,\ldots,14$ one has $(m/N)^2\le(70/41)^2<3$, and the drift within a step is at most $3/400$. For $N\ge41$ each endpoint and increment failure probability is at most $4e^{-N/100}$ by (7). Thus the union costs at most $32(N+1)e^{-N/100}$. On the good event, at each actual time the modulus is bounded below using the mean at its left endpoint minus
$1/40+3/200+3/400=19/400<1/20$.
No derivative of the random clock phase or comparison of individual Brownian eigenvalue paths is used. Equation (6) yields (1). For $n\ge2$ the displayed bound is decreasing in $N\ge1681$ and is $<1/100$ already at $N=1681$.

For $n=1$ use instead the sharper $D_j(W')>0.82$ and endpoint/increment tolerances $1/5,\ 3/20$. Each endpoint and increment failure probability is at most $4e^{-2N/3}$ since $(m/N)^2<3$ and $N\ge41$. The total modulus loss $1/5+3/20+3/400<.36$. The resulting failure estimate $32(N+1)e^{-2N/3}$ is below $1/100$ at $N=41$; apply the second part of (6). None of these probabilities supplies an unheated limit along arbitrarily large native levels, an expectation-to-probability conversion for the entire canonical variance at a general starting spectrum, or microscopic Sine universality. The concentration theorem only controls the coherent normalized amplitudes.

**Inputs.** TRACE807 (bare force-free tooth multiplicities), TRACE2092 (unfolded transport), TRACE2488 Eq. (6) (conditional first moment), and the previous exact native common-time benchmark's bare binomial estimate. The stochastic estimates use only the normalized matrix Brownian SDE, the heat-semigroup martingale and the standard real exponential martingale inequality with bracket bound, derived from the positive exponential supermartingale and optional stopping. No external asymptotic universality theorem is imported.
