# The sharp single-positive-window mean/variance tradeoff outside a blind physical interval

**Problem.** The complete native energy \(V(h)=\sum_m w(m/N)|N^{-1}\operatorname{Tr}[(e^{ihA_N/N}U_N)^m]|^2\) is nonnegative. One may measure its mean and variance using **one** positive law, without observing the literal center \(h=0\) or any point in \(|h|<R\). There is an exact competition between extracting an upper bound from the mean alone, and controlling the entire pin from the variance. The best laws for these two jobs are not the same. We give their **whole optimal frontier**, sharp already for nonnegative energies, and a strictly exterior, compact continuous native protocol. No value of either physical moment is assumed known or computed below.

Fix \(A,R>0\). The ambient class \(\mathcal E_A\) consists of energies \(E(h)=\sum_j c_j|f_j(h)|^2\), \(c_j\ge0\), where each \(f_j\) is a finite complex exponential polynomial with real frequencies in an interval of length at most \(2A\). Each interval can be separately centered by a unit-modulus modulation. Write \(P\) for a probability supported on \(|h|\ge R\). The two constants to be minimized in the **same experiment** are
\[
 E(0)\le K\,P E,\qquad |E(0)-P E|\le C\,\operatorname{SD}_P(E)\qquad(E\in\mathcal E_A).       \tag{1}
\]
Set \(D=2A,\ T=\cosh(DR),\ M=(T+1)/2=\cosh^2(AR)\). For every \(P\) there exists a number \(0\le\theta\le1\), specified in the proof, such that necessarily
\[
 K\ge K_\theta=\frac{M}{\theta},\qquad
 C\ge C_\theta=\frac{M-\theta}{\sqrt{\theta(1-\theta)}} .                 \tag{2}
\]
Here \(K_0=+\infty\) and \(C_0=C_1=+\infty\). For every \(0<\theta<1\) a **single explicit positive law** attains both bounds exactly, and at \(\theta=1\) the mean-optimal law attains \(K_1=M\) but has no finite centered-variance bound. Therefore the nondominated tradeoff is the segment \(M/T\le\theta\le1\) of (2), where the last endpoint is understood in the extended sense. The variance-optimal extreme has \((K,C)=(T,\sinh(DR))\); the mean-optimal constant alone is \(\cosh^2(AR)\). These are universal constants for the stated nonnegative function class, **not** predictions of the optimal constants for a fixed native curve.

## Exact positive samplers and two nonnegative extremizers

Use the explicit optimum \(\mu_{D,R}=M P_e-(M-1)P_o\) of the [blind interval theorem](native_sharp_exterior_coupling_pin_and_unilateral_barrier.md). Its sample nodes are \(\pm\sqrt{R^2+(j\pi/D)^2}\), with positive Jordan coefficients at even \(j\) (including zero) and negative ones at odd \(j\). Normalize the two parts to the probabilities \(P_e,P_o\). Their supports are disjoint, and the Fourier transform of \(\mu_{D,R}\) is identically one on \([-D,D]\). Every energy in (1) is a finite polynomial in this scalar band. For \(0<\theta<1\) take \(P_\theta=\theta P_e+(1-\theta)P_o\). Its evaluation density \(r=d\mu_{D,R}/dP_\theta\) equals \(M/\theta\) on the even part and \(-(M-1)/(1-\theta)\) on the odd part. Thus \(P_\theta r=1\) and
\[
 \operatorname{Var}_{P_\theta}r=M^2/\theta+(M-1)^2/(1-\theta)-1
                              =(M-\theta)^2/[\theta(1-\theta)].
\]
Positivity of \(E\) gives \(E(0)\le (M/\theta)P_\theta E\); centered Cauchy for \((r-1)(E-P_\theta E)\) gives the second bound. For \(P_e\) alone use \(E(0)\le M P_eE\). No relation between neighboring levels or different clocks is assumed.

For the joint lower bounds let
\[
 \phi_b(h)=\frac{\cos(b\sqrt{h^2-R^2})}{\cosh(bR)} .
\]
The exterior theorem's positive wave-Picard representation proves \(\phi_b\) is the transform of a symmetric **probability** \(\rho_b\) on \([-b,b]\). On \(|h|\ge R\), \(Z=T\phi_D(h)=\cos(D\sqrt{h^2-R^2})\in[-1,1]\). Define \(\theta=(1+PZ)/2\). Doubling the angle gives the pointwise identity \(\phi_A(h)^2=(1+Z)/(2M)\). The energy \(E_1=|\phi_A|^2\) therefore has \(E_1(0)=1\), \(P E_1=\theta/M\). Meanwhile \(E_2=1+\phi_D\) has \(E_2(0)=2\), \(P E_2=1+(2\theta-1)/T\). Its variance is at most \(4\theta(1-\theta)/T^2\), since \(Z^2\le1\) on the exterior. These two **nonnegative** witnesses give (2) for the *same* \(\theta\). If \(\theta=0\) or \(1\), the second witness has zero variance but differs from the pin; if \(\theta=0\) the first has zero mean but positive pin.

