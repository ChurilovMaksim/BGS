# Large counting fields: exact physical W6 factorial free energy at fixed microscopic radius

**Companion to BGS-TRACE-1883.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Large real counting fields extend the finite factorial product of TRACE-1879. The quantum propagator and its literal parameter never change. The auxiliary **counting field** can be subexponentially large. Use the exact physical orbit factor \(\mathcal F(iu,x)\), deterministic Gram \(\Sigma\), interval lengths \(L_j\), \(L(w)=\sum_j|w_j|L_j\), and smoothing \(a>0\) from TRACE-1879. The source of all information about the true W6 monodromies is the proved all-clock block/cubic bound of that theorem.

For a real coefficient vector \(w\) put \(w_\gamma=\sum_j w_j z_{j,\gamma}(x)\in\mathbb R\). For all real vectors and all \(a>0\), no ball restriction, the continuous imaginary-axis orbit logarithm
\[
 \mathscr L(w,x)=\lim_{D\to\infty}\sum_{d_\gamma\le D}\log(1+iw_\gamma)
\]
exists (principal log of each factor, continued from \(w=0\)); it is **not** the principal log of the full product. In particular \(\mathcal F(iw,x)\ne0\) on the entire real \(w\)-plane. Uniformly in \(x,a\),
\[
 \mathscr L(w,x)=i w\cdot X(x)+\tfrac12 w^{\mathsf T}\Sigma w+E_N(w,x),\qquad
 |E_N(w,x)|\le C \frac{L(w)^2}{N^2}
 [\log^2(2N)+(1+\log(1+L(w)/N))^2].                       \tag{1}
\]
The bound controls the logarithm or the free energy, not small relative error of the raw product when the right side is large. More precisely, for any real \(u,v\) and \(L_+=L(u)+L(v)\),
\[
 |E_N(u+v,x)-E_N(u,x)|\le C \frac{L(v)L_+}{N^2}
 [\log^2(2N)+(1+\log(1+L_+/N))^2].                          \tag{2}
\]
Thus if \(v=2\pi k\) one can replace the exponential error's exponent in TRACE-1879's lattice-shift formula by (2), **at arbitrarily large base \(u\)**. In particular at fixed degree and bounded lengths, for fixed integer shifts \(k\), every sequence \(\|u_N\|_\infty=o(N^2/\log^2(2N))\) still has the same normalized deterministic lattice-shift ratio in \(L^1\) if \(a_N\to0\), even though this is far beyond the single-factor small-Taylor radius \(O(N)\). Formula (2) also gives the allowed tradeoff for growing shifts.

For any fixed interval of length \(L>0\), any fixed \(a>0\) and \(K_N\ge1\) with \(\log(2+K_N)=o(N)\), there is an evaluated uniform modulus asymptotic
\[
 \sup_{x,\ 0<|u|\le K_N}
 \left|u^{-2}\log|\mathcal F_{N,a}(iu,x)|-
             \frac{G(L/a)}{2\pi^2}\right|\to0,              \tag{3}
\]
where \(G(y)=4\log\sqrt{1+\pi^2y^2}-4\log\sqrt{1+(2\pi y/3)^2}
 +\log\sqrt{1+(\pi y/2)^2}\). In the large-field regime \(N=o(|u_N|)\), \(|u_N|\le K_N\), (3) also holds for the **complex** normalized logarithm \(\mathscr L(u_N,x)/u_N^2\), uniformly at every origin. This is a fixed microscopic interval and fixed Planck radial regularization, unlike the thin-slit and \(a_N\to0\) lattice asymptotics. More generally the finite-\(N\) formula with \(\Sigma_N/2\) instead of \(G/(2\pi^2)\) is uniform in **all** positive widths \(a\), even extremely small ones that make \(\Sigma_N\) itself diverge. There is no inference about the phase of \(\mathcal F\) modulo \(2\pi\) from small error *after division by \(u^2\)*.

**Proof.** From TRACE-1879 \(\sum_\gamma w_\gamma=w\cdot X\) in period order, and \(\sum |w_\gamma|^2<\infty\) at each fixed \(N,a,w\). There are finitely many large individual factors; the remaining log terms differ absolutely summably from the signed linear terms. Also
\(\sum_\gamma u_\gamma v_\gamma=u^{\mathsf T}\Sigma v+O(L(u)L(v)\log^2(2N)/N^2)\), since the individual bilinear error bound in the physical block theorem is uniform on the whole real plane by bilinearity. Define using the indicated branch
\[
 r(y)=\log(1+iy)-iy-y^2/2,\qquad
 |r'(y)|=\frac{y^2}{\sqrt{1+y^2}}\le |y|\min(1,|y|)\quad (y\in\mathbb R).
\]
Then \(|r(y)|\le C y^2\min(1,|y|)\), and a shift by \(v_\gamma\) costs at most
\(|v_\gamma| (|u_\gamma|+|v_\gamma|)\min(1,|u_\gamma|+|v_\gamma|)\). The all-period estimates
\[
 |u_\gamma|+|v_\gamma|\le C L_+\,d|\alpha_\gamma|/N,\quad
 d\sum_{\gamma:d}|\alpha_\gamma|^2\le C,\quad |\alpha_\gamma|\le q^d,\quad q=.415
\]
therefore bound the sum of these absolute costs by
\[
 \frac{C L(v)L_+}{N^2}\sum_{d\ge1}d\,\min(1,C A d q^d),\qquad A=L_+/N .
\]
This series is \(O_q((1+\log(1+A))^2)\): take \(D=\lceil 2\log(2+CA)/|\log q|\rceil\); below \(D\) sum \(d\), above \(D\) use \(CAq^{d/2}\le1\) and sum \(d^2 q^{d/2}\). For small \(A\) it also has the sharper \(O_q(A)\) bound. Adding the bilinear covariance error proves (2); putting \(u=0\) yields (1). The argument uses real fields and the globally pole-free factor \(1+iy\), not analytic continuation through real zeros.

For one fixed window \(y=L/a\), \(\Sigma_N=(H(0)-H(L))/\pi^2\) and the uniform expansion of the six logarithms gives \(H(0)-H(L)=G(y)+O((a+L)/N)\). Dividing (1) by \(u^2\) and taking real parts gives (3) independently of \(|u|\) near zero; the error is bounded by the quantity
\(C L^2N^{-2}[\log^2(2N)+(1+\log(1+K_NL/N))^2]\) plus the kernel approximation. Finally \(0\le C_{I,a}(x)\le N\) by positivity and unit mass of the smoothing, so \(\sup_x|X(x)/u_N|\le N/|u_N|\to0\) in the stated extreme-field regime, proving the complex-log assertion. Exponentiating an \(o(u^2)\) error is not an asymptotic equivalent for \(\mathcal F\). No fixed-coupling BGS fluctuation, original trace variance, or point-process limit follows.
