# A coherent magnetic deck factor for the physical compatible returns

**Registry:** BGS-TRACE-1609.


**Status and scope.** An exact one-body amplitude identity, valid at arbitrary strength and all times, and an unconditional quadratic-time weak-kick law for its scalar factor, uniform in the quantum dimension. It yields fourth-moment lower bounds at each of four finite Heisenberg-band clocks of the *literal* coupling: at $N=41^{33}$, more than $0.52N^2$; at $41^n$, $1\le n\le32$, more than $0.99999N^2$. The moments are over each clock's **full compatible boundary grid**, not the pinned boundary, and not an independent time average. This does not resolve the fixed-coupling high-sector gap or prove fixed-strength asymptotics along $n\to\infty$.

## 1. One coherent factor simultaneously for all deck classes

Use the original ordinary integer midpoint Weyls $W_k$, $k\in\mathbb Z^2$, at odd dimension $N\ge3$ (ordinary-half alias signs are retained), and the native $M=M_N$ with $MW_kM^*=W_{Tk}$ in *unreduced* integer indices. Write
$$
 T=\begin{pmatrix}3&2\\4&3\end{pmatrix},\quad R=T^t,\quad J(h_1,h_2)=(-h_2,h_1),\quad
 W_pW_k=c(p,k)W_{p+k},\qquad e(y)=e^{2\pi i y}.
$$
Thus $W_{-k}=W_k^*$, $|c|=1$, and $W_{Jh}W_kW_{Jh}^*=e(h\cdot k/N)W_k$. The centered native score is
$A(x)=\sum_w g_w e(w\cdot x)W_w$, $g_0=0$, $g_{-w}=\overline{g_w}$, with 32 terms, $\|g\|_1\le117/100$ and $\|w\|_\infty\le9$. A real constant $g_0$ added to the score restores the scalar $e^{im\beta g_0}$ to the amplitudes below, without changing any moment. Write $\beta=Nt$, $B(x)=e^{i\beta A(x)}M$, and $B_m(x)=B(x)B(Rx)\cdots B(R^{m-1}x)$ on $\mathbb T^2$.

Let $D_m=R^m-I$, $\Theta_m=\ker D_m$, $\Delta_m=|\det D_m|$, and choose a fixed integer representative of each $h\in(\mathbb Z/N)^2$. Over $D_mx=h/N$, let $b_h=\operatorname{Tr}(M^mW_{Jh})$ and $p_{h,x}=\operatorname{Tr}(B_m(x)W_{Jh})$. These are complex amplitudes with **specified** lifts; multiplication of $W_{Jh}$ by a scalar phase multiplies both by that same phase. By [TRACE-522, genuine cover](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_native_bloch_higher_moment_floor.md), $|p_{h,x}|$ is the absolute trace of the true compatible return at $\theta=Nx$, and every compatible $\theta$ has exactly $N^2$ lifts in the joint sum. Hence the physical $a_r(N,m;t)$ is the uniform mean of $|p_{h,x}|^{2r}$ over $h$ and the $\Delta_m$ points of its fibre. No coprimality with $\Delta_m$ is needed.

Define on the integer lattice $P_T e_k=e_{Tk}$, $H_Ne_k=\sum_w g_w c(w,k)e_{k+w}$, $S_{N,\beta}=e^{i\beta H_N}P_T$. The scalar magnetic factor is $Z_{N,m}(\beta)=\operatorname{Tr}(S_{N,\beta}^m)$ on the nuclear space below. The exact identities and one-sided consequence are
$$
 \boxed{\quad \frac1{\Delta_m}\sum_{D_mx=h/N}p_{h,x}=Z_{N,m}(\beta)b_h \quad(\text{each }h),\qquad
 a_r(N,m;t)\ \ge\ |Z_{N,m}(Nt)|^{2r}a_r(N,m;0).\quad} \tag{1}
$$
This is conditional coherent proportionality for every deck class, not an assertion that individual absolute values are proportional. In particular $Z_{N,m}$ is the joint coherent overlap $\mathbb E_{h,x}\overline{b_h}p_{h,x}$: by HS orthogonality of the $N^2$ Weyls at every $m$, $N^{-2}\sum_h|b_h|^2=1$. The last inequality uses convexity on each fibre and then the full lift identity; it holds for every integer $r\ge1$ and real $t$.

**Proof.** On $\mathbb C^N$-valued Fourier series consider the **unprojected** one-particle lift
$$
 (\mathscr P_\beta f)(x)=B(x)f(Rx),\quad (\mathscr D_h f)(x)=W_{Jh}f(x-h/N),\quad
 (\mathcal Jg)_k=W_kg_k.
