# Exact real-winding Poisson integrals and genuine bulk stationary modes in the native 0×0 ground problem

Registered scope: **BGS-TRACE-938**.

A direct signed ground-channel representation and a real obstruction to the proposed all-displacement nonstationarity strategy, not an abstract substitute map. In an open positive-density set of actual high-order displacement labels, with linearly many centered nonzero carries after named displacement exclusions, the native winding Poisson integrals have genuine stationary modes. This does not evaluate their stationary contributions or their cancellations across modes/labels. The stationary analysis concerns the specified continuous winding interpolant rather than arbitrary hard masking.

## 1. Exact real winding interpolation, phase gradient and Abel-Poisson identity

Write the actual physical planar lift as \(\widetilde F_\tau(z)=Lz+g_\tau(z)\) with \(g_\tau\) real, periodic, and small in fixed \(C^2\). Set \(A=L^m-I\). Every real twisted winding \(n\in\mathbb R^2\) has a unique interpolating open physical trajectory \(\widetilde F_\tau^m(x(n))=x(n)+n\), close to the bare reference \(X=A^{-1}n\). Indeed write \(x_t=L^tX+\zeta_t\) and impose \(\zeta_m=\zeta_0\); solve
\[
 \zeta_{t+1}-L\zeta_t=g_\tau(L^t X+\zeta_t),\quad 0\le t<m.
\]
The cyclic inverse on the adapted coordinate sup norm is uniformly bounded (fixed stable/unstable geometric series); the true \(C^1\) perturbation makes it a strict contraction. Any trajectory with this winding obeys that same equation, so all are obtained. Never iterate a fractional deck transformation as though it commuted with F: this is one open physical orbit, with the displayed periodic CORRECTION to its real bare reference. For integer n modulo \(A\mathbb Z^2\) it gives exactly the original rooted periodic points. \(x(n+A a)=x(n)+a\) for integer a by periodic forcing. In particular \(x(n)-A^{-1}n\) is a smooth \(A\mathbb Z^2\)-periodic field.

Use the actual generating function and action
\[
 S(n)=\sum_{t<m} F_{\rm gen}(q_{t+1},q_t)-n_p(q_0+n_q/2).
\]
The end relation in the interpolation is \(q_m=q_0+n_q,\ p_m=p_0+n_p\), and the derivatives of the generating function are the exact momenta. Telescoping the differential of the first sum yields \(p_m\,dq_m-p_0\,dq_0=n_p\,dq_0+p_m\,dn_q\). Thus
\(\partial_{n_q}S=p_0+n_p/2,\ \partial_{n_p}S=-q_0-n_q/2\).
Odd N identifies physical root sign \((-1)^{n_qn_p}\) with \(e_N^{\rm phase}(n_qn_p/2)=e^{2\pi iN n_qn_p/2}\) at integer n. Set \(\Phi(n)=S(n)+n_qn_p/2\). For any exact displacement \(v\in G_m=\mathrm{Fix}L^m\) choose a real representative \(v\) and the corresponding integer \(w=Av\). Define
\[
 \mathcal D_w(n)=\Phi(n+w)-\Phi(n)-w_p n_q,\quad
 \nabla_n\mathcal D_w=J(x(n+w)-x(n)),\qquad J(q,p)=(p,-q).
\]
The removed integer term is exactly invisible at integer n. The derivative is periodic, and its average is \(Jv\), since the periodic field \(x(n)-A^{-1}n\) cancels in the translation difference. Hence \(\mathcal D_w(n)-Jv\cdot n\) is genuinely periodic: for each lattice period the change is constant in n, whose value is its mean-gradient dot that period. Also \(A^TJv=-J L^{-m}w\in\mathbb Z^2\) by symplectic covariance, so \(e^{2\pi iN\mathcal D_w(n)}\) is exactly periodic over \(A\mathbb Z^2\). This carries all odd winding information, not merely a formal principal shift.

