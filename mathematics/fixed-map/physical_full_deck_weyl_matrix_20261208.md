# The complete one-kick Weyl matrix at fixed coupling

**Status.** Analytic project proof (8 December 2026), for the original odd-dimensional frozen map at the literal coupling \(\tau=10^{-80}\). This is a fixed-time statement, not an estimate of the full spectral form factor. The application to signed pairs of Weyl words is given in [Orientation and the cyclic Weyl ramp](physical_weyl_dihedral_ramp_20261208.md).

## 1. Statement

Use the [ordinary midpoint symbol of the unchanged model](fixed_model_symmetry_theorem.md), not the raw trigonometric symbol. Write \(e(t)=\exp(2\pi i t)\), \(G_N=(\mathbb Z/N)^2\), \(d(v)=\operatorname{dist}_\infty(v,N\mathbb Z^2)\), and \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). For integer representatives let
\[
 (W(a,b)\psi)(q)=e(bq+ab/(2N))\psi(q+a/N),\qquad q\in N^{-1}\mathbb Z/\mathbb Z.
\]
Changing representatives changes at most the scalar phase. If \(g=\sum c_{kl}e(kq+lp)\) is the literal midpoint symbol in the cited model, set
\[
 A_z=\sum c_{kl} e(kz_q+lz_p)W(l,k),\qquad K_z=\exp(i\tau N A_z),\qquad K=K_0.
\]
In particular \(U=KM\) with the original cat quantization \(M\).

**Theorem 1.** Put \(c=1/21\). Uniformly in all sufficiently large odd \(N\),
\[
\begin{aligned}
 |\operatorname{tr}_N(K_z^*K_{z+h})|
    &\le C_\tau(1+N\operatorname{dist}_\infty(h,\mathbb Z^2))^{-c}
       &&(z,h\in\mathbb T^2),\\
 |T_{u,v}|:=|\operatorname{tr}_N(W_u^*K W_v K^*)|
    &\le C_\tau(1+d(u)+d(v))^{-c}
       &&(u,v\in G_N).
\end{aligned}
\tag{1}
\]
Moreover \(\sup_{(u,v)\ne(0,0)}|T_{u,v}|\le q_\tau<1\). If \(K=\sum_{w\in G_N}\alpha_w W_w\) in any system of representatives and \(p_w=|\alpha_w|^2\), then
\[
 \sum p_w=1,\quad \max_w p_w\le C_\tau N^{-c},\quad
 \left|\sum_w p_w e_N(\sigma(w,v))\right|\le C_\tau(1+d(v))^{-c},
 \quad e_N(t)=e(t/N).
\tag{2}
\]
Here \(\sigma\) is the alternating form of the Weyl commutator; its sign is immaterial in (2). Composing \(T\) on the input side with the cat's exact Weyl permutation gives the corresponding one-step bound for \(\operatorname{Ad} U\). None of these estimates asserts contraction in operator norm of the physical adjoint itself.

## 2. A mixed position–momentum graph directly on the sampled torus

Let \(p=j/N\) and \(e_p(q)=e(Npq)\) on the position grid with scalar product \(N^{-1}\sum_q\). Strip this plane wave from the output of \(\exp(itN A_0)e_p\) to obtain the exact column \(b_N^t(q,p)\). It satisfies
\[
 \partial_t b_N^t(q,p)=iN\sum_{k,l}c_{kl}e(kq+lp)e(kl/(2N))b_N^t(q+l/N,p),\qquad b_N^0=1.
\tag{3}
\]
The right side makes sense for arbitrary real \(p\) and on every translate of the position grid. Its coefficient after division by \(iN\) is Hermitian: reverse \(l\), conjugate \(c_{kl}\), and use the midpoint phase in (3). Translating \((q,p)\) in (3) multiplies the \((k,l)\) term by \(e(kz_q+lz_p)\). By uniqueness, the stripped output of \(K_z\) on the original input wave is exactly \(b_N^\tau(q+z_q,p+z_p)\). This argument does not assume that continuous \(z\) acts by a discrete physical Weyl translation.

Seek the graph \(\exp(iN\Phi_t)a_t\). The action and transport equations are
\[
 \partial_t\Phi_t=g\left(q,p+\frac{\partial_q\Phi_t}{2\pi}\right),\quad \Phi_0=0,
 \qquad
 \partial_t a_t=i\sum F_{kl}\left[l\,\partial_q a_t+i\pi kl\,a_t+
                \frac i2 l^2(\partial_q^2\Phi_t)a_t\right],\quad a_0=1,
\tag{4}
\]
where \(F_{kl}=c_{kl}e(kq+lp)\exp(il\partial_q\Phi_t)\). Indeed the order \(N\) and order \(1\) terms in (3) are precisely (4): Taylor expand the shift of \(a_t\) and the phase \(N[\Phi_t(q+l/N)-\Phi_t(q)]\) through first order in \(1/N\). The transport velocity \(i\sum l F_{kl}=\partial_p g(q,p+\partial_q\Phi_t/(2\pi))/(2\pi)\) is real on the real slice. Thus \(a_t\) is smooth and nowhere zero (a scalar exponential along a real characteristic).

