# Full-frequency diagonal Poisson susceptibility comparison and mesoscopic classical density

**Registry:** BGS-TRACE-1376.

## An all-frequency comparison with the unmarked Poisson susceptibility {#sec:all-frequency-unmarked-poisson}

We give a dimension-free comparison between the susceptibility of actual conditional dephasing and a weighted, unmarked dynamical spectral measure. In particular the comparison does not deteriorate when the dephasing width is at or below $N^{-1}$.

::: theorem
[]{#thm:all-frequency-poisson-comparison label="thm:all-frequency-poisson-comparison"} Let $Q$ be a unitary operator on a finite-dimensional Hilbert space, $D$ an orthogonal projection and $E=I-D$. On a common reducing subspace suppose $\|DQD\|\leq\rho<1$. Put $$F=(D+wE)Q,\qquad 0\leq w<1,\qquad
 \epsilon=1-w,\quad \delta=1-w^2.$$ For $A\in\operatorname{ran}D$ and $|z|=1$, both $I-zF$ and $I-wzQ$ are invertible. Define $$\begin{split}
 H_F(z;A)&=2\Re\langle A,(I-zF)^{-1}A\rangle-\|A\|^2,\\
 S_{Q,w}(z;A)&=\delta\|(I-wzQ)^{-1}A\|^2
  =\int_{\mathbb S^1}\frac{1-w^2}{|1-wzu|^2}\,d\sigma_A(u),
 \end{split}$$ where $\sigma_A$ is the spectral measure of $Q$ against $A$. There are positive constants $c_\rho,C_\rho$, independent of the dimension, $w,z,A$, such that $$c_\rho S_{Q,w}(z;A)\leq H_F(z;A)\leq C_\rho S_{Q,w}(z;A).
 \label{eq:all-frequency-poisson-comparison}$$ The inequalities hold simultaneously as quadratic-form comparisons on the entire diagonal subspace.
:::

::: proof
*Proof.* The exact contraction identity is $$\|v\|^2-\|Fv\|^2=\delta\|EQv\|^2.$$ If $Fv=z^{-1}v$ with $|z|=1$, it gives $EQv=0$, hence $Fv=Qv\in\operatorname{ran}D$ and $v\in\operatorname{ran}D$. The gap for $DQD$ forces $v=0$, proving invertibility in finite dimension. The other inverse exists since $w<1$.

Write $h=(I-zF)^{-1}A$, $r=(I-wzQ)^{-1}$, $x=Dh$, $e=EQh$. Expanding $A=h-zFh$ yields $$H_F(z;A)=\|h\|^2-\|Fh\|^2=\delta\|e\|^2.
 \label{eq:all-frequency-exact-dissipation}$$ Taking the $E$-component of $h=A+zFh$ gives $Eh=wze$. Accordingly $EQx=e-wzEQe$, so $$\sqrt{1-\rho^2}\|x\|\leq\|EQx\|\leq2\|e\|$$ by unitarity of $Q$ and the compressed gap on $x$. Thus $\|h\|\leq C_\rho\|e\|$, also when $w=0$. Using $F=wQ+\epsilon DQ$ gives $rA=h-\epsilon z rDQh$; since $\|r\|\leq1/\epsilon$, $\|rA\|\leq2\|h\|\leq C_\rho\|e\|$. This proves the lower estimate in [\[eq:all-frequency-poisson-comparison\]](#eq:all-frequency-poisson-comparison){reference-type="eqref" reference="eq:all-frequency-poisson-comparison"}.

For the upper estimate consider the diagonal Abel compression $$K=\epsilon z DQrD=\epsilon\sum_{n\geq1}w^{n-1}z^n DQ^nD.$$ There is a constant $\rho_1<1$ depending only on $\rho$ for which $\|K\|\leq\rho_1$, uniformly in $w,z$. For $w\leq1/2$, bound the first summand by $\epsilon\rho$ and the others by their total weight $w$. For $w\geq1/2$, let $X$ be a unit vector in the diagonal subspace and $\sigma_X$ its spectral measure under $Q$. The first moment has modulus at most $\rho$, so $\int |1-zu|^2\,d\sigma_X(u)\geq b:=2(1-\rho)>0$. Since the integrand is at most $4$, the set $|1-zu|^2\geq b/2$ has probability at least $b/8$. The scalar Abel multiplier $g(u)=\epsilon zu/(1-wzu)$ has modulus at most one and on that set satisfies $$|g(u)|^2=\frac{\epsilon^2}{\epsilon^2+w|1-zu|^2}
                 \leq (1+b/4)^{-1}.$$ Consequently $\|KX\|^2\leq\|g(Q)X\|^2\leq 1-(b/8)(1-(1+b/4)^{-1})$. The two regimes prove uniform strict contraction.

The exact factorization $$I-zF=(I-\epsilon zDQr)(I-wzQ)$$ shows $h=r(I-K)^{-1}A$: the inverse of the first factor on the diagonal range agrees with $(I-K)^{-1}$. Since $\|KA\|\leq\epsilon\|rA\|$, one obtains $$\|h\|\leq\|rA\|+\|r(I-K)^{-1}KA\|
              \leq[1+(1-\rho_1)^{-1}]\|rA\|.$$ Apply [\[eq:all-frequency-exact-dissipation\]](#eq:all-frequency-exact-dissipation){reference-type="eqref" reference="eq:all-frequency-exact-dissipation"} to complete the upper bound. ◻
:::

For our literal quantization, let $Q=\operatorname{Ad}U_N(t)$ on normalized Hilbert--Schmidt space, $D$ the projection onto generator eigenbasis diagonals, and restrict to the traceless reducing subspace. Its actual uniform centered one-step singular gap supplies the hypothesis, for all sufficiently large $N$ and every real $t$. The midpoint variance of the partially dephased signed energy law, for the centered generator $A_N$, is exactly $\sigma_{N,w,t}^2=H_F(1;A_N)$. Thus [\[eq:all-frequency-poisson-comparison\]](#eq:all-frequency-poisson-comparison){reference-type="eqref" reference="eq:all-frequency-poisson-comparison"} identifies its scale with that of an unmarked pair-gap susceptibility, even for widths smaller than $1/N$. Explicitly, if $U_N(t)\varphi_j=e^{i\theta_j}\varphi_j$, then $$S_{Q,w}(z;A_N)=\frac1N\sum_{j,k}
 \frac{1-w^2}{|1-wz e^{i(\theta_j-\theta_k)}|^2}
 |\langle\varphi_j,A_N\varphi_k\rangle|^2 .$$ The same holds for every centered diagonal observable. In fact, writing $E_i$ for the rank-one projectors of any orthonormal generator eigenbasis and $D_0$ for the traceless diagonal projection, the trace of the compressed positive Poisson operator $\mathcal P_w(zQ)=\delta(I-wzQ)^{-*}(I-wzQ)^{-1}$ is exactly $$\operatorname{Tr}_{D_0}[D_0\mathcal P_w(zQ)D_0]
 =\sum_{j,k}\frac{1-w^2}{|1-wz e^{i(\theta_j-\theta_k)}|^2}
 \left[\sum_i |\langle\varphi_j,E_i\varphi_j\rangle|
                |\langle\varphi_k,E_i\varphi_k\rangle|
                   -\frac{{\bf1}_{j=k}}{N}\right].$$ The bracket is the squared $D_0$-projection norm of the normalized-Hilbert--Schmidt unit eigenoperator $\sqrt N|\varphi_j\rangle\langle\varphi_k|$, and is nonnegative. The trace is comparable by the same constants to the sum of dephased susceptibilities on an orthonormal basis of $D_0$. This weighted measure is not the unweighted pair-gap measure: in particular a lower bound on individual bracket weights at microscopic gaps is not implied by the theorem.

### The actual mesoscopic density and all-width bounds

The genuine susceptibility of the literal centered generator can be controlled at mesoscopic widths. Write $c(h)=\int g(x)g(F^{-h}x)\,dx$ for its classical autocorrelation. Exponential summability of these correlations and the proved logarithmic-time Weyl calculus give fixed $a,\eta>0$ such that $$c_N(h)=\langle A_N,Q^h A_N\rangle_{2,N}
                   =c(h)+O(N^{-\eta}),\qquad |h|\leq a\log N.
 \label{eq:poisson-logarithmic-egorov-input}$$ These are the classical mixing and Egorov inputs used for the literal parametric kick echo. In particular the previously calibrated physical Green--Kubo variance satisfies $$v=\sum_{h\in\mathbb Z}c(h),\qquad
 \left|v-\frac{1650797}{4000000}\right|<1.3\cdot10^{-40}.$$ Its strict positivity also follows without calibration: $g$ has zero area mean and $g(0,0)=9/10$ on the protected fixed orbit, so it is not a coboundary and the Gibbs variance-zero criterion applies.

::: theorem
[]{#thm:mesoscopic-poisson-density label="thm:mesoscopic-poisson-density"} Let $\mu_N$ be the positive spectral measure of the literal $\operatorname{Ad}U_N(\tau)$ against $A_N$ in radian coordinates. Its limiting classical density relative to normalized Haar is $$f(\theta)=\sum_{h\in\mathbb Z}c(h)e^{-ih\theta},\qquad f(0)=v>0.$$ For $P_w(\theta)=(1-w^2)/|1-we^{i\theta}|^2$, let $M=\lfloor(a/3)\log N\rfloor$, $w=1-\epsilon$. Uniformly in the angle, $$\|\mu_N*P_w-f\|_\infty
 \leq C\{MN^{-\eta}+M^{-1}
       +\epsilon\log(1/\epsilon)+(\epsilon M)^{-1}\},
              \quad M^{-1}\leq\epsilon\leq1/2.
 \label{eq:mesoscopic-true-poisson-density}$$ For every $0<\epsilon\leq1/2$, one has $$\sup_\theta(\mu_N*P_w)(\theta)\leq C(1+(\epsilon M)^{-1}).$$ In particular the weighted unmarked Poisson density converges uniformly at every shrinking width $\epsilon_N\log N\to\infty$. The actual dephased midpoint variance satisfies, for all sufficiently large $N$ and all $0<\epsilon\leq1/2$, $$c\min(1,\epsilon\log N)\leq \sigma_{N,w,\tau}^2
                     \leq C(1+(\epsilon\log N)^{-1}).
 \label{eq:dephased-all-width-log-bounds}$$ Thus it stays in a positive compact interval throughout the full shrinking mesoscopic corridor.
:::

::: proof
*Proof.* The function $f$ is Lipschitz by exponential summability, and nonnegative since the positive spectral measures $\mu_N$ converge weakly to $f(\theta)\,d\theta/(2\pi)$ by [\[eq:poisson-logarithmic-egorov-input\]](#eq:poisson-logarithmic-egorov-input){reference-type="eqref" reference="eq:poisson-logarithmic-egorov-input"} and trigonometric polynomial approximation. All convolutions by densities below use normalized Haar.

Use the positive Fejér kernel $$B_M(x)=M^{-1}\left|\sum_{j=0}^{M-1}e^{ijx}\right|^2,
 \qquad \int B_M=1.$$ Its degree is $M-1$, its coefficients have modulus at most one and $B_M\geq cM$ on $|x|\leq1/M$. By [\[eq:poisson-logarithmic-egorov-input\]](#eq:poisson-logarithmic-egorov-input){reference-type="eqref" reference="eq:poisson-logarithmic-egorov-input"} and summability, $\|\mu_N*B_M\|_\infty\leq C$. Positivity gives a bound $C/M$ for the mass of each arc of length $2/M$; covering yields $C(r+1/M)$ for any arc of length $r$.

The positive Jackson kernel $J_M=B_M^2/\int B_M^2$ has integral one, degree at most $2M-2$, and $$J_M(x)\leq C\min(M,M^{-3}|x|^{-4}),\qquad
                 \int |x|J_M(x)\,\frac{dx}{2\pi}\leq C/M$$ with shortest circle distance $|x|\leq\pi$. Indeed $B_M\leq\min(M,C/(Mx^2))$ by the geometric sum and $\int B_M^2\asymp M$ by Parseval (or its central lower bound and $B_M\leq M$); integrate the displayed bound separately below and above $1/M$. Equation [\[eq:poisson-logarithmic-egorov-input\]](#eq:poisson-logarithmic-egorov-input){reference-type="eqref" reference="eq:poisson-logarithmic-egorov-input"}, $|\widehat J_M|\leq1$, and Lipschitz continuity of $f$ imply $$\|\mu_N*J_M-f\|_\infty\leq C(MN^{-\eta}+M^{-1}).$$ For $0<\epsilon\leq1/2$, direct differentiation of the Poisson kernel gives $$P_w(x)\leq C\epsilon(\epsilon^2+x^2)^{-1},\qquad
 |P_w'(x)|\leq C\epsilon |x|(\epsilon^2+x^2)^{-2}.$$ On either translated shell $k\epsilon\leq |x|\leq(k+1)\epsilon$ up to $\pi$, the bounds are respectively $C/[\epsilon(1+k)^2]$ and $C/[\epsilon^2(1+k)^3]$. Each shell carries $\mu_N$-mass at most $C(\epsilon+1/M)$. Summing the first estimates proves the claimed all-width upper bound. If $\epsilon\geq1/M$, the derivative sum gives $\|(\mu_N*P_w)'\|_\infty\leq C/\epsilon$. Hence an additional convolution by $J_M$ costs at most $C/(\epsilon M)$ in uniform norm. By associativity the latter convolution differs from $f*P_w$ by at most $C(MN^{-\eta}+M^{-1})$. The direct first moment estimate $\int |x|P_w(x)\,dx/(2\pi)\leq C\epsilon\log(1/\epsilon)$ then gives [\[eq:mesoscopic-true-poisson-density\]](#eq:mesoscopic-true-poisson-density){reference-type="eqref" reference="eq:mesoscopic-true-poisson-density"}.

To prove the lower variance bound let $\epsilon_0=C_0/M$ for a sufficiently large fixed $C_0$. By [\[eq:mesoscopic-true-poisson-density\]](#eq:mesoscopic-true-poisson-density){reference-type="eqref" reference="eq:mesoscopic-true-poisson-density"} and $v>0$, $(\mu_N*P_w)(0)\geq v/2$ for $\epsilon_0\leq\epsilon\leq\epsilon_1$, with small fixed $\epsilon_1>0$, all sufficiently large $N$. For $\epsilon_1\leq\epsilon\leq1/2$, positivity and the uniform positive lower bound of $P_w$ give another fixed positive lower bound, since $\|A_N\|_{2,N}^2$ is bounded below. For $0<\epsilon<\epsilon_0$, direct comparison of the exact Poisson denominators gives $$P_{1-\epsilon}(x)\geq c(\epsilon/\epsilon_0)P_{1-\epsilon_0}(x).$$ Indeed the numerator ratio is bounded below by a fixed multiple of $\epsilon/\epsilon_0$, and $\epsilon_0^2+2(1-\epsilon_0)(1-\cos x)\geq
 (1-\epsilon_0)[\epsilon^2+2(1-\epsilon)(1-\cos x)]$. Applying this to the positive spectral measure proves the scale $\epsilon M$ lower bound at the smaller widths. Together with the already proved upper and [\[eq:all-frequency-poisson-comparison\]](#eq:all-frequency-poisson-comparison){reference-type="eqref" reference="eq:all-frequency-poisson-comparison"}, this establishes [\[eq:dephased-all-width-log-bounds\]](#eq:dephased-all-width-log-bounds){reference-type="eqref" reference="eq:dephased-all-width-log-bounds"}. ◻
:::

At Heisenberg width the last bounds improve the crude variance comparability by logarithmic factors, but they do not evaluate the microscopic weighted spectral density or the unweighted pair-gap law. The comparison also need not identify the exact limiting variance constant of the dephased process in the mesoscopic corridor.