Let \(a_w(n)\) be the actual ground amplitude pair without its action phase, extended continuously over this large torus by evaluating the true fields \(-\phi/2+q_{0,h}\) along the two open paths for m dates and taking one conjugate. On the exact integer periodic samples it is the real original ground coefficient pair amplitude including the complex scalar phase, by the already validated W6 ground reduction. Its extension is periodic (telescoping original integer deck), nonzero, and C^σ, not assumed analytic. Then the exact displacement subtotal is
\[
 C^0_m(v)=\sum_{n\in\mathbb Z^2/A\mathbb Z^2}a_w(n)e^{2\pi iN\mathcal D_w(n)}
 =\lim_{\delta\downarrow0}\sum_{k\in\mathbb Z^2} e^{-\pi\delta |k|^2}
  \int_{\Omega_A} a_w(n)\exp\{2\pi i[N\mathcal D_w(n)-k\cdot n]\}\,dn .
\]
Here \(\Omega_A\) is any fundamental cell, ordinary Lebesgue measure. Proof: convolve on the large torus by its physical-coordinate heat kernel \(\exp(-\pi\delta|A^{-T}\ell|^2)\); its uniform convergence to the continuous integrand at fixed N,m is standard approximate identity. Integer-root Fourier summation retains exactly frequencies \(\ell=A^Tk\); the number of roots cancels the Fourier normalization \(|\det A|^{-1}\). No unproved absolute summability of unregularized Poisson series.

## 2. First literal kick response in two genuinely free scaled seam coordinates

Use eigenvectors \(e_u=(-\sqrt2,1)\), \(e_s=(\sqrt2,1)\) of L (fixed adapted basis, not differentiating a rough conjugacy). Let \(Y=L^mX\). On any scaled box vary \(X=X_*+s e_s+\lambda^{-m}u e_u\), so \(Y=Y_*+\lambda^{-m}s e_s+u e_u\). Bare reference \(L^t X\) has derivatives bounded by a fixed constant in these two scaled variables for every \(0\le t\le m\). The actual time-\(\tau/(2\pi)\) fixed-symbol kick has
\[
 g_\tau=\tau g_1+O_{C^2}(C_0\tau^2),\qquad
 g_1=( -a_p,a_q)\circ L/(2\pi)
\]
in the Hamilton-Jacobi convention of exact_amplitude.md (a fixed opposite global sign would not change the result). A generous \(C_0=10^{25}\) suffices for this estimate: differentiate the exact time integral twice in physical coordinates using \(|k|+|l|\le9,\ \sum|a_{kl}|<2\) (bounds \(2(2\pi\cdot9)^j\) for each fixed j through four), fixed coordinate transforms and the fixed tiny-time derivative bound. Page-level explicit floating fitting not needed. The periodic inverse equation and its first scaled derivatives now give uniformly
\[
 \zeta_0(n)=\tau\,\zeta^{(1)}_0(n)+O_{C^1_{\rm sc}}(C_2\tau^2),\qquad C_2\le10^{30}.
\]
Indeed the derivatives of \(g_\tau\) are \(O(\tau)\), the forcing-reference derivatives uniformly bounded, and the same cyclic inverse is \(O(1)\); compare the genuine nonlinear equation and its derivative to the exact first-order linear one. This remains uniform m, hence is not a small-\(\tau m\) perturbation assertion.