Although \(\rho_b\) need not be finitely supported, both tests belong to the relevant bounded closure of \(\mathcal E_A\) for **each** \(P\). Approximate \(\rho_A\) by finite probability laws on \([-A,A]\): their characteristic functions are bounded by one and converge pointwise, giving the first test by taking absolute squares. For the second use
\[
       1+\phi_D(h)=\tfrac12\int |1+e^{ith}|^2\,d\rho_D(t).
\]
Each squared two-term amplitude fits an interval of length \(|t|\le 2A\). Finite positive approximations converge boundedly at the pin and in \(L^2(P)\). Thus using these tests does not silently enlarge the optimization to arbitrary signed observables or require uniform approximation on an unbounded line. For \(P_\theta\), the random variable \(Z\) equals \(+1\) on its even nodes and \(-1\) on odd nodes. Hence both lower bounds actually saturate as limits in this nonnegative class. Differentiating \((M-p)^2/[p(1-p)]\) gives the sign of \((2M-1)p-M\) for \(0<p<1\), whereas \(M/p\) decreases strictly. This proves the claimed Pareto segment and its minimum at \(p=M/T\). Conditioning on, or replacing, a mean-optimal sample by the variance-optimal one would generally change its answer.

## One compact, continuous positive physical experiment

Use \(2A\ge(7/4)\sup_N\Delta_{A_N}\) with \(\Delta_{A_N}=\lambda_{\max}-\lambda_{\min}\); hence the full energy is in the ambient square class, including every date. For fixed \(0<\theta<1\), desired tolerance \(\eta>0\), and exponent \(s>0\), there are absolutely continuous **single probabilities** \(P_{\theta,N}\), entirely supported on \(R\le|h|\le c_{\theta,\eta,s,A,R}\log N\), for which
\[
 \begin{split}
 V(0)&\le(K_\theta+\eta) P_{\theta,N}V+O(N^{-s}),\\
 |V(0)-P_{\theta,N}V|&\le(C_\theta+\eta)\operatorname{SD}_{P_{\theta,N}}(V)+O(N^{-s}).
 \end{split}                                                           \tag{3}
\]
To prove this, choose the exterior theorem's compact real signed reproducer with scalar band \(D\), total mass one, variation at most \(T+\epsilon\) and native absolute error \(O(N^{-s})\). This is obtained there by slightly enlarging the Fourier band, averaging the exclusion radius, multiplying by an even sinc-power and truncating. Write its Jordan masses as \(M_N,M_N-1\), where \(M_N\le M+\epsilon/2\) and both are bounded away from zero. Form \(P_{\theta,N}\) by mixing their normalized laws with weights \(\theta,1-\theta\). Repeat the same finite two-value density argument with \(M_N\) in place of \(M\): the signed estimator's discrepancy from \(V(0)\) is additive and at most \(O(N^{-s})\), not multiplied by an unknown variance. Choose \(\epsilon\) small relative to \(\theta,\eta\), proving both lines of (3) for the identical positive sampling distribution. One may alternatively drop the compact cutoff for a dimension-independent absolutely continuous law, with constants arbitrarily close and no additive errors. At \(\theta=1\) the upper-mean line remains valid alone. If the single remote mean tends to \(8/3\) and its **actual variance over that same physical parameter** tends to zero, the literal complete statistic tends to \(8/3\). The variance involves the complete two-clock four-word mean, not a product of marginal readings.

The compact construction applies also to the narrower scalar band \(D>(7/4)d_c\) proved by the physical pressure cutoff: the signed reproducer then incurs the smaller of the two error exponents from approximation and truncation. For this application the filtered polynomial itself need not be positive: the bound uses the approximate *signed relation between actual nonnegative readings* and then positivity of \(V\) only. No minimax optimality for that pressure-filtered physical subclass is implied. Physical displacements in (3) are \(h/N^2\), so all observations miss an entire chosen central neighborhood in the natural parameter. This is a true fixed-family mean/variance criterion and a sharp ambient tradeoff, not a proof of either required mean or the signed BGS remainder.
