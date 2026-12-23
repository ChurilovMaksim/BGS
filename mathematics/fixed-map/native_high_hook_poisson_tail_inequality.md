# Native high-hook energy and the microscopic Poisson-square tail

**BGS-TRACE-1053.**

\(U=U_N\) is the original literal unitary, \(q_m=N^{-1}\operatorname{Tr}U^m\) and \(D(u)=\det(I-uU)\). Let \(I_N=\{m:1.505N+C_b<m<1.75N\}\) denote the physical high clock band that is untouched by the grouped uncharged baseline (take any fixed \(C_b\) exceeding the actual \(O_b(1)\) cutoff spill). A smaller or smoothed nonnegative subweight in this band is allowed. All inequalities below are at the actual spectrum, with no comparator. The precise unresolved input is a native high-band hook Gram or, to stably compare finite-deformation hooks to the trace energy, control of a single microscopic Poisson-square tail.

## 1. Exact adjacent character Plancherel and the unresolved coherent direction

For \(Q_m(U;T)=[u^m]D(Tu)/D(u)\) and \(P_m(U;T)=Q_m(U;T)/(1-T)\), at positive m the latter is a polynomial with
\[
 P_m(U;T)=\sum_{j=0}^{\min(m,N)-1}(-T)^j s_{(m-j,1^j)}(U),\qquad
 P_m(U;1)=\operatorname{Tr}U^m.
\]
The evaluation follows either by differentiating \(D(Tu)\) at \(T=1\) or the hook identity. Parseval in T on the unit circle gives the two exact adjacent inventories
\[
 \int|P_m(U;e^{i\theta})|^2\,d\theta
    =\sum_{j<\min(m,N)} |s_{(m-j,1^j)}(U)|^2,
 \quad
 \int|(1-e^{i\theta})P_m(U;e^{i\theta})|^2\,d\theta
    =\sum_{j\le\min(m,N)} |e_j(U)h_{m-j}(U)|^2,
\]
with normalized Haar \(d\theta\). The second follows by multiplying \(D(Tu)\) and \(D(u)^{-1}\), equivalently by the adjacent hook identity \(h_a e_j=s_{(a,1^j)}+s_{(a+1,1^{j-1})}\). The second inventory controls an adjacent difference in the signed hook vector, not its coherent sum at \(T=1\). Cauchy from the first inventory loses the factor \(\min(m,N)\); this is sharp for general coefficient vectors. For \(m>N\) the exact degree relation is \(Q_m+\sum_{j=1}^N(-1)^j e_j Q_{m-j}=0\), with \(e_j=e_N\overline e_{N-j}\). Its coefficients require the actual intermediate exterior characters, not just \(\det U=\det M\) (which follows from \(\operatorname{Tr}A_N=0\)). Nor does the recurrence give a contraction: its unsmoothed characteristic roots are the unit-modulus physical eigenvalues. The logarithmic/quantitative inequality below replaces point evaluation by a single finite-deformation hook direction with an explicit native tail cost.

## 2. Analytic quotient and exact multipliers

Fix \(a>0\), \(0<\eta<a/2\), put \(r=e^{-a/N}\), \(T=e^{\eta/N}\), and write on the unit angular circle
\[
 F_N(z)=D(Trz)/D(rz),\qquad L_N(z)=\log F_N(z)
   =\sum_{m\ge1}\frac{(1-T^m)Nq_m}{m}r^m z^m .
\]
This is the analytic logarithm with zero constant, since both determinant arguments lie inside the unit disk. Coefficients of \(F_N-1\) are \(r^m Q_m(U;T)\). Put \(w_m=w(m/N)\) on \(I_N\) and zero off \(I_N\), and define
\[
 E_{H,N}=\sum_{m\in I_N} w_m|q_m|^2,\qquad
 E_{\mathrm{hook},N}(\eta)=
 \sum_{m\in I_N} w_m
       \frac{(m/N)^2}{(T^m-1)^2}\,|Q_m(U;T)|^2.
\]
Thus exact coefficientwise extraction recovers \(\sqrt{E_{H,N}}\) as the \(\ell^2\) norm of \(L_N\)'s coefficients with multipliers
\[
 S_m=\sqrt{w_m}\,(m/N)\,r^{-m}/(T^m-1).
\]
Replacing \(L_N\) by \(F_N-1\) gives \(\sqrt{E_{\mathrm{hook},N}(\eta)}\) under the *same* multipliers. On the fixed physical band their maximum is \(O_a(\eta^{-1})\), since \(T^m-1\ge\eta m/N\) and \(r^{-m}\le e^{7a/4}\). In terms of the exact hooks, the second mean uses the coherent direction \(\sum_j(-T)^j s_{(m-j,1^j)}\) with scalar factor \((m/N)(T-1)/(T^m-1)\asymp_a N^{-1}\).