Here and below the small time is fixed, not replaced by a limit as \(\tau\to0\). The complex estimates in the next section construct the smooth action throughout \(|t|\le\tau\). The finite sum in (3) gives a pointwise residual \(O_\tau(1/N)\) for the graph. The exact column evolution is unitary on every grid fibre by (3), so Duhamel gives
\[
 \|b_N^\tau-\exp(iN\Phi)a\|_{\ell^2_N(q)}\le C_\tau/N,\qquad
 \Phi=\Phi_\tau,\quad a=a_\tau,
\tag{5}
\]
uniformly in \(p\) and in the grid translation. The exact column has norm one. Replacing both columns in any normalized Hilbert–Schmidt inner product therefore costs only \(O_\tau(1/N)\), also after multiplication by unit characters.

## 3. Uniform derivative order, including arbitrary linear detunings

The public [midpoint-symbol formula and Fourier audit](fixed_model_symmetry_theorem.md) give \(|k|\le9,\ |l|\le1,\ |(k,l)|_2<10\) and \(\sum(|\Re c|+|\Im c|)|(k,l)|^2<52\). Directly from that formula, \(|c_{0,1}|=.005\) (the shifted envelope has mean one) and \(\Re c_{1,0}=.05\). It is important that both non-parallel fundamentals survive in \(\Phi\) at the particular \(\tau\).

For complex \(|\Im(q,p)|_\infty\le .20\) the displayed coefficient bounds give \(\|\nabla g\|_\infty<10^{10}\), \(\|D^2g\|<10^{12}\). To construct \(y=(\partial_q\Phi_t)/(2\pi)\) use the characteristic equations
\[
 q'=-g_p(q,p+y)/(2\pi),\qquad y'=g_q(q,p+y)/(2\pi),\qquad y(0)=0
\]
with \(p\) constant. From the strip of width \(.18\) the absolute displacements are at most \(10^{-70}\), and the Jacobian differs from its initial value by less than \(10^{-66}\) during \(|t|\le10^{-80}\) (integrate the first variational equation). Invert the initial \(q\) coordinate on the \(.17\) strip by contraction. Integration at fixed \((q,p)\) of \(g(q,p+y_t)\) now gives a periodic analytic \(\Phi_t\) with \(\partial_q\Phi_t=2\pi y_t\) by the characteristic equations, and
\[
 \|\Phi/\tau-g\|_{.17}<10^{-59}.
\tag{6}
\]
In particular \(\|\nabla\Phi\|_\infty+\|D^2\Phi\|_\infty<10^{-50}\) on the real slice.

Take a shortest lift \(h\ne0\), \(d=|h|_\infty\), and set \(H_h(x)=(\Phi(x+h)-\Phi(x))/(\tau d)\), \(G_h(x)=(g(x+h)-g(x))/d\). Differencing (6) by first-derivative integration and Cauchy's bound gives \(\|H_h-G_h\|_{.15}<10^{-55}\). Choose \(i\) with \(|h_i|=d\), \(t=e_i\). Then
\[
 |(G_h)^\wedge(t)|=|c_t|\,|e(h_i)-1|/d\ge .02.
\]
To get a derivative of order at least **two** at every base point (so a linear carrier cannot spoil the estimate), use \(D_j=(2\pi i)^{-1}\partial_j\) and the polynomial
\[
 P_t(D)=\prod_{\substack{-9\le b\le9\\ b\ne t_1}}\frac{D_1-b}{t_1-b}
         \prod_{\substack{-1\le b\le1\\ b\ne t_2}}\frac{D_2-b}{t_2-b}.
\]
It isolates \(t\) from the support of \(G_h\). The operator \(D_iP_t(D)\) still isolates that monomial, has derivative orders between 2 and 21, and coefficient \(\ell^1\) sum below \(10^{14}\), already by multiplying \((1+|b|)/|t_j-b|\). In normalized derivatives up to order 21 the real-slice Cauchy cost is at most \(21!(2\pi\cdot .15)^{-21}<3\cdot10^{20}\). The error in applying the whole polynomial to \(H_h-G_h\) is therefore below \(10^{-19}\). At every point some mixed derivative of \(H_h\) of order 2 through 21 is bounded away from zero uniformly.

