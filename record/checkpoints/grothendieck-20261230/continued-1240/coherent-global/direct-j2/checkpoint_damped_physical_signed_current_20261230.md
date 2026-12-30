# Non-numbered checkpoint: damped actual physical coupling current (30 Dec 2026)

**Outcome: no wider microscopic stability corridor, no J2 estimate.** This is a calculation of the genuinely signed current and a collision-safe second derivative bound, not a new numbered result. It uses no pair UI, no absolute unmatched-variation deletion, and no eigenphase/velocity independence. Original tower and literal family only: $U=U_N(10^{-80})$, $S(h)=e^{ihA_N/N}U$, physical coupling increment $h/N^2$. Uniform estimates below apply for $|h|\le N^\alpha$, fixed $0<\alpha<1$.

Source anchors (read from clean local repo at 2870caa7ec9d72fa2015bf58594aa726f908e932, no edits there):
- TRACE2463 damping companion `mathematics/fixed-map/native_marked_two_port_ratio_cutoff_companion.md`, SHA256 7b688c7664bfee7251073787dcccb91dafbe19b1ce9de08323fb55cd8d9149e0; full marked equality source SHA b6068d0b09883bbec07dd8822ab54f336fbed11d18aec74f78f8f06f6ac885f1.
- TRACE2383 `native_full_physical_canonical_current_and_symmetric_coupling_stability.md`, SHA c5b0d664344852eb9bd68f9fb55634e48a7e65940c5441cfe309b077c9558a0f, uniform diagonal variance $v_N(h)=N^{-1}\sum_j a_j(h)^2\le C/\log N$.
- TRACE1573 `native_unitary_virial_rank_pressure.md`, SHA 77597b3873011c85603bdf1d8b1d5f5a54199b4bafa207b71373db8de4b0d083, §2 weighted Fejér mass (before and at (7)), §4 acceleration (9). Its dimensionless variable is $s=h/N$ here.
- TRACE2462 `native_two_port_anova_signed_correction_and_resolvent_covariance_elimination.md`, SHA 25f9851195d9d22d328ae195d1628b101982822c758701ea645bb7870fc06638. Its covariance/self-term estimates are at the $N^{-2}$-weighted sums, not the $N^{-1}$ same-label scale.

## 1. Actual bounded positive ratio

Write $S(h)\psi_j=e^{i\theta_j}\psi_j$, $y_j=N\theta_j$ on the circle of length $2\pi N$, and $a_j=\langle\psi_j,A_N\psi_j\rangle$. Integrate the one common origin $u$ with $du/(2\pi N)$. Keep a single fixed positive pair $0<a<b$ and fixed unfolded shift $s$. The genuine ratio is
\[
 Z(u,h)=e^{-Q(u,h)},\quad Q=\sum_j q_N(u+y_j+2\pi s),\quad
 q_N(v)=\int_{b-a}^{b+a} k_{R,N}(v)\,dR,
\]
where
\[
 k_{R,N}(v)=\frac1N\frac{\sinh(R/N)}{\cosh(R/N)-\cos(v/N)}
 =\sum_{\ell\in\mathbb Z}\frac{2R}{R^2+(v+2\pi N\ell)^2}.
\]
This is exactly TRACE2463, with no change of the underlying unitary. Let $F(h)=\int Z(u,h)\,du/(2\pi N)$.

The same calculation below applies to products of fixed positive ratios with arbitrary fixed polynomials in a finite list of *linear spectral fields* $Y_r=\sum_j f_{r,N}(u+y_j)$, taking real/imaginary parts as separate fields. Include each ratio exponent among these fields. It suffices that $|f_{r,N}^{(k)}|\le C k_{R_0,N}$ for $k=0,1,2$ and some fixed reference width $R_0$, allowing fixed shifts. The fixed positive Poisson kernels, fixed smooth screened Cauchy differences and their fixed derivatives satisfy this by the same periodization/comparison. Single-label product kernels are included when they satisfy the stated derivative bounds. No assertion is made for nonsmooth marks or an unscreened conjugate field.

Let $x_0=\sum_j k_{R_0,N}(u+y_j)$. The polynomial-exponential mark is $M(Y)=P(Y)\exp(-\sum Q_i)$, at least one ratio present. Since $|Y_r|\le Cx_0$ and $\sum Q_i\ge c x_0$, its first and second partial derivatives in the field variables satisfy
\[
 |M_r|+|M_{rt}|\le C(1+x_0)^K e^{-c x_0}.
\]
This is where damping is needed for the Hessian, independently of local count moments.

## 2. Signed gradient and collision-safe Hessian

Below $F=(2\pi N)^{-1}\int M\,du$ is viewed as a symmetric smooth function of the actual angular lifts. Write
\[
 b_j=\frac1{2\pi}\int_0^{2\pi N}\sum_r M_r f'_{r,N}(u+y_j)\,du,
 \qquad \partial_{y_j}F=b_j/N.
\]
The exact origin-translation identity is $\sum_j b_j=0$ (integral of $\partial_uM$). The force bound $|b_j|\le C$ and force difference bound
\[
 |b_j-b_k|\le C\min(1,Nx_{jk}),\qquad x_{jk}=\operatorname{dist}(\theta_j-\theta_k,2\pi\mathbb Z),
\]
follow from the uniform $L^1(du)$ norms of kernel derivatives of orders one and two, estimating the change of a translated first derivative by its second derivative norm. The mark coefficients are the **same at the two labels**, not independently sampled.

At simple parameters $y_j'=a_j$ by the actual spectral-flow formula; hence
\[
 F'=N^{-1}\sum_j a_j b_j,\qquad |F'|\le C\sqrt{v_N(h)}\le C/\sqrt{\log N}. \tag{1}
\]
Here the generator trace is centered, but even centering of $a_j$ is not necessary for the inequality because $\sum b_j=0$. No sign of the covariance is known.