For \(|z|=1\), the maximum over a single spectral phase of \(|1-Trz\lambda|/|1-rz\lambda|\) is \((1+Tr)/(1+r)\) (differentiate the squared ratio in the cosine), so \(\Re L_N\le C_a\eta\) uniformly in N and the actual spectrum. Therefore
\[
 |F_N-1-L_N|\le C_a\min(|L_N|^2,|L_N|).
\]
The quadratic bound follows from the integral remainder for \(e^z\); the linear bound for \(|L_N|\ge1\) follows from the uniform upper real part. Also \(\|F_N-1\|_2^2=\|F_N\|_2^2-1\le e^{C_a\eta}-1\), because \(F_N\) has constant term one and \(|F_N|\le e^{C_a\eta}\). This gives an unconditional actual finite-deformation hook bound \(E_{\mathrm{hook},N}(\eta)\ll_a 1/\eta\); it alone does not give a Taylor-at-one bound.

## 3. Quantitative tail transfer on the literal map

Let \(\mu_N=N^{-1}\sum_a\delta_{-\theta_a}\) be the reflected actual empirical phase law (reflection leaves the norms, arc caps and positive square tails unchanged) and \(P_\rho\) the positive Poisson kernel of Haar mean one. Define the positive intensity \(\nu_N=P_{e^{-a/(2N)}}*\mu_N\) at one fixed microscopic scale. Exact differentiation in the logarithmic radial variable gives
\[
 L_N(e^{i\theta})
   =-\int_{a-\eta}^a\sum_{m\ge1} q_m e^{-u m/N}e^{im\theta}\,du
   =-\tfrac{\eta}{2}(A_{N,\eta}+i\mathcal H A_{N,\eta}),
\quad
 A_{N,\eta}=\eta^{-1}\int_{a-\eta}^a(P_{e^{-u/N}}*\mu_N-1)\,du.
\]
Here \(\mathcal H\) is the periodic Hilbert transform with multiplier \(-i\operatorname{sgn}m\). Since \(u\ge a/2\), \(A_{N,\eta}\) is obtained from \(\nu_N-1\) by an average of further Poisson convolutions. Each is a positive Haar-preserving contraction in every \(L^p\).

For \(R\ge2\), split \(\nu_N-1=g_0+g_1\) at \(\nu_N=R\). The bounded part has \(L^\infty=O(R)\), \(L^1=O(1)\) and \(L^4=O(R^{3/4})\); \(\|g_1\|_2^2\le\int_{\{\nu_N>R\}}\nu_N^2\). Propagate both parts through the same average and analytic projection \(I+i\mathcal H\), which is bounded on \(L^2,L^4\). Use
\(\min(|z_0+z_1|^2,|z_0+z_1|)\le C(|z_0|^2+|z_1|)\) (if \(|z_1|\ge |z_0|/2\) use the linear bound, otherwise compare to \(|z_0|\)). Parseval and the high-band multiplier bound now yield
\[
 \boxed{
 \left|\sqrt{E_{H,N}}-\sqrt{E_{\mathrm{hook},N}(\eta)}\right|
 \le C_a\left(\eta R^{3/2}
          +\left[\int_{\{\nu_N>R\}}\nu_N^2\right]^{1/2}\right). }\tag{1}
\]
It is enough that a single native microscopic positive intensity has square-uniform integrability to pass uniformly from the finite-deformation actual hook directions to the physical high trace energy: first choose R large, then \(\eta\) small. A uniform \(L^{2+\varepsilon}\) bound on that intensity is stronger and yields the explicit \(O_{a,\varepsilon}(\eta^{\varepsilon/2})\) root error for \(0<\varepsilon\le2\): apply \(\min(x^2,x)\le x^{1+\varepsilon/2}\) directly to the logarithm and the \(L^{2+\varepsilon}\) Hilbert-transform bound. In particular a genuine native cubic microscopic occupancy theorem of order one would suffice for this comparison, as well as being a relevant improvement in its own right. It would still leave the value of the exact finite-deformation native hook mean to evaluate.

