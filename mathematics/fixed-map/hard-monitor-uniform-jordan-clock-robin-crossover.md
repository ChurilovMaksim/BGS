# A uniform finite Jordan clock and the Robin crossover for the native shifted singular spectrum

**Registry:** BGS-TRACE-1837. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Theorem.** Fix any \(0<r_0<1\). On the literal tower \(N=41^n\) and fixed \(\tau=10^{-80}\), let \(D=P(\mathrm{Ad}\,U_N)^{\otimes2}P\) be the actual hard broad ordinary total-residue monitor in dimension \(d=N^4\), \(H=\log(3+2\sqrt2)\), \(D_2\) the native four-endpoint structural collision dimension, and \(c=HD_2/2\). For the forward nilpotent shift \(J_t\) of length \(t\), put \(s_t(r)=\sigma_{\min}(J_t-rI)\). There are constants \(a>0,\ C_1,C_2>0,\ T_0,N_0\) depending at most on \(r_0,\tau\) and the native maps, for which
\[
  C_1 d e^{-cT}
   \ \le\ \#\{j:\sigma_j(D-zI)\le s_T(|z|)\}
   \ \le\ C_2 d e^{-cT}                                           \tag{1}
\]
holds simultaneously for all tower levels \(N\ge N_0\), integers \(T_0\le T\le a\log N\), and all \(r_0\le |z|\le1\). The radius and phase may both move with the tower. The finite Jordan shift **calibrates a threshold**, not a block-diagonal model for the individual finite native matrix. The implicit constants do not identify an asymptotic prefactor.

**Robin transition.** Put \(L=\log N\), choose fixed \(\alpha\ge0,\ b>0\), and any phases with \(|z_N|=\exp(-\alpha/L)\). Define
\[
 t(\alpha,b)=
 \begin{cases}
  \pi/(2b), &\alpha=0,\\[2pt]
  \displaystyle\frac{\arctan(\sqrt{b^2-\alpha^2}/\alpha)}
                           {\sqrt{b^2-\alpha^2}}, & 0<\alpha<b,\\[6pt]
  1/\alpha,& \alpha=b>0,\\[2pt]
  \displaystyle\frac{\operatorname{artanh}(\sqrt{\alpha^2-b^2}/\alpha)}
                           {\sqrt{\alpha^2-b^2}},&0<b<\alpha .
 \end{cases}
\tag{2}
\]
Whenever \(0<t(\alpha,b)<a\),
\[
 \#\{j:\sigma_j(D-z_N I)\le b/L\}
              \asymp_{\alpha,b,\tau} N^{\,4-c\,t(\alpha,b)}.       \tag{3}
\]
The three expressions for positive \(\alpha\) match continuously at \(b=\alpha\). This resolves a crossover between an oscillatory and an evanescent interval profile. Formula (3) is a native finite-\(N\) count on a moving radial and resolution scale, not a substitution into a fixed-shift weak limit. It includes the unit-circle edge at \(\alpha=0\). No statement is made at the upper time endpoint for the scaled clock, at arbitrarily small \(|z|\), or about unmonitored form factors, gaps, or actual resonance lower bounds.

## 1. The native colored temporal subspaces

We recall precisely what the colored unit-edge proof supplies. It uses the two-sided collision pressure, the actual short-log hard--soft pinching identity and damped localization, not a normality ansatz. For an integer \(m\) up to a sufficiently small fixed multiple of \(L\), an integer \(M\ge1\) independent of \(m,N\), and sufficiently large \(m,N\), there is a subspace \(E_m\) with
\[
     \dim E_m\ge c_0 d e^{-cm}.
\]
Uniformly for \(\xi\in E_m\) and \(0\le p<m,\ 0\le j<m+M\) with \(j\ne p\), \(|j-p|\le m+1\), one has
\[
 \begin{split}
 \|D^p\xi\|^2&=(1+O(N^{-\kappa}))\|\xi\|^2,\qquad
 \|D^{m+M}\xi\|\le O(N^{-\kappa})\|\xi\|,\\
 |\langle D^p\xi,D^j\xi\rangle|&\le O(N^{-\kappa})\|\xi\|^2 .
 \end{split}                                                       \tag{4}
\]
The estimate on each diagonal has no restriction involving \(j\). There is no estimate on late--late cross terms; their combined squared norm is nonnegative. Only \(O(M^2)\) early--late ordered pairs have \(|j-p|>m+1\), and each has \(p<M\). On these use contraction, not (4).