For a real mark the angular Hessian $H=\nabla_y^2F$ is symmetric, with entries
\[
 H_{jk}=\frac1{2\pi N}\int
 \big[\sum_{r,t} M_{rt} f'_{r,N}(u+y_j) f'_{t,N}(u+y_k)
 +\mathbf1_{j=k}\sum_r M_r f''_{r,N}(u+y_j)\big]du .
\]
Summing absolute entries over $k$ at fixed $j$, the product term is bounded by $C/N$ times the integral of $\sum_r|f'_{r,N}(u+y_j)|$ times $(1+x_0)^K x_0 e^{-c x_0}$; the diagonal term is bounded by the same prefactor with second derivatives and without $x_0$. These scalar factors have finite global suprema. The derivatives have bounded $L^1$ norm; therefore $\max_j\sum_k|H_{jk}|\le C/N$. In particular $|a^THa|\le C v_N$ without a count assumption.

At every simple parameter let $B_{jk}=\langle\psi_j,A_N\psi_k\rangle$. TRACE1573 (9) with $s=h/N$ gives
\[
 y_j''=\frac1N\sum_{k\ne j}|B_{jk}|^2\cot((\theta_j-\theta_k)/2).
\]
Combine the chain rule with oddness of the cotangent to obtain the exact *signed* second derivative:
\[
 F''=a^THa+\frac1{N^2}\sum_{j<k}|B_{jk}|^2(b_j-b_k)\cot((\theta_j-\theta_k)/2). \tag{2}
\]
Crucially one must not estimate the two acceleration sums separately before taking the force difference. By the force difference bound, the singularity at coincidence cancels: the second term is bounded in absolute value by
\[
 C\int\min(1,(N|x|_{\mathbb T})^{-1})\,d\mu_{A,h}(x),\quad
 \mu_{A,h}=N^{-1}\sum_{j,k}|B_{jk}|^2\delta_{\theta_j-\theta_k}.
\]
TRACE1573 §2 gives $\mu_{A,h}([-w,w])\le C(w+L^{-1})$ for $L\asymp\log N$, including the diagonal atom from its modulated time-average square. This is uniform in the indicated $h$ corridor, since its original $|s|\le b_0$ fixed corridor covers $s=h/N$. Apply it to $|x|\le1/N$ and the shells $2^\ell/N\le |x|\le2^{\ell+1}/N$; the total is bounded by $C(L^{-1}+N^{-1}\log N)$. Thus
\[
 |F''|\le C/\log N. \tag{3}
\]
At fixed N the analytic spectral discriminant is nonzero at the literal pin (TRACE1573 §4, FM-008), so its zeros in a compact real parameter interval are finite. Smooth periodic symmetric spectral fields in $F$ admit smooth/analytic local expressions using analytic eigenbranches of local Hermitian logarithms across collisions. Consequently $F''$ is continuous there and (3) extends from the dense simple parameters; no omitted acceleration singularities or collision atoms. The argument for complex marks uses their real and imaginary parts.

For the single pure ratio there is also an exact relative-current form. Put $Q_a=\sum_j a_j q_N(u+y_j+2\pi s)$, $v=Q_a/Q$, and $J(Q)=1-(1+Q)e^{-Q}$. Since $Q>0$, $J'(Q)=Qe^{-Q}$, and $\partial_h Q=\partial_u Q_a$, two periodic integrations by parts give
\[
 F'=-\mathbb E_u[e^{-Q}\partial_uQ_a]
 =-\mathbb E_u[v Q e^{-Q}\partial_u Q]
 =\mathbb E_u[J(Q)\partial_uv].
\]
Here
\[
 \partial_uv=Q^{-2}\sum_{j,k}(a_j-a_k)q'_{N,j}q_{N,k}.
\]
A scalar common velocity cancels **exactly**. This reformulation does not prove a stronger estimate for the relative velocity covariance.

## 3. First unresolved step, not a new corridor

On segments in the uniform real corridor, (1) gives $|F(h)-F(0)|\le C|h|/\sqrt{\log N}$, and (3) gives
$|[F(h)+F(-h)]/2-F(0)|\le C h^2/\log N$. Both are useful only at the already known scale $h=o(\sqrt{\log N})$. The bounds may be truncated by the fixed global bound on the observable, but this gives no vanishing error at $h\asymp\sqrt N$ or beyond.

The exact obstruction in this attempt is the signed covariance of the **actual relative eigenphase velocity with the microscopic nonlinear force** in (1), or the cancellation between the kinetic and offdiagonal terms in (2). The native logarithmic clock estimates control their absolute sizes at $1/\sqrt{\log N}$ and $1/\log N$ respectively; they do not prove the uniform signed estimates $o(N^{-1/2})$ or $o(N^{-1})$ that would suffice for the endpoint or symmetric comparison respectively, nor an integrated cancellation giving the same outcome. Even replacing the diagonal variance input hypothetically by $O(N^{-1})$ would yield only an $O(1)$ endpoint error at $h\asymp\sqrt N$, not the required signed stability.

TRACE2463 legitimately damps the density tails in fixed-radii ANOVA but explicitly leaves the same-generator-label Gram products and the finer Brownian/score part unresolved; its $o(1)$ errors after $N^{-2}$ normalization of the two-port sums cannot be divided by $1/N$ to infer these missing scales. TRACE1573's wider-corridor integrated crowding pressure is generator-weighted and has a boundary error; it does not yield this microscopic score covariance either. No signed decoupling of eigenphase velocities from the local force is established. No new claim number, no comparator inference, no wider stability or J2 value.
