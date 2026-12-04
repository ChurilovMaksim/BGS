# The indexed-neutral subtotal under the original smooth weight

Use the deterministic indexed-neutral selection and finite coefficient identity of [Indexed-neutral coefficients](indexed_neutral_joint_zero.md). This result concerns that selection alone. It does not assert an exponential contribution to the total pair statistic; on the contrary, the other signed terms must compensate it on the subsequences described below.

For
\[
\phi(s)=e^{-1/(1-s^2)}\mathbf1_{\{|s|<1\}},\qquad
I=\int_{\mathbb R}\phi,\qquad
w(u)=\frac{(\phi*\phi)(u)^2}{4I^4},\qquad
W_N=N^{-2}\sum_{m\ge1}w(m/N)S_m ,
\]
the genuine smoothed selected coefficient has two conjugate endpoint saddles. Let \((A_L^*,W_L^*)\) be the true finite-\(L\) saddle of the phase (3) in the companion note, at \(u=2,k=1\), on the branch near
\[
A_*=1.727379931682+.397416710894\,i,\qquad
W_*=1.237096871106+2.425824382053\,i.
\]
Write \(\Phi_L^*\) for its action, \(P_L\) for the \(k\)-derivative there, and \(H_L\) for the Hessian on the local real parameters \(A=a+i\,\mathrm{constant}\), \(W=a/2+\mathrm{constant}+iy\). With \(\ell_L=-2(1/2,i)/\sqrt{W_L^*}\) and \(K=\pi\sqrt{2\pi}/(eI^4)\), the actual asymptotic is
\[
\begin{aligned}
W_N={}&2K\beta^{-13/4}\Re\!\left[
 \frac{(W_L^*)^{-9/4}\exp(-\tfrac12\ell_L^{\mathsf T}H_L^{-1}\ell_L)}
 {A_L^*P_L\sqrt{\det(-H_L)}}\,
 e^{\,\beta\Phi_L^*-4\sqrt{\beta}\sqrt{W_L^*}}
\right]\\
&+o\!\left(\beta^{-13/4}
 e^{\,\beta\Re\Phi_L^*-4\sqrt{\beta}\Re\sqrt{W_L^*}}\right).
\tag{6}
\end{aligned}
\]
The root of the Gaussian determinant is the continuous one with real positive normalization at a positive real matrix. The error is absolute on this scale. Finite-\(L\) quantities in the exponent cannot be replaced by their limits. With \(\lambda_2=\Re\Phi_\infty^*\in[1.1728728430519482,1.1728734800955039]\), both signed positive parts satisfy
\[
\limsup_{\substack{N\to\infty\\N\ {\rm odd}}}
 \beta^{-1}\log\bigl(1+\max\{0,\pm W_N\}\bigr)=\lambda_2 .
\tag{7}
\]

## 1. Sum the original coefficients before deformation

In the exact identity (1), split the real \(Y\) integral at \(1\) and \(8\beta\) after taking each polynomial coefficient. The upper tail summed over \(m\le2N\) is exponentially negligible by (2) and the true \(\Gamma(p,1)\) tail. For \(Y\le1\), on the time circle \(\Re W=.045\) one has \(D_N-1=O(Y^2L/N)\) from cancellation at first order in \(Y\), hence a bound with rate \(.09\) on the \(\beta\) scale. No interchange with a divergent untruncated real Borel integral is used.

In the middle, all time coefficients share one admissible contour \(z=e^{-W/L}\). Sum the original coefficients exactly. Their \(m^2/N^2\) factor is therefore \(u^2\), and the complete \(m\)-dependence under the integral becomes
\[
e^{2\beta W}H_N(W),\qquad
H_N(W)=\sum_{m\ge1} (m/N)^2w(m/N)e^{-\beta(2-m/N)W}.
\]
Thus the closed two-form, averaged in \(k\), is
\[
\frac1{2\pi iL}e^{\beta(2W-A)}(D_N-1) H_N(W)\frac{dA\wedge dW}A .
\tag{8}
\]
There is no factor \(m/L\) here: (8) starts with \(S_m/m^2\) and puts \(m^2/N^2\) inside \(H_N\). On the full contour \(H_N\) is \(O(N)\) since \(\Re W>0\).

## 2. Admissible deformation and certified gap

The exterior replay prescribes a positive radial interpolation \(x(a)\), \(0\le a\le8\), and upper contour
\[
W=x(a)+iy,\qquad A=a+i\eta(a),\qquad
\eta(a)=.397416710894\max\{0,\min(1,(a-1)/.4,(2.7-a)/.55)\}.
\]
The lower contour is its conjugate. On the local rectangle
\(1.665\le a\le1.790,\ 2.370\le y\le2.485,\ .99\le k\le1\),
the prescription is exactly \(x=a/2+.373406905265\), with constant height. The exterior replay verifies \(\Re R>0\) at both homotopy endpoints on bounded angles, and the strict action bound \(<1.1725\) outside that rectangle. Here \(R=1+4kAe^{-W}/W\). The y=0 sweep and the subtracted-one phase \(2x-a\) satisfy the same strict bound. For \(|y|\ge8\), the actual finite radicand deviation is eventually bounded by \(.8|Ae^{-W}|\) using \(|1-z|\ge2\sqrt{|z|}|y|/(\pi L)\); the replay uses the resulting explicit outer-angle action bound, and verifies the two outer sweeps. Affinity in the imaginary \(A\) shift and uniform finite-\(L\) errors preserve these branches throughout the deformation. The original Cauchy disks are legitimate by the harmonic minimum principle on the positive-real-part radicand. The \(A\)-end sweeps vanish, and continuous shared interpolation corners cancel. Thus Stokes's theorem applies to (8).

