# Continuous coherent reconstruction below the matrix-element scale

12 December 2026. Working proof for independent review. O = **bgs_20261212_raw_macroscopic_chord.md**, X = **bgs_20261212_raw_displaced_saddle.md**, and their inputs. Use \(s=\sqrt h=(2\pi N)^{-1/2}\), \(\Omega(z,w)=z_qw_p-z_pw_q\), \(J_0(q,p)=(-p,q)\), \(e(v)=\exp(2\pi i v)\), and the symmetric phase in OT (6.1). The map, \(\beta(HX)\), \(U_N\), odd dimensions and clocks \(m\asymp N\) are the original ones.

## J1. The first correction and statement

For **arbitrary real** lifts \(z,w\) in the unit square put
\[
          t=-J_0(w-z),\qquad \kappa=Nt,\qquad y=(z+w)/2 .
\]
In particular \(w=z+J_0 t\). The construction works on any fixed compact set of lifts as in O. Do not round \(\kappa\) to an integer. For \(X\in Z_m=\operatorname{Fix}(L^m)\) choose a consistent lift of X, use \(Z_t(X)=H_0^t(X)\) from (O1), and define
\[
  \beta_t^*(X)=\beta(HX)\,e(\kappa\cdot HX)
                     \exp(i S_m(t,X)/h) R_{s,m}(t,X) .                     \tag{J1}
\]
These are O's displaced critical value and quotient of transverse traces; no finite quantum trace at a noninteger Weyl mode is assumed. The scalar \(e(\kappa\cdot HX)\) changes under a change of lift. For a Schwartz function K use the corresponding twisted periodization
\[
 \mathcal P_{N,\kappa}K(v)=
       \sum_{a\in\mathbb Z^2} e(\kappa\cdot a)\,K(\sqrt N(v+a))
    =\frac1N\sum_{n\in\mathbb Z^2}\widehat K((n-\kappa)/\sqrt N)
                                      e((n-\kappa)\cdot v).                \tag{J2}
\]
The equality is ordinary Fourier expansion after multiplication by \(e(\kappa\cdot v)\). In particular the product of (J1) and (J2) at \(v=Z_t(X)-z\) is independent of the lift of X.

Use \(\nu=\xi/\sqrt{2\pi}\) in the following multipliers. All derivatives in t hold the winding label fixed. Let
\[
 \begin{split}
 P_j(\nu)&=\frac{(2\pi)^j}{j!}\partial_t^j S_m(t,X)[\nu,\ldots,\nu],
                        \qquad j\ge2,\\
 \rho(t,X)&=\big|\det(I-DF^m(Z_t(X)+J_0t))\big|^{-1},\\
 \widehat K^{[2]}_{t,X}(\xi)
     &= e^{-\pi|\xi|^2/2+iP_2(\nu)}
           \left(1+s\{i P_3(\nu)+\pi\,\partial_t\log\rho(t,X)[\nu]\}\right).
 \end{split}                                                               \tag{J3}
\]
Thus \(P_2\) is the finite cyclic, not infinite-line, real chirp. Both added terms are explicitly **classical**. They include the linear density response, not just the third variation of the stationary phase. Define
\[
 \mathscr B_m^{[2]}(z,w)=
   e(-N\Omega(z,w)/2)\sum_{X\in Z_m}
       \beta_t^*(X)\,\mathcal P_{N,\kappa} K^{[2]}_{t,X}(Z_t(X)-z).
\]
Then
\[
 \boxed{\displaystyle
  \sup_{z,w}|\mathscr B_m^{[2]}(z,w)
              -\langle\varphi_z,U_N^m\varphi_w\rangle|
                                      \le C N^{-1}.}                       \tag{J4}
\]
More generally a polynomial times this leading chirped Gaussian, of degree at most \(3(d-1)\), defined below for every fixed \(d\ge1\), gives \(O_d(N^{-d/2})\) in place of \(O(N^{-1})\). The formula uses a complex packet centered at each actual displaced root, not the same positive kernel at every root. The common lifted phase (J1) and its transverse ratio are retained exactly. There is no statistical independence claim about these data.