Here \(\kappa\) can be taken to be a fixed substantial positive exponent, or made any desired fixed number by first choosing a high enough *fixed* packet order and then reducing the positive clock constant \(a\). Indeed the entry bounds before forming the colored subspace are \(O(N^{-B})\) for any target fixed \(B\), after choosing its localization radius and shorter \(a\); compressed synthesis costs at most \(N^4e^{cm}\), and the terminal/diagonal error costs at most \(N^2e^{cm/2}\). In this proof it suffices to keep any one fixed \(\kappa>0\) and choose \(a\) still smaller so \(2a|\log r_0|<\kappa/4\). For an explicit construction, strictly interior ordinary histories through \(m\) exiting an enlarged aperture by \(m+M\) have fraction \(\gtrsim e^{-cm}\). Removing short near-periodic starts and bounded-degree coloring of cells separates the whole set from its shifts by \(1,\ldots,M-1\); for \(M\le q\le m+1\) the witnessed exit of one history lies inside the strict interior of another after that shift, enforcing separation. Products of distinct source packets are then negligible to the chosen order. The weighted frame operator of mass \(v\gtrsim d e^{-cm}\) is truncated at \(v/(2d)\), yielding at least \(v/2\) directions with coefficient cost at most \((2d/v)^{1/2}\). Full details and all native inputs are in the colored source. None of these constructions depends on \(z\).

For every even such \(m\) there is also a rank-\(\le C d e^{-cm}\) approximation to \(D^m\) in operator norm up to \(O_A(N^{-A})\) for every fixed \(A\). The short-log proof uses two soft time directions and the middle coherent frame. The times \(m=T+1\) or an even \(m=T-1,T-2\) below fit these estimates by reducing the final \(a\) once more.

## 2. Positive ground vector, end behavior and a uniform one-clock gap

Gauge out the phase. The squared shifted loss of \(J_m-rI\) is the tridiagonal matrix with diagonal \(1+r^2,\ldots,1+r^2,r^2\) and sub/superdiagonals \(-r\). Normalize its least eigenvector \(u=(u_0,\ldots,u_{m-1})\) so \(u_{m-1}=1\), and put \(u_{-1}=0,\ B_m=\sum_{j=0}^{m-1}u_j^2\). For \(r>0\) the least eigenvector can be made strictly positive: taking absolute values does not increase its quadratic form, and the eigenvector recurrence propagates a zero of a nonnegative ground state to its neighbors. The Jacobi recurrence and the left Dirichlet/right mixed conditions give:
\[
 u_j=
 \begin{cases}
  \sin((j+1)\theta)/\sin(m\theta),
       & r>m/(m+1),\quad r\sin((m+1)\theta)=\sin(m\theta),\\
  (j+1)/m,&r=m/(m+1),\\
  \sinh((j+1)\kappa')/\sinh(m\kappa'),
       &r<m/(m+1),\quad r\sinh((m+1)\kappa')=\sinh(m\kappa').
 \end{cases}                                                       \tag{5}
\]
In the first case \(0<\theta\le\pi/(2m+1)\) for \(r\le1\); in the last, \(0<\kappa'<|\log r|\). The ratios \(\sin(m\theta)/\sin((m+1)\theta)\) and \(\sinh(m\kappa')/\sinh((m+1)\kappa')\) range continuously from \(m/(m+1)\) to 1 and 0, on the indicated first branch and the positive half-line respectively. Any solution there yields a strictly positive eigenvector by direct substitution. The least eigenvector can also be taken strictly positive, so orthogonality of distinct eigenvalues forces this eigenvector to be a ground vector. The tridiagonal recurrence determines an eigenvector from its first entry, and the off-diagonal entries are nonzero; hence that eigenvalue is simple. The hyperbolic upper bound follows directly from \(\sinh(m\kappa')/\sinh((m+1)\kappa')<e^{-\kappa'}\). This proves (5) without dividing by the zero root at the transition. In all cases \(0<u_j\le1,\ 1\le B_m\le m\), and exactly
\[
       \sum_{j=0}^{m-1}(u_{j-1}-r u_j)^2=s_m(r)^2 B_m .           \tag{6}
\]

