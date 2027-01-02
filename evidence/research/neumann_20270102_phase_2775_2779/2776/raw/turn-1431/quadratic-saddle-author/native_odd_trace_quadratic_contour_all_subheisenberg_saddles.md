# An extensive all-sub-Heisenberg principal saddle law for the original odd quantum trace

Keep the exact odd FM001 unitary, ordinary actions, global phase, stability weights and uniquely unfolded actual third-transport integrals of d8239f9c. The following improves its power-period range and its relative error simultaneously. There are fixed \(c_*,C>0\) such that, for every sufficiently large odd \(N\), every \(1\le d\le c_*N\), and every genuine rooted \(X\in\operatorname{Fix}F^d\),
\[
 \left|\frac{I_{d,X,N}}{C_{d,N}e(NS_{d,X})w_{d,X}}-1\right|
       \le C\frac dN,\qquad
 \left|\operatorname{Tr}U_N^d-\sum_X C_{d,N}e(NS_{d,X})w_{d,X}\right|
       \le C\frac dN\sum_X w_{d,X}+ C dN^{-3/2}.                         \tag{1}
\]
In particular every individual unfolded saddle of every original sub-Heisenberg sequence \(d=o(N)\) has its actual complex principal orbit coefficient with relative error tending to zero, uniformly in the rooted labels. Choosing a smaller positive \(c_*\), the relative error is \(<1/2\) even throughout the retained fixed-fraction range. This is a true constituent statement for the physical odd propagator with certified ordinary trace error of the parametrix; the individual integrals are not additional independently measurable spectral observables. The second bound is against the *unsigned* stability mass, not the signed quantum trace. In particular no polynomial or Heisenberg-clock ordinary trace value, complete unmarked W6 sign, or local eigenvalue law is inferred by summing the first bound absolutely. At the genuinely controlled logarithmic spectral readouts this replaces the previous \(d^2/N\) per-root factor by \(d/N\); their power-accuracy conclusions persist.

## 1. Uniform analytic two-jet cancellation without a global Morse chart

We use d8239f9c §1 for the odd alias quotient, true one-step kernel and exact labeling; its proof at each finite \(d\) places no restriction on the dimension of that intermediate identity. The one-step error gives the second additive \(CdN^{-3/2}\) in (1) throughout \(d\le c_*N\). Work at the unique real saddle of each unfolded phase \(\Phi\), translate the saddle to 0 and put \(B=-\Phi''(0)\). Uniformly in \(d\), \(B\) is real symmetric with a positive absolute diagonal margin \(b_0\) and operator norm \(\le b_1\), including the repeated-vertex words of periods 1 and 2. Thus \(\|B^{-1}\|_{\infty\to\infty}\le b_0^{-1}\) by looking at a largest coordinate of a vector; symmetry gives the same column bound and interpolation gives the same bound on all intermediate \(\ell^p\). This is a uniform bound, not a dimension-dependent norm-equivalence argument.