The linear exact solution \(\zeta^{(1)}_0=-(L^m-I)^{-1}\sum_{t<m} L^{m-1-t}g_1(L^tX)\) has unstable component
\(-[1-\lambda^{-m}]^{-1}\sum_{j=0}^{m-1}\lambda^{-j-1}g_{1,u}(L^jX)\)
and stable component
\([1-\lambda^{-m}]^{-1}\sum_{k=0}^{m-1}\lambda^{-k}g_{1,s}(L^{-1-k}Y)\).
For the displaced pair, the bare endpoints change by \(X\mapsto X+v,\ Y\mapsto Y+L^mv\), with \(L^mv\equiv v\) mod integers; no alias in the periodic physical g1. Introduce the absolutely convergent fixed torus fields
\[
 G_u(X)=-\sum_{j\ge0}\lambda^{-j-1}g_{1,u}(L^jX),\qquad
 G_s(Y)=\sum_{k\ge0}\lambda^{-k}g_{1,s}(L^{-1-k}Y).
\]
The first has continuous \(e_s\)-derivative by the \(\lambda^{-2j}\) bound, the second continuous \(e_u\)-derivative by \(\lambda^{-2k}\). Their opposite derivatives need NOT exist globally; in the finite cyclic sums they come with the extra scaled factor \(\lambda^{-m}\) and are \(O(m\lambda^{-m})\) by explicit termwise bounds. Thus in the scaled coordinates the pair displacement is
\[
 x(n+w)-x(n)
 =v+\tau[\Delta_vG_u(X)e_u+\Delta_vG_s(Y)e_s]
   +O(\tau^2+\tau\lambda^{-m}),
\]
and its scaled Jacobian, in the indicated output basis and input order (s,u), has the derivative matrix
\[
 \tau\,\mathrm{diag}\big(\partial_{e_s}\Delta_vG_u(X),
                         \partial_{e_u}\Delta_vG_s(Y)\big)
 +O(C_2\tau^2+C_3\tau m\lambda^{-m}).
\]
Do not differentiate the limiting G fields in their rough opposite directions to reach this formula; use the finite sums and contractive Green first. In particular these are two independent continuous degrees of freedom even though X and Y are on one classical reference, because the two virtual seam coordinates are scaled separately.

## 3. Actual open gradient image and surviving displacement density

The literal Fourier coefficient \(a_{(7,1)}\) has modulus \(1/400\). Its g1 Fourier vector is \(i(-1,7)a_{(7,1)}\) at \(L^T(7,1)=(19,-25)\). Both projections on \(e_u,e_s\) are nonzero: coefficients of \((-1,7)\) are \((7+1/\sqrt2)/2,(7-1/\sqrt2)/2\). Therefore \(G_u\) has a nonzero coefficient at \((19,-25)\), contributed uniquely by \(j=0\) at this literal mode; a later collision would require \(L^{-jT}(7,1)\) in the kick support, impossible since the first \((23,31)\) and later positive iterates grow past the degree 9 bound. \(G_s\) similarly has a nonzero coefficient at \((7,1)\) uniquely at \(k=0\); a later collision would require \(L^{kT}(7,1)\) in support, but first \((19,-25)\), then its signed cone grows. The two derivatives above multiply by nonzero factors \((19,-25)\cdot e_s\) and \((7,1)\cdot e_u\), respectively.

Pick one \(v_*\) with both \(e((19,-25)\cdot v_*)=e((7,1)\cdot v_*)=-1\); the independent integer forms give a surjective finite torus map. At this v each directional derivative has a Fourier coefficient of magnitude \(>10^{-3}\) (explicit projection and derivative factors above), so it has a point where its absolute value is at least that large. Choose separate small physical neighborhoods \(U,V\) about such X,Y, and an open displacement neighborhood \(\mathcal V\ni v_*\); by continuity the respective derivatives keep their signs and a strict bound \(>c_0\) uniformly on these neighborhoods. They can also be chosen with oscillation as small as \(c_0/8\) from one fixed value. Mixing of the bare cat with respect to area ensures \(X_*\in U\) with \(Y_*=L^m X_*\in V\) for all sufficiently large m; use smaller sub-neighborhoods first to obtain a fixed scaled square around this base contained in the original U,V. Standard elementary proof of mixing here is Fourier decorrelation of fixed integer frequencies under \(L^{mT}\) followed by smooth approximation. The base need not be a periodic X; it is a real interpolation center of the exact Poisson integral.