The uniform estimate needed for unmatched early indices in (4) is
\[
       \max_{0\le p<M,\ p<m} u_p/B_m\le C_{M,r_0}/m^2.            \tag{7}
\]
In the sine case the inequalities for sine on \([0,\pi/2]\) give \(u_p\le C_M/m\) and \(u_j\ge(j+1)/m\) by concavity, so \(B_m\gtrsim m\). The linear case is identical. If \(m\kappa'\le1\), the comparability of sinh to its argument likewise gives \(u_p\le C_M/m\) and \(B_m\gtrsim m\). For \(m\kappa'\ge1\), use \(\kappa'\le|\log r_0|\) to obtain \(u_p\le C_{M,r_0}\kappa' e^{-m\kappa'}\). Furthermore \(B_m\gtrsim_{r_0}1/\kappa'\): for small \(\kappa'\) take the last \(1+\lfloor(2\kappa')^{-1}\rfloor\) terms, each bounded below by \(e^{-1/2}(1-e^{-1})\); for \(\kappa'\) bounded away from zero use \(B_m\ge1\). Now \((\kappa')^2e^{-m\kappa'}\le C/m^2\), proving (7) uniformly through the transition.

Two further completely finite facts avoid derivative or rounding problems. The inverse geometric series gives \(s_m(r)\ge r^m/m\). Extending a ground vector by the coefficient \(1/r\) to length \(m+1\) adds the loss difference \(u_{m-1}-r(1/r)=0\), while increasing its squared norm by \(r^{-2}\). The new Rayleigh quotient bounds the ground loss at \(m+1\) from above. Hence
\[
        s_{m+1}(r)^2\ \le\ s_m(r)^2\,\frac{B_m}{B_m+r^{-2}}
                        \ \le\ s_m(r)^2\frac{m}{m+1}.              \tag{8}
\]
In particular the integer thresholds are strictly decreasing with an explicit *relative* gap at every radius, also at the exact transition.

## 3. Uniform min--max at the Jordan calibration

For the upper bound use an even \(m\in\{T-1,T-2\}\) and write \(\varepsilon=O_A(N^{-A})\) for the rank approximation error to \(D^m\). The exact defect observation map of the unit-edge proof, \(\mathcal O_m\xi=((I-D^*D)^{1/2}D^j\xi)_{0\le j<m}\), gives on the kernel of that approximant
\[
       \|(D-zI)\xi\|\ge[s_m(r)\sqrt{1-\varepsilon^2}-\varepsilon]\|\xi\|.
\]
Indeed \(\mathcal O_m(D-zI)\) is \((J_m^*-zI)\mathcal O_m\) plus the final defect coordinate, and the observation is a contraction. After phase gauging, the shifted adjoint finite shift and shifted forward finite shift at radius \(r\) are adjoints of each other and have identical singular values. By (8) the bracket is strictly greater than \(s_T(r)\) when \(N\) is large, uniformly: \(\varepsilon=o(s_m(r)/m)\) by \(s_m(r)\ge r_0^m/m\) and the chosen short clock. Min--max yields the upper bound in (1).

For the lower bound use \(m=T+1\) and its colored subspace. Write \(z=r\zeta,\ |\zeta|=1\). Use the normalized positive vector (5) at this \(r,m\), and extend \(u_j=r^{-1}u_{j-1}\) for \(m\le j<m+M\). Thus every late coefficient is bounded by \(r_0^{-M}\). Form
\[
        A_{m,z}=\sum_{j=0}^{m+M-1}\zeta^{-j}u_j D^j .
\]
For every \(\xi\in E_m\), the early norm square of \(A_{m,z}\xi\) is \(B_m\|\xi\|^2+O(m^2N^{-\kappa})\|\xi\|^2\). The comparable early--late cross terms are negligible by (4); the \(O_M(1)\) unmatched pairs are bounded by \(C_{M,r_0} B_m/m^2\) times \(\|\xi\|^2\), by (7). Keep the nonnegative late/late square norm. Consequently
\[
 \|A_{m,z}\xi\|^2\ge
    [B_m(1-C/m^2)-O(m^2 N^{-\kappa})]\|\xi\|^2 .                  \tag{9}
\]
All late coefficients cancel in \((D-zI)A_{m,z}\xi\), apart from the terminal negligible \(D^{m+M}\xi\). The coefficient at early date \(j\) is \(\zeta^{1-j}(u_{j-1}-ru_j)\). Therefore (4) and (6) give, with some fixed \(\kappa_1>0\),
\[
 \|(D-zI)A_{m,z}\xi\|^2\le
     [s_m(r)^2 B_m+O(m^2N^{-\kappa_1})]\|\xi\|^2.                 \tag{10}
\]
Decreasing \(a\) using \(\kappa_1\) as well, the absolute polynomial errors divided by \(s_m(r)^2 B_m\) are \(o(m^{-2})\) uniformly, by \(m\le O(aL)\), \(B_m\ge1\), \(s_m(r)\ge r_0^m/m\). These errors are even uniformly \(o(T^{-2})\) for bounded admissible \(T\) as \(N\to\infty\). Equations (9),(10) thus bound the quotient on the entire image by \(s_{T+1}(r)^2(1+C/T^2)\), which is at most \(s_T(r)^2\) by (8) for all sufficiently large fixed \(T_0\). Equation (9) makes the map injective there. Therefore at least \(\dim E_m\gtrsim d e^{-c(T+1)}\) true shifted singular values are at most \(s_T(r)\). All constants and choices are phase independent and uniform in \(r\in[r_0,1]\). This proves (1).

## 4. Inverse threshold clock and its double scaling

Let \(n_*(r,x)\) be the smallest positive integer \(m\) with \(s_m(r)\le x\). For \(r_0\le r\le1,\ x>0\) small, let \(t_*(r,x)\) be the positive real expression
\[
 \begin{array}{ll}
 \theta^{-1}\arctan\!\big(r\sin\theta/(1-r\cos\theta)\big),
     & x>1-r,\quad \cos\theta=(1+r^2-x^2)/(2r),\\[2pt]
 r/(1-r),& x=1-r>0,\\[2pt]
 \gamma^{-1}\operatorname{artanh}\!\big(r\sinh\gamma/(1-r\cosh\gamma)\big),
     &0<x<1-r,\quad \cosh\gamma=(1+r^2-x^2)/(2r).
 \end{array}
\tag{11}
\]
Here one can, for example, require \(x<\min(r_0/2,1/2)\). The hyperbolic ratio lies strictly between 0 and 1 because \(0<\gamma<|\log r|\). Then \(n_*=\lceil t_*\rceil\). To check the integer crossing including equality, in the oscillatory case the leading \(j<m\) principal minors of \((J_m-rI)^*(J_m-rI)-x^2 I\) are \(r^j\sin((j+1)\theta)/\sin\theta\). They are positive for \(m=\lfloor t_*\rfloor,\lceil t_*\rceil\) when \(m\ge1\): \(t_*\theta<\pi/2\) and \(\theta<\pi/2\). The final determinant equals \(r^{m-1}[r\sin((m+1)\theta)-\sin(m\theta)]/\sin\theta\); its sign is therefore that of the bracket, changing from positive to nonpositive at this root, by its representation as \(r\sin\theta\cos(m\theta)-(1-r\cos\theta)\sin(m\theta)\). The same recurrence with hyperbolic sine has all positive preceding minors and the corresponding final sign by (11); the zero-frequency case has final sign \(r(m+1)-m\). On these two lengths, the leading block of size \(m-1\) is positive definite by Sylvester's criterion (empty if \(m=1\)); the sign of the final scalar Schur pivot determines whether the least eigenvalue is positive, zero or negative. This includes the equality case. Together with the strict decrease in (8), it proves the claimed integer crossing. For an integer root apply the same positivity one date earlier if needed. Since \(x<r_0/2\), the first block is above threshold.

Whenever the floor and ceiling and their immediate neighbors lie in the time corridor of (1), monotonicity of the singular count brackets it between the counts at \(s_{n_*}\) and \(s_{n_*-1}\), which differ in their **proved orders** only by a fixed exponential factor. Hence the actual count is \(\asymp d e^{-c\,t_*(r,x)}\).

Finally put \(r=e^{-\alpha/L},x=b/L\). For \(\alpha=0\), (11) reduces to \(\pi/(4\arcsin(x/2))-1/2=L\pi/(2b)+O(1)\). For \(b>\alpha>0\), \(L\theta=\sqrt{b^2-\alpha^2}+O(L^{-1})\), \(L(1-r\cos\theta)=\alpha+O(L^{-1})\), and \(L r\sin\theta=\sqrt{b^2-\alpha^2}+O(L^{-1})\). For \(0<b<\alpha\), the same expansions with \(\gamma,\cosh,\sinh\) have \(\sqrt{\alpha^2-b^2}\) in place of that square root. The limiting argument of artanh is then strictly below one. These give \(t_*=L t(\alpha,b)+O_{\alpha,b}(1)\) in both cases. If \(b=\alpha>0\), \(1-r=\alpha/L-\alpha^2/(2L^2)+O(L^{-3})<x\), \(\theta=O(L^{-3/2})\), \(1-r\cos\theta=\alpha/L+O(L^{-2})\), and \(r\sin\theta/(1-r\cos\theta)=O(L^{-1/2})\). Using \(\arctan y/y=1+O(y^2)\) directly in (11) gives \(t_*=L/\alpha+O(1)\). The bounded, rather than merely \(o(L)\), time error preserves the multiplicative comparison in (3). The finite shifts of at most two dates fit when the displayed strict time inequality holds. This proves the claimed crossover.

The retained space removes only the outer zero block; its shifted value is \(r\ge r_0\). The two exact permutation modes change counts by at most two, also when their shifted value falls inside the threshold. In the chosen short corridor the main count grows by a positive power, so both versions have the same order. No individual threshold here is labeled an algebraic eigenvalue or an unmonitored BGS observable.