Polarization of the symmetric derivative tensor gives a derivative in a direction from a fixed finite list. Real derivatives of the normalized differences have bounded seminorms, including directional limits as \(d\to0\). Cover by boxes of uniform size and a smooth partition with bounded derivatives, choosing the appropriate derivative on each box. The one-dimensional van der Corput estimate along slices, with a smooth bounded amplitude, gives \(O_\tau((1+Nd)^{-1/21})\) for the integral against \(\exp(iN\tau d H_h(x)+i\ell\cdot x)\), **uniformly** in linear \(\ell\). The derivative orders are at least two; no monotonicity of the first derivative is needed.

## 4. Recovering the complete matrix and its discrete Fourier energy

In the double grid average coming from (5), take two shifted graphs with shifts \(z,z'\) and any grid modulation \(e(\nu\cdot x)\); reduce \(\nu\) to centered representatives modulo \(N\). Sampling on the finite grid is the sum of integrals with phases
\[
 N[\Phi(x+z')-\Phi(x+z)]+2\pi(\nu-Nn)\cdot x,\qquad n\in\mathbb Z^2.
\]
For \(n\ne0\) the gradient in a largest alias coordinate is at least \(c_0 N(1+|n|_\infty)\) by the small slope of \(\Phi\); derivatives of the phase of orders at least two are \(O_r(N)\). Periodic integration by parts and summation give \(O_A(N^{-A})\). For \(n=0\) apply §3, with \(D=N\operatorname{dist}_\infty(z-z',\mathbb Z^2)\). Also, if \(|\nu|_\infty\ge1+D\), the small Hessian of \(\Phi\) makes the integral \(O_A((1+|\nu|_\infty)^{-A})\) by integration by parts, since the non-linear part and its derivatives of each positive order are \(O_r(D)\) and its slope has a very small coefficient. Including (5), the combined bound is \(C_\tau(1+D+|\nu|_\infty)^{-c}\) (the \(N^{-1}\) column error is sufficient). For \(D=0\) the zero-carrier integral is simply bounded and all nonzero carriers have rapid integral decay.

No modulation gives the first assertion of (1). For \(u=(a_1,b_1)\), \(v=(a_2,b_2)\), take the normalized Hilbert–Schmidt product of \(W_uK\) and \(K W_v\). By acting on the output or on the input plane wave, their stripped columns are, up to fixed scalar phases, respectively
\[
 e(a_1p+b_1q)b_N^\tau(q+a_1/N,p),\qquad
 e(a_2p+b_2q)b_N^\tau(q,p+b_2/N).
\]
Thus the effective graph distance is \(D=\max(|a_1|_{\rm deck},|b_2|_{\rm deck})\) and the centered modulation is \(\nu=(b_2-b_1,a_2-a_1)\). By the triangle inequality modulo \(N\), \(D+|\nu|_\infty\) is comparable to \(d(u)+d(v)\). This proves (1).

For fixed integer labels the modulus of the same expression tends to the modulus of
\[
 \int_{\mathbb T^2}|a(x)|^2\exp\!\left(i(-a_1,b_2)\cdot\nabla\Phi(x)
             +2\pi i[(b_2-b_1)q+(a_2-a_1)p]\right) dx.
\tag{7}
\]
This follows from (5), uniform first-order Taylor for the smooth action, and ordinary grid convergence. Here \(|a|>0\) and \(\int |a|^2=1\) by column normalization. Equality in the triangle inequality requires a constant unit phase. Its periods first force \(a_2-a_1=b_2-b_1=0\); the two nonzero coordinate Fourier coefficients of \(\Phi\), by (6), then force \((-a_1,b_2)=0\). Thus every fixed nontrivial pair has limiting modulus strictly less than one. The bound (1) treats the exterior of one fixed large ball uniformly; inside take a maximum over the finitely many remaining pairs. This proves the claimed \(q_\tau<1\).

Finally \(s_v=T_{v,v}\) is the symplectic Fourier transform of \(p_w\) up to choice of sign: multiply the Weyls in \(\operatorname{tr}_N(W_v^*K W_v K^*)\) and use orthogonality. Inverting the finite transform gives \(\max p_w\le N^{-2}\sum_v|s_v|\le C_\tau N^{-c}\); Parseval for \(K\) gives \(\sum p_w=1\). This proves (2).

**A one-slot consequence.** In an arbitrarily long word with fixed surrounding unitaries, let one kick vary over \(M\) distinct translates \(z=z_0+w/N\). For any \(B\) of normalized Hilbert–Schmidt norm one,
\[
 M^{-1}\sum_z|\operatorname{tr}_N(B^*K_z)|^2\le C_\tau M^{-1/42}.
\]
The Gram matrix entries are the first scalar in (1). A lattice ball of deck radius \(r\) holds \(O((1+r)^2)\) translates, so its normalized absolute row and column sums are \(O_\tau(M^{-c/2})\); apply the Schur test. There is no conclusion for an individual specified translate or for a distinct surrounding \(B_z\) chosen to cancel each \(K_z\).