On this fixed scaled square \(\tau^{-1}D_{s,u}(x(n+w)-x(n))\) is uniformly within a small fraction of one invertible real diagonal matrix, independently of v in \(\mathcal V\). The \(O(10^{30}\tau)\) error is much smaller than the fixed lower derivatives, then \(m\lambda^{-m}\) is negligible. The image contains a fixed ball of radius \(c\tau>0\) in actual displacement coordinates, by solving for targets near the centre with the inverse of that diagonal matrix as a contraction (shrink the square if needed). The same is true after J, for the ACTUAL gradient image of \(\mathcal D_w\). For all large N this disk contains points of \(N^{-1}\mathbb Z^2\), at least \(c'(N\tau)^2\). Each gives a genuine stationary mode \(N\mathcal D_w-k\cdot n\) with nondegenerate local derivative of gradient (the scaled-to-winding map is invertible). This is an existence result, not a stationary-phase error bound uniform in m or a lower bound for coherent sums. In the exact Poisson integral the extended ground amplitude is nonzero at these points.

Finally \(G_m\) equidistributes on the torus: Fourier at fixed nonzero \(\ell\) survives only if \(\ell\in A^T\mathbb Z^2\), which is impossible for all sufficiently large m. Indeed \(A^{-T}\ell\) tends to the negative stable-dual projection of \(\ell\); if integral infinitely often its limit is an integer in an irrational eigenline, hence zero, which would put the nonzero integer \(\ell\) in the other irrational eigenline. Hence \(\mathcal V\cap G_m\) has positive fraction of the exponentially many displacement labels. Carry-word injectivity bounds the number with \(\sigma(v)\le .05m\) by \(\exp[(H_{\rm bin}(.05)+.05\log80+o(1))m]\), exponentially smaller than \(\lambda^m\). The proved sparse/low-template and polynomial-order dressed torsion displacement lists are subexponential; excluding them and their reroot-equivalent directions leaves a positive fraction. For each such v, any OTHER relative-origin hit in one of these lists occurs for at most \(\mathrm{poly}(m)\exp(o(m))\lambda^{m/2}\) integer base roots, by the proper-divisor fibre count, so not an almost-all loss on that displacement. This does NOT assert that a stationary point survives an arbitrary prescribed interpolation of an extra hard pair mask or that every integral contributes with one sign.

Conclusion: a nonzero exact degree and near-linearity do not force native oscillatory torus nonstationarity across the true dense survivor. Uniform integration by parts over all Poisson modes is falsified already by actual resonant stationary modes for linearly dense, non-torsion displacement labels. To use this representation for the signed \(-4/3\), one must keep and coherently combine the stationary contribution across modes and displacement labels, or impose a separately justified full-strength localization that changes the stationary geometry. Existing short-packet nonstationary root arguments are consistent with this: they restrict the cyclic support and/or transfer to a different torus test before integrating, and do not control this all-displacement winding Poisson phase.

## 4. Exact echo regrouping of stationary phases, not an automatic saddle cancellation

At any stationary alias \(k\), put \(\delta=-J k/N\), so \(y=x+\delta\). If \(G=\widetilde F^m\) is the lift, stationarity is exactly
\[
 H_\delta(x):=G(x+\delta)-G(x)-\delta=w .
\]
This is a fixed point with deck w of the classical chord echo \(\mathcal E_\delta=T_{-\delta}\circ G\circ T_\delta\circ G^{-1}\) based at \(z=G(x)\). Conversely a fixed point satisfying the same chosen lifts gives a stationary point. The echo derivative obeys \(\det(I-D\mathcal E_\delta(z))=\det(DG(x)-DG(y))=\det DH_\delta(x)\), since \(\det DG=1\) and dimension two. If \(M_x=D_n x(n)=(DG(x)-I)^{-1}\), \(M_y=D_n x(n+w)\), then
\[
 \operatorname{Hess}_n\mathcal D_w=J(M_y-M_x),\qquad
 M_y-M_x=M_y(DG(x)-DG(y))M_x.
\]
This is an exact winding Hessian identity, not a small-\(\tau\) approximation.

For a convenient continuous amplitude extension, replace each factor \(e^{-S_m\phi(x)/2}\) in §1 by
\[
 |\det M_x|^{1/2}(1-e^{-S_m\phi(x)}).
\]
They agree EXACTLY at integer windings by the periodic symplectic determinant identity and positive multipliers. Both extensions are continuous and periodic in real winding: \(DG-I\) is invertible by the open Green equation/differentiation, and \(S_m\phi\) is just evaluated along the open interpolant. The true ground q fields are retained. The algebraic stationary-phase prefactor \(a_w/\sqrt{|\det\operatorname{Hess}_n\mathcal D_w|}\) then cancels the two M determinants and has precisely the chord echo geometric half-density \(|\det DH_\delta(x)|^{-1/2}\), multiplied by the two displayed factors \(1-e^{-S_m\phi}\) and the true q scalar. This observation does not require, or prove, a uniform stationary-phase expansion over all exponentially many echoes.

The stationary action agrees modulo \(1/N\) as well. Denote by \(S_{\rm op}(x)\) the open generating sum, \(z=G(x)\), and let \(z_q=q_x+n_q\). Direct substitution into the exact winding phase gives
\[
 \mathcal D_w(n)- (k/N)\cdot n
 =S_{\rm op}(y)-S_{\rm op}(x)-\delta_p n_q-w_p(z_q+\delta_q).
\]
In midpoint gauge the action primitive of translation by d is \(d_p(q+d_q/2)\). The echo path starts z, goes backwards to x, translates to y, runs forward to \(z+\delta+w\), then translates to \(z+w\). Its two translation contributions sum to \(-\delta_p(n_q+w_q)\), and the final geometric deck term plus the odd parity is \(-w_p z_q\), in the same convention as §1. The echo action is therefore \(S_{\rm op}(y)-S_{\rm op}(x)-\delta_p(n_q+w_q)-w_p z_q\). The difference from the winding saddle action is \(\delta_p w_q-w_p\delta_q=\det(w,\delta)\), an integer multiple of \(1/N\) for the actual k. Thus grouping stationary terms by \(\delta\) is grouping by true quantum chord shift, not by an arbitrary dephasing statistic. A full Weyl twirl of the resulting unrestricted echo traces would, of course, give the original squared trace; it is not itself a cancellation estimate for the hard survivor.

Exact exchange gives the limited symmetry: \((w,k,n)\mapsto(-w,-k,n+w)\) sends the phase to its negative modulo integer terms, since \(\mathcal D_{-w}(n+w)=-\mathcal D_w(n)+w_p w_q\) and \(k\cdot w\in\mathbb Z\). The amplitudes conjugate. This yields twice a real part, not opposite weights with a common real phase. Also \(w\mapsto w+A a\) just relabels \(k\mapsto k+N J a\) under the same physical representative; it is not an extra distinct contribution. Topological orientation-degree cancellation \(\sum\mathrm{sgn}\det DH_\delta=0\) at a regular value of \(H_\delta:\mathbb T^2\to\mathbb R^2\) sums different weights from inverse square-root half-density times the complex action and Maslov factor, so does not by itself prove a signed trace estimate. No new equality between the discrete masked echo and a continuous cutoff has been used.

## 5. Genuine stationary aliases also remain under the literal natural phase-space union

This part uses a SPECIFIED smooth extension of the actual natural mark, not an arbitrary extension of a hard pair mask or any q-only ghost claim. For the real winding interpolation, take the genuine lifted open trajectories \(x_t,y_t\), \(0\le t<m\), projected to the torus. Observe the actual phase-space Gaussian over \(I=\{0,\dots,m-g-1\}\) and for \(D_j\) use \(y_{t+j\bmod m}\) with the SAME cyclic date convention as at integer roots. This is a continuous/smooth \(A\mathbb Z^2\)-periodic extension in n of the actual pair mark. Its mirror uses \(x,y\) exchanged, and the original \(W_s=(H+H^T)/2\) is built by the exact Boolean product. On true integer windings it is exactly TRACE-897. The Poisson identity remains valid with amplitude multiplied by this \(1-W_s\), by the same Abel argument for continuous periodic integrands.

Let \(r_N=N^{-1/4}\). For each j, if not all observed phase-space torus distances are \(<r_N\), at least one normalized Gaussian factor is \(\le C e^{-c N r_N^2}\), all others \(\le1\); the latter facts follow from positive Fourier coefficients and the periodized Gaussian tail at this small distance. Thus it suffices to discard alias grid points whose unique chosen-square saddle has a relative origin (either orientation) for which ALL distances are \(<r_N\). We count a larger union of necessary conditions.

If the y-index seam \(m-1\to0\) occurs between two consecutive observed dates, that condition forces \(\mathrm{dist}(n,\mathbb Z^2)\le C r_N\). Indeed \(F(x_t)=x_{t+1}\) and \(F(y_{m-1})=y_m=y_0+n+w\) on the torus, while at those two dates x_t,y_{m-1} and x_{t+1},y_0 are each within \(r_N\). Use fixed Lipschitz bound and \(w\in\mathbb Z^2\). The mirror gives the same condition with \(x_m=x_0+n\). Importantly this is one condition for the UNION of all possible seam origins, not multiplied by their number m. The affine map from the scaled \((s,u)\) square to n has fixed bounded norm and inverse: adapted diagonal entries \(\lambda^{-m}-1\), \(1-\lambda^{-m}\). Thus only O(1) candidate integers n are within the bounded winding square, whose \(Cr_N\) neighborhoods are covered by O(1) scaled disks of radius \(Cr_N\).

If there is no seam, \(0\le j\le g\). For \(j=0\) the distance of \(x_0,y_0\) is bounded below (shrink the chosen open displacement V away from zero, since its two literal Fourier tests are bounded away from 1, and the entire correction is \(O(\tau)\)). For \(1\le j\le g\), all observed distances \(<r_N\) implies \(x_0-y_j\) is \(r_N\)-close to an integer vector. Only O(1) such integers are possible FOR THIS j in the scaled square: the variation of \(x_0-y_j\) across the square is bounded by the bare scaled derivatives and uniform \(O(\tau)\) Green corrections, regardless of its possibly large central lift. Project onto the fixed stable coordinate. Its scaled \(s\) derivative is \(1-\lambda^{-j}+O(\tau)>.8\); the scaled \(u\) derivative is \(O(\tau)\), since the bare u contributions are entirely unstable. The mirror has the same bound on \(y_0-x_j\). Therefore the \(Cr_N\)-sublevel about each candidate projected integer is covered by \(O(r_N^{-1})\) scaled squares of radius \(Cr_N\), by dividing the u-range into r_N intervals: any two sublevel points in one interval differ in s by at most \(Cr_N\) from monotonicity and the uniform u derivative. Merely using O(1) for the u derivative would also suffice. This does not assume the zero set is connected.

The native gradient map \(\nabla_n\mathcal D_w\) is \(C\tau\)-Lipschitz in the scaled square, by the same actual Green derivative estimate (bare displacement v is constant). Each covered square has gradient image in a disk of radius \(C\tau r_N\), intersecting at most \(C(1+N\tau r_N)^2\) grid points \(k/N\). Sum the O(1) seam disks and the O((g+1)/r_N) no-seam squares including mirrors. The number of discarded aliases is at most
\[
 C(1+(g+1)/r_N)(1+N\tau r_N)^2=o((N\tau)^2),
\]
since \(g=O(\log N)\), \(r_N\log N\to0\), and fixed \(\tau>0\) gives \(N\tau r_N\to\infty\). For all remaining \(\gtrsim (N\tau)^2\) aliases per admitted displacement, the exact natural mark AT THE REAL SADDLE satisfies \(W_s\le C m e^{-c\sqrt N}\) by the pointwise union bound in both orientations. Hence the canonical natural-complement amplitude has \(1-W_s=1-O(e^{-c'\sqrt N})\) at those saddles; it is not merely pointwise nonzero. This gives a direct stationary obstruction on the actual specified phase-space natural-complement interpolation, still no statement for q-only without its ghost analysis, for hard extra survivor masks, for a uniform stationary-phase expansion, or for the coherent signed value.
