# Signed coherent midpoint energy microscopic local limit in shrinking dephasing corridor

**Registry:** BGS-TRACE-1373.

## Signed coherent midpoint-energy local limit under dephasing {#sec:native-dephased-midpoint-energy-local-limit}

The constant centered kick-basis gap and uniform scalar kick trace estimate permit a signed local limit for a full dephased coherent statistic, including arbitrary free mismatches. This extends the incoherent Markov law but does not approach the unmarked boundary at its critical scale.

::: theorem
[]{#thm:native-dephased-midpoint-energy-local-limit label="thm:native-dephased-midpoint-energy-local-limit"} Let $0\le w<1$, $\delta=1-w^2$, let $t$ be any real common coupling, and define for real $|\lambda|\le\tau N$ $$Q_\lambda X=U_N(t+\lambda/(2N))XU_N(t-\lambda/(2N))^*,
 \qquad F_{\lambda,w}=(D+wE)Q_\lambda,\quad E=I-D,\quad D=D_A .$$ For fixed $c,C>0$ independent of all these parameters, for all sufficiently large $N$, $$\label{eq:native-midpoint-dephased-power}
 \|F_{\lambda,w}^3\|^2\le1-c\delta\min(\lambda^2,1),\qquad
 \|F_{0,w}^2|_{\mathbf1^\perp}\|^2\le1-c\delta .$$ The first is on the full matrix Hilbert space and the second on its traceless part.

For $m\in[aN,bN]$ let the real signed midpoint-energy measure be $$\nu_{N,m,w,t}=
 \frac{1}{\operatorname{Tr}_{HS}F_{0,w}^m}
 \sum_{\mathbf i,\mathbf j}w^{d_{\rm Ham}(\mathbf i,\mathbf j)}
 W_{\mathbf i}\overline{W_{\mathbf j}}e^{iNt(S_{\mathbf i}-S_{\mathbf j})}
 \delta_{(S_{\mathbf i}+S_{\mathbf j})/2},$$ where $S_{\mathbf i}=\sum_j a_{i_j}$ and $d_{\rm Ham}$ is the same-clock Hamming distance. For any fixed $0<\alpha<1/3$ allow variable $w$ with $\delta\ge N^{-\alpha}$, also covering every fixed $w<1$ eventually. Its denominator is $1+O(N^2e^{-c\delta m})>0$. There is a real variance parameter $\sigma^2=\sigma_{N,w,t}^2$ satisfying $c'\delta\le\sigma^2\le C'/\delta$. For bounded real $u$, $$\frac{\operatorname{Tr}_{HS} F_{u/(\sigma\sqrt m),w}^m}
      {\operatorname{Tr}_{HS} F_{0,w}^m}
 \longrightarrow e^{-u^2/2}.$$ Here the literal mean $\operatorname{tr}_N A_N$ is exactly zero for large $N$. For every Schwartz $f$ with Fourier support in $[-\tau,\tau]$, $$\label{eq:native-dephased-midpoint-local-limit}
 \sup_{x\in\mathbb R}
 \left|N\sigma\sqrt m\int f\big(N(E-x\sigma\sqrt m)\big)\,d\nu_{N,m,w,t}(E)
     -\frac{e^{-x^2/2}}{\sqrt{2\pi}}\int f
 \right|\longrightarrow 0.$$ The same holds for bounded integrable continuous $f$ with integrable Fourier transform of the indicated support. Convergence is uniform in the Heisenberg band, real common center $t$, and the stated shrinking dephasing corridor. This is a signed smoothed local limit, not a probability limit or a sharp positive interval estimate for $w>0$.
:::

::: proof
*Proof.* Use normalized Hilbert--Schmidt inner products, so the scalar $I$ is a unit vector; denote its orthogonal projection by $\Pi$. The uniform centered one-step singular bound of $P$ is $\rho<1$. On diagonal matrices the exact compression is $DQ_\lambda D=Z(\lambda)P$, with $Z(\lambda)=\operatorname{diag}(e^{i\lambda a_i})$. Hence for any diagonal $Y$, $$\|E Q_\lambda Y\|^2
 =\|Y\|^2-\|P Y\|^2
 \ge (1-\rho^2)\|(I-\Pi)Y\|^2.$$ Also $Q_\lambda I=Z(\lambda)$, and its centered defect $d(\lambda)=\|(I-\Pi)Z(\lambda)\|_2$ satisfies $d(\lambda)^2\ge c_0\min(\lambda^2,1)$ on $|\lambda|\le\tau N$ by the actual uniform scalar kick trace separation in the incoherent local-limit theorem.

**Uniform three-step loss.** For unit $X_0$ write $X_{j+1}=F_{\lambda,w}X_j$, $e_j=E Q_\lambda X_j$, and $L=\sum_{j=0}^2\|e_j\|^2$. Orthogonal projection and unitarity give the exact identities $$\|X_j\|^2-\|X_{j+1}\|^2=\delta\|e_j\|^2,\qquad
 EX_{j+1}=w e_j,\qquad
 \|X_3\|^2=1-\delta L .$$ In particular $\|DX_1\|^2=1-\|e_0\|^2\ge1-L$. For $j=1,2$ the diagonal emission bound implies $$\sqrt{1-\rho^2}\|(I-\Pi)DX_j\|
 \le\|E Q_\lambda DX_j\|
 \le\|e_j\|+\|EX_j\|\le2\sqrt L .$$ Writing $DX_1=\beta I+y$, we have $\|y\|\le C_\rho\sqrt L$ and $|\beta|\ge1/2$ whenever $L$ is below a fixed small constant. On the second step, $DX_2=Z(\lambda)P DX_1 +D Q_\lambda E X_1$, so its centered part has norm at least $|\beta|d(\lambda)-\rho\|y\|-\sqrt L$. The preceding upper bound at $j=2$ then gives $d(\lambda)\le C\sqrt L$. If $L$ is not small, the same lower bound $L\ge c d(\lambda)^2$ follows from $d(\lambda)\le1$. Thus $\|F_{\lambda,w}^3\|^2\le1-c\delta d(\lambda)^2$, proving the first part of [\[eq:native-midpoint-dephased-power\]](#eq:native-midpoint-dephased-power){reference-type="eqref" reference="eq:native-midpoint-dephased-power"}.

At frequency zero, the scalar and traceless spaces reduce $Q_0,D$ and $F_{0,w}$, with scalar action one. For unit centered $X_0$, put $L_2=\|e_0\|^2+\|e_1\|^2$. Then $DX_1$ is centered and $\|DX_1\|^2\ge1-L_2$. The diagonal emission estimate gives $\sqrt{1-\rho^2}\sqrt{1-L_2}\le\|e_1\|+\|EX_1\|\le\sqrt{2L_2}$ when $L_2\le1$, hence $L_2\ge c_\rho>0$ (also automatic otherwise). Exact two-step loss proves the centered assertion. Iteration with contraction of remainders gives $$\label{eq:native-midpoint-dephased-highfrequency}
 \|F_{\lambda,w}^m\|\le C e^{-c m\delta\min(\lambda^2,1)},\qquad
 \|F_{0,w}^m|_{\mathbf1^\perp}\|\le C e^{-c m\delta}.$$

The exact characteristic identity is important: $D+wE$ at each clock multiplies the output by one for matched labels and by $w$ otherwise. The symmetric coupling shifts add phases $e^{i\lambda S_{\mathbf i}/2}$ and $e^{i\lambda S_{\mathbf j}/2}$ to the source and the conjugated target respectively. Thus the trace is the positive-sign Fourier transform of the actual signed midpoint measure in the theorem, before normalization. Swapping the words conjugates their coefficient and preserves the midpoint energy and mismatch count; the measure is real. At $\lambda=0$ the full trace is $1+O(N^2e^{-c\delta m})$ by the scalar and centered decomposition, so normalization is valid in the corridor. Positivity of the resulting energy measure is not presumed.

**Analytic leading root and variance.** On normalized matrix HS put $\mathcal A=(L_{A_N}+R_{A_N})/2$, bounded selfadjoint. The exact symmetric coupling relation yields $Q_\lambda=e^{i\lambda\mathcal A}Q_0$ and, since $D,E$ commute with $\mathcal A$, $$F_{\lambda,w}=e^{i\lambda\mathcal A}F_{0,w}.$$ This formula defines the analytic extension for complex frequency; it agrees with the physical rectangular evolution on the real axis. Uniformly on a fixed small complex disk, $\|F_{\lambda,w}-F_{0,w}\|\le C|\lambda|$.

Put $B=F_{0,w}|_{\mathbf1^\perp}$. By the two-step gap its resolvent is $O(\delta^{-1})$ on $|z|\ge q_\delta=1-b\delta$ for a sufficiently small fixed $b>0$, by its geometric power series: choose $b$ so that $\sqrt{1-c\delta}/q_\delta^2\le1-c'\delta$. For the full $F_{0,w}$ combine the scalar inverse. On the circles $|z|=q_\delta$ and $|z-1|=b\delta/2$, full resolvent norms are $O(\delta^{-1})$. Neumann perturbation for $|\lambda|\le b'\delta$, fixed sufficiently small $b'$, keeps the circles in the resolvent set. Continuation of their Riesz projection ranks yields one simple analytic eigenvalue $\eta(\lambda)$ in the latter contour, all others in the former. Thus $|\eta-1|\le b\delta/2$, its principal logarithm is $O(\delta)$ on this disk, and $$\label{eq:native-midpoint-dephased-trace-root}
 \operatorname{Tr}_{HS}F_{\lambda,w}^m
     =\eta(\lambda)^m+O(N^2 q_\delta^m).$$ The trace identity uses algebraic eigenvalue powers and no condition numbers.

At first order $\eta'(0)=i\langle I,\mathcal A I\rangle=i\operatorname{tr}_N A_N=0$ for all large $N$. The conjugate-linear HS isometry $JX=X^*$ commutes with $D,E$ and satisfies $JQ_\lambda J=Q_{-\lambda}$ for real $\lambda$, by swapping the couplings. Therefore $\eta(-\lambda)=\overline{\eta(\lambda)}$ and its second logarithmic coefficient is real. Write $\log\eta(\lambda)=-\sigma^2\lambda^2/2+O(\lambda^3)$ near zero. By (1), its real quadratic coefficient gives $\sigma^2\ge c'\delta$; Cauchy's estimate on the fixed-relative disk gives $\sigma^2\le C'/\delta$.

For its exact covariance expression set $v=\mathcal A I=A_N$ centered and $h=(I-B)^{-1}v$. Differentiating the simple eigenrelation with trace normalization gives derivative of the right vector $ih$. The second root derivative therefore gives $$\sigma^2=\|v\|^2+2\sum_{j\ge1}\langle v,B^jv\rangle
          =\|h\|^2-\|Bh\|^2=\delta\|E Q_0h\|^2.$$ The series converges for each positive $\delta$ by the centered power bound; all covariance terms are real since the operators preserve Hermitian matrices. Also with $h_*=(I-B^*)^{-1}v$ one has $\|h_*\|^2-\|B^*h_*\|^2=\sigma^2$ by adjoint inverse symmetry. The exact defect operators on the centered space are $I-B^*B=\delta Q_0^* E Q_0$ and $I-BB^*=\delta E$. Since $Bh=h-v$, $$c\delta\|h\|^2\le\|h\|^2-\|B^2 h\|^2
 \le 3\sigma^2+2\delta\|v\|^2 .$$ Indeed the first norm loss is $\sigma^2$ and the second is $\|(I-B^*B)^{1/2}(h-v)\|^2\le2\sigma^2+2\delta\|v\|^2$. Identical estimates for $h_*,B^*$ give, by $\sigma^2\ge c'\delta$ and bounded $v$, $$\label{eq:native-midpoint-dephased-resolvent-variance}
                     \|h\|+\|h_*\|\le C\sigma/\sqrt\delta.$$

**Variance-scaled scalar Schur remainder.** We use [\[eq:native-midpoint-dephased-resolvent-variance\]](#eq:native-midpoint-dephased-resolvent-variance){reference-type="eqref" reference="eq:native-midpoint-dephased-resolvent-variance"} to obtain the stronger shrinking-strength corridor. Write $F_{\lambda,w}=e^{i\lambda\mathcal A}(\Pi+B)$ in scalar/centered blocks $a,b_1,c_1,D_\lambda$, with row $b_1$ and column $c_1$. Uniform Taylor expansion gives $$\begin{aligned}
 a&=1-\tfrac12\|v\|^2\lambda^2+O(|\lambda|^3),\\
 b_1&=i\lambda v^*B+O_{\rm op}(|\lambda|^2),\\
 c_1&=i\lambda v+O_{\rm op}(|\lambda|^2),\\
 D_\lambda&=B+O_{\rm op}(|\lambda|).
 \end{aligned}$$ Cauchy's bound on the preceding root disk gives $|\eta-1|\le C|\lambda|$ on a smaller disk proportional to $\delta$. Put $R_0=(I-B)^{-1}$ and $\mathcal E_\lambda=(1-\eta)I+D_\lambda-B$, so $\|\mathcal E_\lambda\|\le C|\lambda|$. For $|\lambda|\le c_2\delta$ small enough, $$R=(\eta-D_\lambda)^{-1}
   =(I-R_0\mathcal E_\lambda)^{-1}R_0
   =R_0(I-\mathcal E_\lambda R_0)^{-1},$$ with both Neumann factors of norm at most two. Consequently $\|Rv\|\le2\|h\|$ and $\|v^*BR\|\le2\|v^*BR_0\|
 =2\|h_*-v\|\le C\sigma/\sqrt\delta$. Also $R-R_0=R_0\mathcal E_\lambda R$, yielding $$|v^*B(R-R_0)v|\le C\sigma^2|\lambda|/\delta .$$

The exact scalar Schur equation for the leading root is $\eta=a+b_1 R c_1$. Its quadratic term is $-\lambda^2(\|v\|^2/2+\langle v,Bh\rangle)=-\sigma^2\lambda^2/2$. Replacing $R$ by $R_0$ in the two first-order terms costs $O(\sigma^2|\lambda|^3/\delta)$ by the preceding bound. One higher-order row or column paired with a first-order other costs $O(|\lambda|^3\sigma/\sqrt\delta)$ by the vector resolvent bounds; both higher terms cost $O(|\lambda|^4/\delta)$ by the operator resolvent bound. Each is bounded by $C\sigma^2|\lambda|^3/\delta$ since $\sigma^2\ge c'\delta$ and $|\lambda|\le c_2\delta$. The scalar cubic remainder has the same bound. Consequently $\eta=1-\sigma^2\lambda^2/2+O(\sigma^2|\lambda|^3/\delta)$. The logarithm correction $O(\sigma^4|\lambda|^4)$ is of that same order using $\sigma^2\le C'/\delta$. Thus the strengthened uniform expansion is $$\label{eq:native-midpoint-dephased-log-root}
 \log\eta(\lambda)=-\tfrac12\sigma^2\lambda^2+
                O(\sigma^2|\lambda|^3/\delta),\qquad |\lambda|\le c_2\delta .$$

**Signed microscopic local limit.** For $m\asymp N$, $\delta\ge N^{-\alpha}$ with $\alpha<1/3$, and bounded $u$, put $\lambda=u/(\sigma\sqrt m)$ in [\[eq:native-midpoint-dephased-log-root\]](#eq:native-midpoint-dephased-log-root){reference-type="eqref" reference="eq:native-midpoint-dephased-log-root"}. This is inside the root disk for all large $N$ because $\sigma\ge c\sqrt\delta$. The exponent error is at most $C|u|^3/(\delta\sigma\sqrt m)\le C'|u|^3/(\sqrt m\,\delta^{3/2})=o(1)$. Together with [\[eq:native-midpoint-dephased-trace-root\]](#eq:native-midpoint-dephased-trace-root){reference-type="eqref" reference="eq:native-midpoint-dephased-trace-root"} and the denominator estimate, this gives the standardized characteristic convergence. There is no invocation of a probability weak convergence theorem for the signed measures.

For Fourier inversion, sharpen the small-frequency envelope using [\[eq:native-midpoint-dephased-log-root\]](#eq:native-midpoint-dephased-log-root){reference-type="eqref" reference="eq:native-midpoint-dephased-log-root"}: for $|\lambda|\le c_3\delta$ with smaller fixed $c_3$, its remainder is at most $\sigma^2\lambda^2/4$, hence $|\eta(\lambda)|^m\le e^{-m\sigma^2\lambda^2/4}$. In standardized variable $u=\lambda\sigma\sqrt m$ this is a universal Gaussian envelope and the region width is at least $c\sqrt m\,\delta^{3/2}\to\infty$. At the remaining real frequencies up to $\tau N$, [\[eq:native-midpoint-dephased-highfrequency\]](#eq:native-midpoint-dephased-highfrequency){reference-type="eqref" reference="eq:native-midpoint-dephased-highfrequency"} bounds the trace by $CN^2e^{-c' m\delta^3}$, because $\min(\lambda^2,1)\ge c_3^2\delta^2$. This is negligible even after integration over the standardized Fourier domain of length $O(N\sigma\sqrt m)\le C N^{3/2}\delta^{-1/2}$; indeed $m\delta^3$ grows polynomially for $\alpha<1/3$. The centered spectral remainder $N^2q_\delta^m$ is yet smaller. The denominator is uniformly close to one.

Exact Fourier inversion of the finite signed measure gives $$\begin{split}
 N\sigma\sqrt m\int f(N(E-x\sigma\sqrt m))\,d\nu(E)
 =\frac1{2\pi}\int_{|u|\le\tau N\sigma\sqrt m}
 &\widehat f\!\left(\frac{u}{N\sigma\sqrt m}\right)e^{-iux}\\[-2mm]
 &\cdot\frac{\operatorname{Tr}_{HS}F_{u/(\sigma\sqrt m),w}^m}
 {\operatorname{Tr}_{HS}F_{0,w}^m}\,du .
 \end{split}$$ The uniform Gaussian envelope, integrated high-frequency bound, and compact pointwise characteristic convergence prove convergence of the integrand without the $x$ phase in integrated absolute error to $\widehat f(0)e^{-u^2/2}$. The phase $e^{-iux}$ cannot change that error. Gaussian Fourier integration proves [\[eq:native-dephased-midpoint-local-limit\]](#eq:native-dephased-midpoint-local-limit){reference-type="eqref" reference="eq:native-dephased-midpoint-local-limit"} uniformly over real $x$. All steps apply to integrable compactly supported Fourier transforms as specified; no probability positivity or total variation bound is used. ◻
:::

In this theorem the variance is the actual integrated quantum covariance for the dephased operator rather than a random phase model. Already fixed $w>0$ includes coherent distinct pairs with arbitrary mismatched positions. The shrinking corridor $1-w^2\ge N^{-\alpha}$, $\alpha<1/3$, still suppresses pairs with a fixed positive mismatch density exponentially when $m\asymp N$. It does not reach the critical strength of order $1/N$ or $w=1$ and thus supplies neither a positive sharp interval bound for signed weights nor evaluation of the unrestricted unmarked BGS statistic.
