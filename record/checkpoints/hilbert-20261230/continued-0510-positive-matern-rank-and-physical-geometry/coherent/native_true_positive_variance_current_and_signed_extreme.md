# The actual positive physical variance: one signed shore, the current, and a negative extreme

Let \(N=41^n\), \(\tau=10^{-80}\), \(x=N^2\tau+s\), and use the literal \(A_N,M_N\) and \(U_N=e^{iN\tau A_N}M_N\). Set
\[
 F(s)=\sum_m w(m/N)\left|\operatorname{tr}_N[(e^{is A_N/N}U_N)^m]\right|^2,\qquad
 p_a(h)=\frac{2a^3}{\pi(a^2+h^2)^2},\qquad C_a(h)=\frac{a}{\pi(a^2+h^2)} .
\]
Here \(w(t)=16(1-4|t-3/2|)_+^2\), and \(a>0\). Write \(P_aF(s)=\int F(s+h)p_a(h)\,dh\), with the same convention for \(C_aF\). A parameter increment \(h\) means a strength increment \(h/N^2\). The variance below uses **one** common \(h\) for the complete energy and its square. In particular it retains correlations between every pair of dates. No ensemble, independent phases, microscopic hypothesis, or restricted clock sample is used.

## A positive, exact two-part criterion at fixed width

By expanding the genuine cyclic words in an eigenbasis of \(A_N\), group the equal frequency differences, with coefficients **summed before taking any absolute value**:
\[
 F(s+h)=\sum_{\gamma\in\Gamma}d_\gamma e^{ih\gamma},\qquad
 d_\gamma=c_\gamma e^{ix\gamma},\qquad c_{-\gamma}=\overline{c_\gamma}.
\]
The finite coefficients and real frequencies are algebraic before the factor \(e^{ix\gamma}\); \(\Gamma\subset[-\Omega,\Omega]\), where \(\Omega=m_*(\lambda_{\max}-\lambda_{\min})/N>0\) and \(m_*\) is the largest clock of positive weight. Its unique two extreme words give \(c_\Omega\ne0\) by [TRACE969](native_canonical_kick_tangent.md), using FM-008. The range \(\Omega\) is uniformly bounded because the generator has uniformly bounded norm. The zero coefficient has no role in the variance. Put
\[
 I_{a,s}(t)=\sum_{\gamma>t}d_\gamma(\gamma-t)e^{-a(\gamma-t)}\quad (0\le t\le\Omega).
\]
Then the following identity holds exactly at every dimension and real center:
\[
 \operatorname{Var}_{p_a}F(s+h)
 =a^2\big| (C_a F)'(s)\big|^2+
             8a^3\int_0^\Omega |I_{a,s}(t)|^2\,dt.                        \tag{1}
\]
Thus at fixed \(a\), vanishing of the actual four-word variance is equivalent to vanishing of the Cauchy-smoothed scalar current **and** the \(L^2\) norm of this one positive-frequency signed tail. It is not equivalent to deleting all signs in the kick expansion. If \(g_N=\Omega-\max(\{0\}\cup(\Gamma\cap(0,\Omega)))\), then the second term alone is at least \(8a^3|c_\Omega|^2\int_0^{g_N}u^2e^{-2au}\,du>0\). This exact finite lower bound has no asserted dimension-uniform size.