Existing literal-map short prefixes give an unconditional but scale-dependent version. Use the actual Fejér arc cap \(\mu_N(I)\ll_\tau1/\log N\) for arcs of width a fixed multiple of \(1/\log N\), obtained from the native short trace prefix. At fixed \(u\in[a/2,a]\) the complex Cauchy kernel satisfies
\[
 \left|\sum_{m\ge1}q_m e^{-um/N}e^{im\theta}\right|
 \le C_a\int \frac{d\mu_N(\phi)}
                {N^{-1}+\operatorname{dist}_{\mathbb T}(\theta,\phi)}.
\]
The central arc contributes \(O_{a,\tau}(N/\log N)\); successive arcs at distance \(k/\log N\) contribute \(O_{a,\tau}(1/k)\), so the entire sup is \(O_{a,\tau}(N/\log N)\). Its \(L^2\) norm is \(O_{a,\tau}(\sqrt{N/\log N})\): the positive Poisson intensity has mean one and sup \(O(N/\log N)\), and its nonnegative Fourier half is an orthogonal \(L^2\) projection. The same holds for \(L_N/\eta\). In the quadratic nonlinear remainder this yields the stronger native tiny-step transfer
\[
 \left|\sqrt{E_{H,N}}-\sqrt{E_{\mathrm{hook},N}(\eta)}\right|
       \ll_{a,\tau}\eta (N/\log N)^{3/2}.
 \tag{2}
\]
For example \(\eta=N^{-2}\) gives an unconditional \(o(1)\) equality of the two square roots on the true high band. This is a quantitative finite-deformation identity on the actual map, not a new unmarked gain: at such a small deformation the weighted hook direction is too close to the unproved coherent sum. At fixed deformation, replacing the native Fejér cap by a bound for the tail in (1), or directly controlling the exact signed hook Gram in its coherent parameter window, is the discriminating missing input. The original deck/nuclear estimates and the finite degree identity do not currently supply it. No repository edits.

## 4. Scalar averaged determinant tests and the exact missing tail

The same argument permits an alternative measurable form without computing individual hook characters. For fixed \(\eta>0\), let
\[
  \sigma_{N,\eta}=\eta^{-2}\sum_{m\ge1}|Q_m(U;e^{\eta/N})|^2\,\delta_{m/N}.
\]
It is nonnegative, and its Laplace transform at \(2a\) is exactly \(\eta^{-2}(\|F_N\|_2^2-1)\). More explicitly, with \(A^+_{N,\eta}=1+A_{N,\eta}\) the positive radially averaged Poisson intensity of mean one,
\[
 \eta^{-2}(\|F_N\|_2^2-1)
   = \int \frac{e^{-\eta(A^+_{N,\eta}-1)}-1+
                     \eta(A^+_{N,\eta}-1)}{\eta^2}\,d\theta.
\]
For \(0<\eta<a/2\) bounded above by a fixed small constant this is comparable, with fixed positive constants, to
\[
   \int\frac{(A^+_{N,\eta}-1)^2}
                 {1+\eta(A^+_{N,\eta}-1)_+}\,d\theta .
\]
This follows from \(e^{-x}-1+x\asymp x^2/(1+x)\) for \(x\ge0\), and its ordinary quadratic bound for \(-\eta\le x\le0\). The untruncated square has exact Fourier representation \(2\sum_{m\ge1}|q_m|^2e^{-2am/N}[(e^{\eta m/N}-1)/(\eta m/N)]^2\). Thus fixed-\(\eta\) hook determinant norms are literal *truncated Poisson-square tests*; sharp phase clusters are muted by the positive denominator. Controlling the actual scalar determinant-ratio norm for each fixed microscopic radius (hence the Laplace transforms of a nonnegative measure), together with the tail in (1), suffices to control continuous compactly supported high-band tests without approximating every hook entry. For a sharp lower cutoff at \(1.505\), use absence of a limiting atom at that endpoint or an explicit smoothing; the weight there need not vanish. Conversely a nice fixed-\(\eta\) determinant limit by itself may miss escaping square tails. This identity pins down the nonlinear loss rather than assuming it away.