The local replay validates a complex Newton contraction at the stated saddle, the action enclosure, negative-definiteness of the real Hessian throughout the local rectangle at \(k=1\), and positivity of the real \(k\)-derivative on the whole indicated \(k\) interval. These are strict compact estimates with \(10^{-7}\) intercept/height robustness. The analytic implicit function theorem at \(1/L=0\) and the same cutoff recenter the actual finite-\(L\) contour to the true saddle; on the local rectangle its slope remains exactly \(1/2\). The finite action then falls by at least \(c[(a-\Re A_L^*)^2+(y-\Im W_L^*)^2+(1-k)]\). The exterior retains a fixed exponential gap to the local action.

## 3. Exact sampling of the endpoint multiplier

For \(\epsilon=2-u\), change the convolution variable to \(1-\epsilon v\). The two inverse denominators are \(1/(2\epsilon v)+1/4+O(\epsilon v)\) and its \(1-v\) counterpart, uniformly on closed right-half-plane subsectors. The phase \(1/(2v(1-v))\) has minimum \(2\) at \(1/2\), quadratic coefficient \(8\). The complex Laplace expansion on the real \(v\) segment gives the actual analytic endpoint profile
\[
(2-\epsilon)^2w(2-\epsilon)
=\frac{\pi}{8eI^4}\epsilon^3e^{-4/\epsilon}(1+O(\epsilon)).
\]
For \(W\) in a compact complex neighborhood of the saddle in \(\Re W>0\), rotate the small \(\epsilon\) ray to \(\arg\epsilon=-\arg W/2\); the joining arc and nonendpoint locations have errors \(e^{-c\beta}\). The rescaling \(\epsilon=s/\sqrt{\beta W}\) gives the real parameter phase \(s+4/s\), with minimum \(4\) and second derivative \(1\) at \(s=2\). The Gaussian expansion and complex compact-sector remainder give
\[
H_N(W)=NK(\beta W)^{-9/4} e^{-4\sqrt{\beta W}}(1+O(\beta^{-1/2})).
\tag{9}
\]
For the discrete assertion, the fixed bump is Gevrey order \(2\); multiplying by \(e^{-\beta W\epsilon}\) has derivative \(L^1\) bound \(C[C'(\beta+j^2)]^j\) on its fixed real support. After a fixed endpoint cutoff the omitted terms are \(O(Ne^{-c\beta})\). For each nonzero Poisson alias \(2\pi N\ell\), integrate by parts \(j=\lfloor c_0\sqrt{N|\ell|}\rfloor\) times. Since \(\beta/N=1/L\to0\), their total is \(O(e^{-c_1\sqrt N})\) before the common factor \(N\). This is negligible relative to the endpoint scale in (9). In particular (9) is for the original discrete sum, not a continuous proxy.

## 4. Tilted local evaluation and both signs

At the upper finite saddle scale the two real local coordinates by \(\beta^{-1/2}\) and the inward \(1-k\) coordinate by \(\beta^{-1}\). In these variables (9)'s exponential contributes its saddle value times \(e^{\ell_L\cdot v+O(|v|^2/\sqrt\beta)}\). The real Hessian and endpoint gaps provide an integrable Gaussian times a one-sided exponential. The linear tilt yields the nonzero factor \(e^{-\ell_L^{\mathsf T}H_L^{-1}\ell_L/2}\). The local wedge is \(i\,da\,dy\); the factor \(N/L=\beta\) from (8) and (9), the two Gaussian directions and terminal \(k\) factor \(\beta^{-2}\), and \(\beta^{-9/4}\) give \(\beta^{-13/4}\). The exact lower saddle is conjugate. Outside the local neighborhood \(H_N=O(N)\) and the fixed action gap beats (9)'s subexponential damping. This proves (6).

On a plateau of fixed \(L\) the phase in (6) advances between successive odd \(N\) by \(2\Im\Phi_L^*/L+O(1/(L\sqrt\beta))\). It tends to zero but winds arbitrarily many times as the plateau length grows. This gives both signs with a cosine bounded away from zero along subsequences, establishing (7). The complete normalized original weighted trace is polynomially bounded by unitarity, so its exact complement after this selection must be \(-W_N+O(N)\). Identifying the participating complementary sectors and obtaining the finite physical ramp-to-plateau residual are separate open problems.