## J2. Full cross-frame identity, including all aliases

For arbitrary z and w as above, one has
\[
 |\varphi_w\rangle\langle\varphi_z|
   =\frac1N\sum_{n\in\mathbb Z^2}
      e^{-\pi|n-\kappa|^2/(2N)}
            e(-n\cdot y+N\Omega(z,w)/2)\,W_n .                             \tag{J5}
\]
Here \(W_n\) is R's ordinary real-midpoint Weyl operator; no reduction of the Gaussian to a principal cell is made.

Indeed in the \((j,l)\) entry expand the two comb states at the sample lifts \(u=j/N-a,\ v=l/N-a'\). Write \(b=N(v-u)\equiv l-j\bmod N\) and \(u_0=(u+v)/2=(j+b/2)/N-a\); summing over \(a,a'\) is the sum over a and all such b. The two Gaussians together give
\[
       (2/N)^{1/2}e^{-2\pi N(u_0-y_q)^2}
                      e^{-\pi(b-\kappa_p)^2/(2N)} .
\]
The remaining phase divided by \(2\pi i\) in the exponential is
\[
           \kappa_q(u_0-y_q)-b y_p+N\Omega(z,w)/2.
\]
Poisson summation in a gives coefficient \(N^{-1}\exp[-\pi(n_q-\kappa_q)^2/(2N)]\) at \(e(n_q((j+b/2)/N-y_q))\), including the prefactor of the two Gaussians. This is exactly (J5), including every wrap of b. It follows that the matrix element equals the trace against this series, using \(\operatorname{Tr}(U^m W_n)=\sum_X\beta^n(X)\) in the phase convention of (R6).

## J3. Relative expansion without a noninteger comb

For \(r\) in a fixed small neighborhood of zero write
\[
 \begin{split}
 {\cal S}_{m,t}(r)&=S_m(t+r)-S_m(t)-\partial_t S_m(t)[r],\\
 {\cal R}_{\sigma,t}(r)&= R_{\sigma,m}(t+r)/R_{\sigma,m}(t),\\
 {\cal C}_{s,t}(\nu)&=
     \exp\{i{\cal S}_{m,t}(2\pi s\nu)/s^2\}\,
                                  {\cal R}_{s,t}(2\pi s\nu) .
 \end{split}                                                               \tag{J6}
\]
We often suppress X, the fixed winding label. Here \(\sigma\) is an independent real contour scale, with Planck parameter \(\sigma^2\) in the transverse kernels alone. All conclusions about \(\sigma=0\) are for these stripped analytic amplitudes; no differentiation of an actual common quantum phase in Planck parameter is involved.

The exact derivative identity on lifts is
\[
               HX+\nabla_t S_m(t,X)=Z_t(X)+J_0 t/2 .                      \tag{J7}
\]
Indeed the action of the inserted edge at its continued critical orbit is differentiated by the envelope rule: only the explicit multiplier \({\cal S}(Q,q-t_p)+t_q(q-t_p/2)\) contributes, because the complete orbit is stationary including the winding term. The \(t_q\) derivative is \(q-t_p/2\), and the \(t_p\) derivative is \(-{\cal S}_q(Q,q-t_p)-t_q/2=p+t_q/2\), where p is pre-pulse momentum. The residual action in (X3) has already subtracted \(t\cdot HX\); this gives (J7). The relative action in (J6) has exactly O4's quadratic, since the midpoint only supplies the linear relative term.