$$
This space and these amplitudes are different from the balanced collectively equivariant adjoint transfer. The ordinary lattice index, not its quantum residue, is essential in the gauge. For the bare step $MW_k=W_{Tk}M$ at base frequency $Tk$; the $w$-summand in the kick moves $k$ to $k+w$ with $W_wW_k=c(w,k)W_{w+k}$. Finally $W_{Jh}W_ke(-h\cdot k/N)=W_kW_{Jh}$. Consequently, exactly,
$$
 \mathcal J^*\mathscr P_\beta\mathcal J=S_{N,\beta}\otimes M,qquad
 \mathcal J^*\mathscr D_h\mathcal J=I\otimes W_{Jh}. \tag{2}
$$
Use the Hilbert norm $\sum w(k)^2\|f_k\|^2$ under a square root, with
$$
 w(k)=\exp((|s(k)|-|u(k)|)/20),\quad
 u(k)=k_1+k_2/\sqrt2,\quad s(k)=k_1-k_2/\sqrt2,\quad\lambda=3+2\sqrt2.
$$
The Fourier gauge remains unitary; one fixed shift $b$ costs at most $e^{(|u(b)|+|s(b)|)/20}$, so $\|H_N\|\le1.17e^{.9}<2.9$. The singular values of $P_T$ are
$e^{-[(\lambda-1)|u(k)|+(1-\lambda^{-1})|s(k)|]/20}$; they are summable. Thus the relevant traces exist at every finite $N,m,\beta$, even for strong real kicks. For a finite polynomial multiplier the diagonal Fourier sum of $\mathscr P_\beta^m\mathscr D_h$ is exactly the conditional left side of (1): at frequency $k$ the integral has factor $e(k\cdot(D_mx-h/N))$. Finite-cover orthogonality gives the uniform mean of the matrix amplitude on $D_mx=h/N$. For the analytic matrix multiplier the same follows by absolute Fourier convergence at each fixed $m,N$ (the integer map $D_m^t$ is injective); scalar weights cancel on every diagonal. Computing the same trace by (2) proves (1).

## 2. Uniform quadratic weak-kick law, with a fully identified native variance

For complex $|\beta|\le10^{-3}$, $S_{N,\beta}$ has a single simple eigenvalue $\Lambda_N(\beta)$ outside $|z|=.975$, analytic through the closed parameter disk. Uniformly in $N,m\ge1$,
$$
 |Z_{N,m}(\beta)-\Lambda_N(\beta)^m|\le4000(.975)^{m-1},\qquad
 \Lambda_N(\beta)=1-\tfrac12\sigma_g^2\beta^2+E_N(\beta),\quad
 |E_N(\beta)|\le\frac{3\cdot10^6|\beta|^3}{1-1000|\beta|} \tag{3}
$$
(the remainder bound is stated inside the open disk). Here $\sigma_g^2=1650797/4000000$ for the native score. In particular as $m\to\infty$, $\beta\to0$ and $m\beta^2\to b\in[0,\infty)$, with arbitrary odd dimensions and real parameters,
$$ Z_{N,m}(\beta)\longrightarrow e^{-\sigma_g^2 b/2},\qquad
 \liminf\frac{a_r(N,m;\beta/N)}{a_r(N,m;0)}\ge e^{-r\sigma_g^2 b} \tag{4}
$$
at fixed $r$. The denominator is positive by the exact $h$-average of $|b_h|^2$.

Indeed the nonzero lattice block of $P_T$ has norm at most
$q=e^{-(1-\lambda^{-1})\sqrt2/20}<.945$, since $|s|+|u|=2\max(|k_1|,|k_2|/\sqrt2)\ge\sqrt2\|k\|_\infty$. The bare zero block is the scalar $1$, with an orthogonal reducing splitting. The perturbation norm is at most $e^{2.9|\beta|}-1<3|\beta|$ for $0<|\beta|\le.001$. On $|z|=.975$ and $|z-1|=.02$, the bare resolvent has norm at most $50$, by the splitting and a Neumann series on the nonzero block. More generally, if $|z|\ge.975$ and $|z-1|>3|\beta|$, then that resolvent times the perturbation has norm below one, since $|z|-q>.03$. Riesz continuity separates the simple eigenvalue, with $|\Lambda_N-1|\le3|\beta|$. All these contour margins extend past the closed parameter disk. The trace norm of $S_{N,\beta}$ is at most $e^{2.9|\beta|}[1+8\sum_{d\ge1}d e^{-.058d}]<4000$ by the same weight ratio and the $8d$ lattice points of sup norm $d$. The trace-class power-sum identity (Lidskii) and the eigenvalue absolute sum bound by the nuclear norm give the first part of (3), without any assumption of normality of the magnetic operator.

The scalar bare eigenvectors are the zero Fourier coefficient on the right and its evaluation functional on the left. The linear eigenvalue coefficient vanishes, and the linear coefficient of its unit-zero-entry eigenvector on all other modes is $(I-P_T|_{k\ne0})^{-1}iH_Ne_0$. Multiplying out the eigenvalue equation at second order gives
$$
 [\beta^2]\Lambda_N
 =-\tfrac12\sum_{w\ne0}|g_w|^2-\sum_{j\ge1}\sum_{w\ne0}\overline{g_{T^jw}}g_w
 =-\tfrac12\sum_{\mathcal O}\left|\sum_{w\in\mathcal O}g_w\right|^2. \tag{5}