**Proof.** The Fourier transforms, in angular-frequency convention, are \(k(u)=(1+a|u|)e^{-a|u|}\) and \(e^{-a|u|}\) respectively, by the Poisson formula and \(p_a=C_a-a\partial_a C_a\). The variance Gram is \(k(u-v)-k(u)k(v)\), not \(k(u+v)\) used without conjugating the second coefficient. Subtract the derivative Gram \(a^2uv\,e^{-a(|u|+|v|)}\). For opposite signs or a zero argument the remainder vanishes. For equal signs, with \(r=|u|,\ d=|v|\), it equals
\[
 4a^3\int_0^{\min(r,d)}(r-t)(d-t)e^{-a(r+d-2t)}\,dt.                   \tag{2}
\]
For \(r\le d\), multiply by \(e^{a(r+d)}\): an antiderivative of \(4a^3(r-t)(d-t)e^{2at}\) is \(e^{2at}[2a^2(r-t)(d-t)+a(r+d-2t)+1]\). The two endpoints give exactly the asserted difference. Sum against \(d_u\overline{d_v}\). The derivative part is \(a^2|\sum i u d_u e^{-a|u|}|^2\); the two same-sign shores are conjugate and have equal squared norm. This proves (1), including its factors. This triangular identity is related to the classical order-two state-space description of the Matérn kernel ([Hartikainen and Särkkä](https://users.aalto.fi/~ssarkka/pub/gp-ts-kfrts.pdf)); the elementary calculation here is deterministic on the **actual grouped words**, not a Gaussian assumption.

There is also a separate sufficient *positive-current* experiment:
\[
       a^2|(C_a F)'(s)|^2\ \le\ \operatorname{Var}_{p_a}F(s+h)\
                  \le\ a^2 C_a(|F'|^2)(s).                             \tag{3}
\]
For the upper bound write the covariance using two iid copies of the single parameter, and integrate the derivatives between their endpoints. Its symmetric positive kernel is \(H(\min(u,v))[1-H(\max(u,v))]\), where \(H\) is the distribution function of \(p_a\). Its row integral is \(\int_u^\infty t p_a(t)\,dt=a^2 C_a(u)\) (integration by parts, using zero mean). Apply \(2|zw|\le |z|^2+|w|^2\) under this kernel. All interchanges are absolute for the bounded derivative of this finite polynomial, since the total kernel mass is \(a^2\). The prefactor is exact for a real affine test. In particular a vanishing single Cauchy-weighted positive derivative energy is sufficient for fixed-width absolute concentration. It is not assumed to vanish.

## Absolute variance and the nonlocal cubic response

Let \(T\asymp\log N\) be the safe Ehrenfest time, \(L\asymp\log N\) the native short frame, \(S=\sqrt T\), \(K=N/L\). Use the established genuine [full physical current and strip](native_full_physical_canonical_current_and_symmetric_coupling_stability.md), which gives \(|F^{(j)}|\le C_j K/S^j\) for each fixed \(j\) on \(|s|\le N^{\alpha'}\) for every fixed \(\alpha'<1\), and \(|F'|^2\le C(K/S^2)F\). The global elementary real-axis bound is \(F\le C N\). For \(0<\alpha<1,\ |s|\le N^\alpha,\ 0<a\le S\), write \(\rho=a/S\), \(D=F'(s)\), \(E=F''(s)\). Let \(\mathcal S B(h)=[B(h)+B(-h)]/2\), \(\Delta(h)=F(s+h)-F(s)\). Define the two convergent, generally nonlocal coefficients
\[
 B_1=\frac{2}{\pi}\int_{\mathbb R}\frac{\mathcal S\Delta(h)-Eh^2/2}{h^4}\,dh,\qquad
 B_2=\frac{2}{\pi}\int_{\mathbb R}\frac{\mathcal S[\Delta^2](h)-D^2h^2}{h^4}\,dh.
\]
Then, uniformly without count uniform integrability,
\[
 \begin{split}
 P_aF(s)&=F(s)+a^2E/2+a^3B_1+O(K\rho^4),\\
 \operatorname{Var}_{p_a}F(s+h)&=a^2 D^2+a^3 B_2+O(K^2\rho^4),\\
 |B_j|&\le C K^j/S^3\quad(j=1,2),\\
 \|\Delta(h)-hD\|_{L^2(p_a)}&\le C K\rho^{3/2}. 
 \end{split}                                                           \tag{4}
\]
At a real critical point \(D=0\) the cubic variance coefficient is strictly positive by nonconstancy. No such point is presumed to be the literal algebraic center. No third absolute moment of \(p_a\) exists.

**Proof.** Fix \(\alpha<\alpha'<1\); set \(H_N=N^{\alpha'}/2\) and take \(N\) large. For \(|h|\le S\) the numerators in \(B_j\) are bounded by \(C K^j(h/S)^4\): Taylor through order three for \(F\), and the quadratic cross term in \(\Delta^2\) at order three is odd. For \(S<|h|\le H_N\) they are bounded by \(C K^j(1+h^2/S^2)\); for larger \(|h|\), replace the constant \(K^j\) in this last bound by \(C N^j\), retaining \(K^j h^2/S^2\) for the quadratic. These estimates give the bounds on \(B_j\), since \(N^j/H_N^3=o(K^j/S^3)\). The zeroth and second moments of \(p_a\) are 1 and \(a^2\). After removing the indicated quadratic, replacing \((h^2+a^2)^{-2}\) by \(h^{-4}\) under the integral costs \(O(K^j a/S^4)\) before multiplying by \(2a^3/\pi\): their difference is at most \(h^{-4}\min(1,2a^2/h^2)\). Split at \(a,S,H_N\); past \(H_N\) use \(N^j/H_N^5=o(K^j/S^5)\). This yields the mean line and the second moment about \(F(s)\). Its squared centering correction is \(O(K^2\rho^4)\). Finally \(|\Delta-hD|\le C K h^2/S^2\) inside \(S\); outside, use the same local/global pairing and \(\int_{|h|\le S}h^4p_a\le C a^3S,\ \int_{|h|>S}h^2p_a\le C a^3/S\). This proves the last line.

At fixed \(a\), (4) gives the unconditional upper bound \(O_a(N^2/\log^3 N)\) on the *absolute* variance and an additive error \(O_a(N^2/\log^{7/2} N)\) to the current-square term alone. These budgets grow; they are not relative asymptotics even though the actual finite tangent at \(s=0\) is nonzero. The unconditional variance tends to zero for \(a=o(S/K)\); if \(F(s)=O(1)\), the current bound above improves the sufficient width to \(a=o(S K^{-2/3})\). Neither shrinking-width conclusion proves concentration at fixed width or the value of the mean. Identities (1) and (3) give concrete additional conditions for fixed width, not an evaluation of them.

## Two algebraically independent full measurements at the same positive width

At any real algebraic \(x=N^2\tau+s\ne0\) and any real algebraic \(a>0\), the two real numbers \(P_aF(s)\) and \(\operatorname{Var}_{p_a}F(s+h)\) are algebraically independent over \(\overline{\mathbb Q}\). This includes \(s=0\) at each literal \(N\). The statement concerns the **same width and center**, not multiple means at different widths or derivatives of the mean.

Write \(b_\nu=\sum_{\gamma+\lambda=\nu}c_\gamma c_\lambda\). In the group algebra of two copies of the additive subgroup generated by the finite frequencies, evaluate \(X^uY^v\) at \(\exp[(-a+ix)u+(-a-ix)v]\). Distinct pairs give distinct algebraic exponents by their real and imaginary parts. The [Lindemann–Weierstrass theorem](https://arxiv.org/abs/2306.14352) therefore gives an injection over \(\overline{\mathbb Q}\); this is an algebra of finite sums, not power series. The first and second uncentered readings are evaluations of
\[
 P=c_0+\sum_{u>0}(1+au)(c_uX^u+\bar c_uY^u),\qquad
 Q=b_0+\sum_{v>0}(1+av)(b_vX^v+\bar b_vY^v).
\]
Euler derivations \(D_X,D_Y\) multiply a monomial by its respective exponent. In \(D_XP\,D_YQ-D_YP\,D_XQ\) the coefficient at bidegree \((\Omega,2\Omega)\) equals \(2\Omega^2(1+a\Omega)(1+2a\Omega)c_\Omega\bar c_\Omega^2\ne0\): \(b_{2\Omega}=c_\Omega^2\), and the reverse term has second exponent at most \(\Omega\). If a polynomial relation of least positive total degree existed, differentiating it would give a row in the left kernel of this invertible Jacobian over the fraction field. Both partial derivatives evaluated at \(P,Q\) would vanish, contradicting minimality in characteristic zero. The group algebra is a domain (a Laurent polynomial algebra after choosing an integral basis of the finitely generated torsion-free additive group). Subtracting \(P^2\) from \(Q\) preserves independence.

At each fixed **real** center, the variance as a function of width is a finite sum of polynomials in \(a\) times real exponentials \(e^{-a\eta}\). Its largest possible damping exponent \(2\Omega\) really occurs. For \(z=c_\Omega e^{ix\Omega}\), its polynomial coefficient is
\[
  (1+2a\Omega)\,2\Re(z^2)-(1+a\Omega)^2(2\Re z)^2
    =-2|z|^2(1+2a\Omega)-4(a\Omega)^2(\Re z)^2<0 .                    \tag{5}
\]
Only the last grouped charges can contribute at this damping exponent. This is a true negative boundary term in an everywhere positive four-word observable; it is **not** the signed canonical remainder \(-4/3\), a lower bound uniform in \(N\), or an asymptotic algebraic obstruction. The weak fixed-map Sine law and the limiting complete statistic remain open.