For an integer n set \(l=n-\kappa,\ \xi=l/\sqrt N,\ \nu=sl,\ r=l/N=2\pi s\nu\). In this small-r region (O2) at the **integer** mode n and (J7) give
\[
   \beta^n(X)=\beta_t^*(X)
               e\big(l\cdot(Z_t(X)+J_0t/2)\big)\,{\cal C}_{s,t}(\nu).        \tag{J8}
\]
Since \(\kappa\cdot y=N\Omega(z,w)\), the product of the explicit phase of (J5) and that of (J8) gives exactly \(e(-N\Omega(z,w)/2)e(l\cdot(Z_t-z))\). This explains why the nearest-grid gauge error of O6 is absent. No projection of a noninteger translation onto a fixed comb has been made.

## J4. Transverse logarithmic jets uniform in the period

The transverse quotient \({\cal R}_{\sigma,t}(r)\) and its inverse have uniformly bounded derivatives of every fixed order in real \(\sigma\) near zero, holomorphically in a fixed small r-polydisc with values in \(\mathcal A_m\). We detail the uniformity, since differentiating a product of m unrelated factors naively would cost powers of m. For the stationary value the analogous bounds in \(\mathcal A_{a_*}\) follow immediately from (O6) and shortest signed powers as in (X5).

Use (O5) for the perturbed bases, now at \(t+r\). The normalized one-copy kernel \(K_j(\sigma,t+r)\) as in W, before division by its graph scalar, has bounded \(\sigma\)-derivatives of every fixed order in trace-class Wiener norm on a common strip. In detail, EA §6 proves \(C^\infty\) dependence of \(B_h\) on **real** h on a uniform spatial strip. The argument of W §2 works to every fixed order: on the straight contour differentiate the integral-Hessian formula and use polynomial Gaussian domination, with spatial Cauchy estimates on a reserved strip. Where \(|\sigma|\max(|y_1|,|y_2|)\ge10^{-5}\), each fixed derivative of the saturated displacement, phase, Jacobian and amplitude costs at most a polynomial in \(|\sigma|^{-1}\) and the transverse variables, dominated by the uniform exponential tail there. This proves differentiability in the weighted kernel norm of GC (4.2), including continuity at zero by truncation to a fixed transverse ball then tail domination. The proof is uniform for the complex-base shifts in O3, and substitution in those local frames proves the assertion for the kernels. Moreover each such derivative of \(\partial_{t_i}K_j\) has norm \(O(2^{-|j|_m})\): apply the local strip bound, (O6) and Cauchy in the translation parameter to the decaying local displacement and conjugacy correction. These are estimates in ordinary \(\mathcal A\) after composition by the bare dates, which are isometries.

The right and left normalized sections \(E_j,\ell_j\) and scalar \(\gamma_j\) have the same uniform bounded \(\sigma\) regularity without the date decay, by successively differentiating the contraction in W §3: the linearized inverse has norm at most \(1/(1-.172)\), and all derivatives of the map of fixed orders are bounded on the contraction ball by its explicit Neumann inverses. All objects here use complex bilinear evaluation of the dual on vectors, without complex conjugation of the displacement parameter. The identity
\[
       \partial_{t_i}\log\prod_j\gamma_j
                =\sum_j \ell_{j+1}(\partial_{t_i}K_j)E_j/\gamma_j            \tag{J9}
\]
is on \(Z_m\), evaluating each factor at its own date. Indeed differentiate \(K_j E_j=\gamma_j E_{j+1}\), apply \(\ell_{j+1}\), use \(\ell_{j+1}K_j=\gamma_j\ell_j\) and telescope the normalized section terms. Thus all fixed-order \(\sigma\)-derivatives of (J9) are uniformly bounded: every term uses the indicated decaying kernel derivative once. Integrate along the segment from t to \(t+r\) and exponentiate in the algebra for the leading-product ratio. The two remaining normalized cyclic traces equal \(1+O(.22^m)\); after any fixed number a of \(\sigma\)-derivatives their nonconstant parts are still \(O_a((1+m)^a(.22)^{m-a})\) by differentiating the complement products. The same bounds handle their inverses. This proves the transverse assertion.