$$
The last sum is over *integer* $T^\mathbb Z$ orbits in the nonzero score support, grouping frequencies that belong to the same full orbit. Each correlation sum is real by the paired frequencies $w,-w$. To see why quantum phases do not enter (5), the first step out of zero has $W_w W_0=W_w$ and the final return to zero has $W_{-T^jw}W_{T^jw}=I$. There are no modular wrap returns on the lifted lattice. Formula (5) also gives the score-independent upper bound $\sigma_g^2\le\|g\|_1^2$. Cauchy's coefficient bound on $|\beta|=.001$ with $|\Lambda_N-1|\le.003$ gives the explicit cubic tail in (3).

For a reproducible exact score computation put $r_k=4,2,-2,-1,-1$ for $|k|=0,1,7,6,8$, respectively, zero otherwise. The integer pairs $4000(\Re g_{k,c},\Im g_{k,c})$ are, for $c=0$,
$$ (2000\mathbf1_{|k|=7}+100r_k-400\mathbf1_{k=0},\ 5(r_{k+1}-r_{k-1})), $$
and for $c=\pm1$,
$$ (-3(-1)^k r_k,\ -4c(-1)^k r_k). $$
These are the elementary score expansion in [TRACE-540, exact score replay](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/computations/verification/replay_native_fgr_exact_cyclotomic_probe.py). Only the pairs $(1,-1)\mapsto(1,1)$ and its negative have positive-lag correlation. Indeed $T^2(k,c)=(17k+12c,24k+17c)$ has both coordinates strictly of the same sign and $|24k+17c|\ge7$ on the support. All larger positive iterates stay in the expanding same-sign cone and cannot return to $|c|\le1$. Direct integer sums give $4000^2\sum_w |g_w|^2=6603300$ and $4000^2\sum_w \overline{g_{Tw}}g_w=-56$. This proves the claimed exact strictly positive $\sigma_g^2=(6603300-112)/4000^2$. Equation (4) follows from (3) and $m|\beta|^3\to0$.

## 3. Literal resonance floors, without a pinned inference

For $N=41^n$, $T^5\equiv I\pmod {41}$, so $T^{5N/41}\equiv I\pmod N$ by the binomial theorem and induction. At every multiple $m$ the bare $M^m$ is scalar: in the modular-half Weyl convention the bare normalizer acts exactly by $T$, also obtainable by rephasing the integer Weyls by $(-1)^{k_1k_2}$ since $T\equiv I\pmod2$. Thus $|b_0|=N$, and $b_h=0$ for $h\ne0$. At these clocks $a_r(N,m;0)=N^{2r-2}$. The normalized sector of compatible twists belonging to $h=0$ has physical mass exactly $N^{-2}$ (all lifts of one twist have the same $h$ because $D_m\equiv0\pmod N$). A positive conditional amplitude of order $N$ there suffices for a macroscopic fourth-moment floor, despite its vanishing relative cardinality. A bounded fourth moment at such resonances necessarily requires $|Z_{N,m}|=O(N^{-1/2})$.

Set $t=10^{-80}$ and let $m=(5N/41)j$, $j=11,12,13,14$. For $n=33$ we have $0<\beta<1.667\cdot10^{-27}$ and
$$ m\beta^2\le(70/41)41^{99}10^{-160}<.790526. $$
For $n\le32$ the same maximum is at most $(70/41)41^{96}10^{-160}<.000011471$. At all these strengths (3) gives $\log|\Lambda_N|\ge -.206350\beta^2$ (use $\sigma_g^2/2=.206349625$ and the displayed cubic bound). For $n\ge3$, $m\ge 5\cdot41^2\cdot11=92455$, so the $4000(.975)^{m-1}$ error is below $10^{-900}$. Applying (1) with $r=2$ and taking the fourth power gives
$$ a_2(N,m;10^{-80})>\begin{cases}.52N^2,&n=33,\\ .99999N^2,&3\le n\le32.\end{cases} $$
For $n=1,2$ simply telescope pointwise at real coupling: $\|B_m(x)-M^m\|\le1.17m\beta$ with $m\le(70/41)41^2$. On the $h=0$ fibre, $|p_{0,x}|\ge N(1-1.17m\beta)$, proving the same $.99999N^2$ lower there as well after the physical normalization. The formula (3) would give much sharper finite bounds than these rounded thresholds. No assertion for larger fixed-strength tower levels follows from the quadratic window when $m\beta^2$ grows, and no positive bound at an individual pinned twist follows by choosing a representative in the exceptional sector.