Let \(T=\Phi'''(0)\), a real symmetric three-tensor supported on triples from single adjacent edges, with uniformly bounded entries and bounded number of coordinates per row. Define
\[
 q(u)=\tfrac16 B^{-1}T[\,\cdot,u,u],\qquad \mathcal Y(u)=u+q(u).
\]
The term \(-u^TBq(u)\) is exactly \(-T[u,u,u]/6\). Thus the phase in this map is its original quadratic phase plus quartic error. More precisely throughout a fixed small complex cube,
\[
 \Phi(\mathcal Y(u))=\Phi(0)-\tfrac12u^TB u+
                         O\Big(\sum_i|u_i|^4\Big).                         \tag{2}
\]
Indeed \(\|q(u)\|_p\le C\|u\|_{2p}^2\) for \(p=1,2,\infty\), by the preceding inverse bounds and adjacency. The quadratic \(q^TBq\) and the cubic difference involving \(T[\cdot,\cdot,\cdot]\) after substitution cost \(C\sum|u_i|^4\) by Cauchy–Schwarz/Hölder; e.g. \(\sum |u_{\rm near}|^2 |q_{\rm near}|\le C\|u\|_4^2\|q\|_2\). Terms with more \(q\)'s cost no more on the fixed small cube. The analytic one-edge quartic Taylor remainder obeys the same bound since \(\sum |q|^4\le\|q\|_\infty^2\|q\|_2^2\). The derivative has the estimates
\[
 \|q'(u)\|_{\infty\to\infty}+\|q'(u)\|_{1\to1}+\|q'(u)\|_{2\to2}
       \le C\|u\|_\infty,\quad
 \|q'(u)\|_{\rm HS}^2\le C\sum_i|u_i|^2 .
\]
Before the fixed \(B^{-1}\) factor the matrix is adjacent, linear in nearby \(u_i\), with bounded row and column counts; this proves all the claims, including the Hilbert–Schmidt estimate. The trace of \(q'\) is a real-coefficient linear form in \(u\) with each coefficient bounded uniformly, since any given \(u_i\) occurs in only boundedly many entries before the inverse. For small enough fixed cube, the convergent finite matrix logarithm yields
\[
 \log\det(I+q'(u))=\operatorname{Tr}q'(u)+O\Big(\sum_i|u_i|^2\Big).
\]
Indeed \(|\operatorname{Tr} A^k|\le\|A\|_{\rm HS}^2\|A\|^{k-2}\) for \(k\ge2\), without normality. Fix the logarithm equal to zero at \(u=0\).

## 2. The deformation retains the full real-cover integral and its true quadratic determinant

Use the globally clipped contour of d8239f9c §2, initially \(u=y-if(y)\), with \(f(y)=y\) on a fixed neighborhood of zero in each coordinate. On a smaller fixed cube modify it to \(\mathcal Y((1-i)y)\); to join, use
\[
 z=u+s\,\chi(y)q(u),\qquad 0\le s\le1,\quad
 \chi(y)=\psi(\|y\|_\infty),
\]
where \(\psi=1\) on \([0,\rho]\), is zero from \(2\rho\) onward, and \(|\psi'|\le C/\rho\); \(2\rho\) lies strictly inside the linear part of the original clip. This homotopy is compactly supported for each fixed \(d\), within the original uniform analytic tube after shrinking \(\rho\). The maximum norm is piecewise smooth with \(\|\nabla\chi\|_1\le C/\rho\) almost everywhere; subdivide into finitely many sectors with a designated largest signed coordinate in applying Stokes, whose matching interior boundaries cancel. Null ties do not alter the integral. On its support \(u=(1-i)y\), the quadratic imaginary part is \(y^T B y\). Uniformly through the homotopy, the change to this positive quadratic phase is \(O(\rho\sum |y_i|^2)\): use the bounded \(\|q(u)\|_2\le C\|u\|_\infty\|u\|_2\) and the adjacent cubic bound; this estimate does not need exact cancellation on the cutoff transition. Thus the original Gaussian damping estimate remains valid with a smaller uniform constant. The Jacobian on the transition is bounded by \(C^d\), not by an uncontrolled power of \(d\). Factor its non-rank-one part \(I+s\chi q'(u)\), invertible with bounded \(\ell^\infty\) inverse, and apply the rank-one determinant formula to the cutoff derivative term: its extra scalar has modulus \(\le 1+C\|\nabla\chi\|_1\|q(u)\|_\infty\le 1+C\rho\), with fixed factors for the linear contour Jacobian. The complement of \(\|y\|_\infty\le\rho\) consequently costs \(d C_1^d e^{-c_1N}\) after \(N^{d/2}\) normalization, as in the one-coordinate Gaussian/linear tail integral in d8239f9c but now at a *fixed* cutoff. Relative to the true leading coefficient \(w_{d,X}\ge c_2^d\) this error is \(O(e^{-c_3N})\) throughout \(d\le c_*N\), on choosing \(c_*\) sufficiently small.

On the core let \(u=(1-i)y\) and \(A_*=\prod a_{0,j}(0)>0\) be the actual product of real leading one-edge half-densities at the saddle (in translated positions). Since each \(a_{0,j}\ge c_0\) there, analytic expansion of the nonvanishing one-edge amplitudes in the uniform cube gives
\[
 \log\frac{\prod_j A_{j,N}(\mathcal Y(u))}{A_*}
    =\ell_1(u)+O(d/N+\sum_i |u_i|^2).
\]
Each component of the real linear coefficient of \(\ell_1\), taken from the principal amplitude, is bounded uniformly by locality. Indeed the \(O(N^{-1})\) error at each edge is uniform in the tube; the error between evaluating the linear term at \(u+q\) and at \(u\) costs \(C\sum |q_i|\le C\sum |u_i|^2\). Choose each factor's logarithm near its actual positive leading value; there is no need to choose a single logarithm of a long product with large total phase. Combining this, the determinant logarithm and (2) with the exact quadratic Jacobian \((1-i)^d\), the full normalized core integral is the principal orbit coefficient times
\[
 \mathbb E\big[{\bf1}_{\|Y\|_\infty\le\rho}\exp\{\ell(Y)+E(Y)\}\big],\qquad
 |E(Y)|\le C\Big(d/N+\sum_iY_i^2+N\sum_iY_i^4\Big).                       \tag{3}
\]
Here \(Y\) has covariance \(\Sigma=(4\pi N B)^{-1}\), not independent coordinates. The complex linear form \(\ell\) has bounded coefficients, so both real parts and imaginary parts have variances \(O(d/N)\). The Gaussian and phase normalization are the exact ones of d8239f9c, including its uniform Maslov phase; no absolute determinant has been replaced by a less sharp isotropic estimate. In particular a cubic \(N\sum |Y_i|^3\), which would generally cost \(d/\sqrt N\) under an absolute comparison, is absent from (3).

## 3. Correlated Gaussian products cost only \(e^{O(d/N)}\) here

For completeness the dimension-independent Gaussian product estimate used now follows by a short heat-flow computation. For any positive definite \(\Sigma\), if \(\Sigma\preceq p\,\operatorname{diag}(\Sigma)\) in quadratic-form order with \(p\ge1\), then for nonnegative bounded one-site functions \(g_i\)
\[
 \mathbb E\prod_i g_i(Y_i)
   \le \prod_i \big(\mathbb E\,g_i(Y_i)^p\big)^{1/p}.                       \tag{4}
\]
For smooth positive bounded test functions bounded away from zero put \(h_i=(P_t g_i^p)^{1/p}\), with \(P_t\) the one-dimensional Ornstein–Uhlenbeck semigroup invariant for the \(i\)-th marginal. For \(H_t=\prod h_i\), the multivariate generator \(L_\Sigma=\sum_{ij}\Sigma_{ij}\partial_{ij}-y\cdot\nabla\) gives
\(\partial_t H_t-L_\Sigma H_t=H_t\,v^T(p\operatorname{diag}\Sigma-\Sigma)v\ge0\), \(v_i=h_i'/h_i\), by the one-dimensional chain rule. Invariance and \(t\to\infty\) give (4); approximation/truncation extends it to the bounded measurable functions used here. In this application \(p=b_1/b_0\) (or larger) works at **every** \(d\), because the covariance eigenvalues and each marginal variance are between \(1/(4\pi N b_1)\) and \(1/(4\pi N b_0)\).

Choose the fixed \(\rho\) in the preceding construction small enough for (4) with any of the finitely many constants below. If \(G_i\) is the corresponding one-dimensional normal, the weight \(g_i(x)=\exp(M(x^2+Nx^4){\bf1}_{|x|\le\rho})\) obeys \(\mathbb E g_i(G_i)^p\le 1+C_M/N\), uniformly at large \(N\). Indeed on this interval \(pM(x^2+Nx^4)\le c N x^2\) with \(c\) smaller than half the uniform Gaussian decay coefficient. Use \(e^v-1\le v e^v\) and integrate \(pM(x^2+Nx^4)\) against the remaining Gaussian. Each such function is bounded for its fixed \(N\). Thus the joint product in (4) costs at most \(e^{C_M d/N}\), not a constant raised to the \(d\)-th power.

The \(L^2\) norm of the right side bounding \(|E|\) on the core in (3) is \(O(d/N)\), by the marginal fourth and eighth moments and triangle inequality. Moreover
\[
 \mathbb E\,{\bf1}_{\rm core}\exp(2\Re\ell+2|E|)\le e^{C d/N}
\]
by Cauchy–Schwarz, (4) with the just-proved elementary weights, and the ordinary Gaussian exponential moment of the real linear form. Hence \(|e^E-1|\le |E|e^{|E|}\) and another Cauchy–Schwarz bound show that deleting \(E\) changes (3) by \(O((d/N)e^{C d/N})\). The true probability of the complement of the fixed core is \(O(d e^{-cN})\) by its one-site Gaussian variances, and Cauchy–Schwarz controls \(e^\ell\) there. Finally \(\mathbb E e^\ell=\exp(\tfrac12\mathbb E\ell^2)=1+O((d/N)e^{Cd/N})\), valid also for the complex linear form. Combining the core and far estimates proves (1).

The regularization, Poisson quotient, four odd branches, nonnegative core Gaussian and unstable determinant all remain those of the original unobserved, unheated operator. The new estimate succeeds because it removes the cubic **before** an absolute bound and retains the actual correlations **afterwards**. The square-root and fifth-root barriers of cruder multi-dimensional absolute error bounds are not dynamical horizons.