At \(\sigma=0\) we have the **exact finite-period** identity for real r
\[
           {\cal R}_{0,t}(r)
                    =\sqrt{\rho(t+r,X)/\rho(t,X)} .                        \tag{J10}
\]
Indeed each centered leading kernel has constant amplitude \(2\sqrt{b_j}\) with \(b_j={\cal S}_{Qq}>0\) at its shifted edge; the pulse term added to the phase is linear. The straight Gaussian integral gives, up to a parameter-independent positive factor, \((\prod_j b_j/|\det H_m|)^{1/2}\), where \(H_m\) is the cyclic position Hessian. As in the fixed-period displacement formula H5, \(|\det H_m|=|\det(I-DF^m(Z_t+J_0t))|\prod_j b_j\). For a direct verification linearize the m equations for input and output momenta for all edges. Eliminating the momenta leaves the cyclic position Hessian, with unit Jacobian from the eliminated input equations. Alternatively, for each step replace its momentum equations by the two-coordinate residual of the map. The triangular derivative in the output position and momentum of the original equations has absolute determinant \(b_j\); the residual system has determinant in absolute value \(|\det(I-D F^m(Z_t+J_0t))|\) by eliminating intermediate states. The negative definite position Hessian fixes the same square-root phase throughout. Taking the quotient proves (J10), including the complementary Gaussian trace, not only its leading line. In particular \(\partial_t\log\rho\) in (J3), defined on the real finite labels, has a uniform \(\mathcal A_m\) bound by taking the derivative at zero of (J10).

## J5. Any fixed correction order

For every fixed \(d\ge1\) define the polynomial
\[
 \begin{split}
     T_j(\nu)&=\frac1{j!}\left.\partial_\sigma^j
       \left[
         \exp\left\{i\,\frac{{\cal S}_{m,t}(2\pi\sigma\nu)}{\sigma^2}
                           -iP_2(\nu)\right\}
                  {\cal R}_{\sigma,t}(2\pi\sigma\nu)
       \right]\right|_{\sigma=0},\\
 \widehat K_{t,X}^{[d]}(\xi)
       &=e^{-\pi|\xi|^2/2+iP_2(\nu)}
                   \sum_{j<d}s^j T_j(\nu),
                         \qquad \nu=\xi/\sqrt{2\pi}.
 \end{split}                                                               \tag{J11}
\]
The apparent singularity is removed by Taylor's integral Hessian formula. Each \(T_j\) has degree at most \(3j\) in \(\nu\) with bounded \(\mathcal A_m\) coefficients by J4: the exponent begins in order \(\sigma\), with order l coefficient \(iP_{l+2}\); the transverse factor has degree at most l at order l. Thus \(T_0=1\), and since \({\cal R}_{\sigma,t}(0)=1\) at every scale, (J10) gives
\[
               T_1=iP_3+\pi\partial_t\log\rho[\nu].
\]
This is (J3). Formula (J11) beyond the first correction uses finite transverse Taylor jets, not necessarily only the classical stability.

For \(|s\nu|\le c\) small, the following bound holds for each fixed number of real \(\nu\) derivatives:
\[
 \left\|\partial_\nu^\alpha
   \left[
    {\cal C}_{s,t}^{-1}(\nu)e^{iP_2(\nu)}
                         \sum_{j<d}s^jT_j(\nu)-1
   \right]\right\|_{\mathcal A_m}
                   \le C_{\alpha,d}s^d (1+|\nu|)^p .                         \tag{J12}
\]
In fact all needed derivatives of \({\cal S}_{m,t}(2\pi\sigma\nu)/\sigma^2\) in \(\sigma,\nu\) have polynomial growth in \(|\nu|\) for \(0\le\sigma\le s\), in the weighted extensions of X2, by the integral Hessian and (O6). These extensions are real on the real torus at real parameters, using shortest lifts of the powers of L. Hence their imaginary-phase exponentials and all fixed derivatives have polynomial bounds in ordinary \(\mathcal A\) by X4, and this survives restriction to \(Z_m\). Apply ordinary real Taylor with remainder to the bracket defining \(T_j\), using J4 for its transverse part and differentiating also in \(\nu\). Multiplication by the inverse costs only a polynomial by (O9) or the same reasoning. This proves (J12) and also uniform Schwartz bounds for the packets (J11) at each label.

For clarity on the infinite series and the oscillatory lifts, at all frequencies \(l=n-\kappa\) we have
\[
 \beta_t^*(X)e(l\cdot Z_t(X))
 =\beta(HX)e(n\cdot X)\,
     \exp\!\left(2\pi i[\kappa\cdot u(X)+l\cdot(c_0(t)+u_0^t(X))]
                               +iS_m(t,X)/h\right)R_{s,m}(t,X).             \tag{J13}
\]
Although the two separate factors on the left need not descend on their own, the right side does. The entire real phase after the integer character has weighted \(\mathcal A_{a_*}\) extension of norm \(O(1+N+|l|)\) by (O6) and X2. X4 and O3 give polynomial Wiener cost. The same is true after multiplication by \(e^{iP_2}\) and any fixed-order polynomial in (J11). Hence the terms with \(|\nu|\ge c/(2s)\) in the formula using (J11) cost \(O_d(e^{-c' N})\) **after the signed sum**, by R6 for the uninserted coefficients and the Gaussian. The corresponding terms of (J5) are as small by the trace bound N.

On the rest insert a smooth cutoff equal to one through \(c/(2s)\) and supported in \(c/s\) in \(\nu\); its fixed derivatives are uniformly bounded. Use (J8) to rewrite the proposed readout minus the true return as the (J5) sum on the actual integer insertions \(\beta^n\) with the bracket of (J12) as additional weight. Apply (X11) on unit packets in \(\xi=l/\sqrt N\), that is, the same packets translated by \(\kappa/\sqrt N\) in the variable \(n/\sqrt N\). Packet centers need not be integral, by the nearest-integer choice of the centering mode in (X10). The observation phase is the single \(e(-n\cdot y)\) times a common unit scalar, independent of the Fourier characters. Thus (J12) with at most six derivatives, together with the Gaussian and its fixed derivatives, costs \(C_d s^d\) in total over all packets. This proves (J4) and its \(O_d(N^{-d/2})\) version. No loss of \(N\) from counting the grid and no absolute periodic population multiplies the Taylor remainder.

## J6. Reconstruction norms

Write \(A_m(z,w)=\langle\varphi_z,U^m\varphi_w\rangle\) and \(\mathscr B^{[d]}_m\) for the formula of J1 with (J11). On a fixed half-open unit square the coherent analysis map \(Jv(z)=\sqrt N\langle\varphi_z,v\rangle\) is an isometry by (R5). Define
\[
  U_{m}^{[d]}=N^2\int\!\int |\varphi_z\rangle\,
              \mathscr B^{[d]}_m(z,w)\,\langle\varphi_w|\,dz\,dw .
\]
The operator \(J U^m J^*\) on the square has kernel \(N A_m(z,w)\). Compression by the isometry cannot increase Hilbert–Schmidt norm. Consequently
\[
 \boxed{\quad
 N^{-1/2}\|U_{m}^{[d]}-U^m\|_{\rm HS}\le C_d N^{(1-d)/2},\qquad
          \|U_{m}^{[d]}-U^m\|_{\rm op}\le C_d N^{1-d/2} .
 \quad}                                                                      \tag{J14}
\]
In particular the first correction alone gives normalized Hilbert–Schmidt error \(O(N^{-1/2})\); the next gives operator error \(O(N^{-1/2})\). By (R5) the root-mean-square size of the exact complex field over both centers is \(N^{-1/2}\). Thus (J4)'s uniform error is smaller than that natural size. This is absolute accuracy, not pointwise relative accuracy near zeros. Integrating only on the diagonal with weight N also estimates the trace to \(O_d(N^{1-d/2})\), but this supplies no cancellation in the resulting unmarked sector sum and no spectral limit.
