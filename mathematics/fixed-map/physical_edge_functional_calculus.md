# Arbitrary Hölder functions of the actual unitary edge; quantitative infinite fluctuation rank

**BGS-TRACE-412 (scoped).**

Use the original odd-\(N\) kicked torus at the literal \(\tau=10^{-80}\). Let \(E=E_{N,+}\) be the actual unitary norm-limit endpoint, \(U=U_N\) the Floquet unitary, \(F\) its inverse classical map in the [edge convention](marked_sparse_heisenberg_quantum_rate.md), and \(\chi=e^{i\Phi_\tau}:\mathbb T^2\to\mathbb S^1\). For any fixed real \(f\in C^\alpha(\mathbb S^1)\), \(0<\alpha\le1\), put
\[
 m_f=\int f(\chi)\,dx,\qquad
 A_{f,N}=f(E)-m_f I,\quad
 B_{f,N}=\sum_{j<T} U^{-j}A_{f,N}U^j,\quad
 b_{f,T}=\sum_{j<T}(f(\chi\circ F^j)-m_f),\qquad T=\lfloor c\log N\rfloor .
\]
This is unitary spectral functional calculus: \(\operatorname{Re}E,\operatorname{Im}E\) commute **exactly at one time**, so no ordering convention is needed even for nonlinear functions of the two quadratures. The sums for distinct \(f\) need not commute. These matrices are not Floquet eigenphases.

**Theorem.** For all sufficiently small fixed \(c>0\), the actual scalar empirical eigenvalue law of \(B_{f,N}\) has unscaled \(W_2\) distance \(O_{\tau,f}(N^{-\eta_f})\) from \((b_{f,T})_*dx\), along all odd dimensions. With the same \(c\), the log-Laplace transforms differ by at most \(C_{\tau,f}|s|N^{-\eta_f}\) for **every** real \(s\), even varying. A common \(c\) works for the one-edge family; the power and constants need not be uniform as the Hölder exponent tends to zero. Consequently the scalar Gaussian, large-deviation, moderate-deviation, and fixed-cumulant conclusions below apply. The Green–Kubo form on real trigonometric-polynomial functions of this one endpoint has **infinite rank**. More quantitatively, its rank for trigonometric degree at most \(D\) is \(\Omega(D/\log D)\), even restricting to ordinary polynomials in \(\operatorname{Im}E\) alone. This is a fixed-observable fluctuation-rank statement, not a Gaussian limit uniform for degree or dimension of the observable space increasing with \(N\).

## 1. One common unitary dilation estimate, uniformly over the clocks

Use the positive \(N^2\)-packet tight frame \(v_x\) at grid points \(X_N\) from [the scalar operator theorem, §§1–3](physical_edge_operator_thermodynamics.md). Its analysis map \(V:\mathbb C^N\to\ell^2(X_N)\) is \((V\psi)(x)=N^{-1/2}\langle v_x,\psi\rangle\); \(V^*V=I\) and \(Q(a)=V^*M_aV\), where \(M_a\) is diagonal grid multiplication. This single \(V\) does **not** depend on \(f\), \(j\), or the state. Set \(W_j=U^{-j}EU^j,\ a_j=\chi\circ F^j|_{X_N}\). For \(0\le j<T\), use the single-sign word estimate and finite-time Egorov (3)–(4) of [the sparse-time note](marked_sparse_heisenberg_quantum_rate.md) with \(R=\lfloor c_R\log N\rfloor\). They compare \(W_j\) in operator norm to \(\mathrm{Op}_N(e^{i\Phi_{\tau,R}}\circ F^j)\) with error \(C(\lambda^{-R}+N^{-1}e^{C(R+T)})\). The smooth symbol has \(C^6\) norm \(\le Ce^{C(R+T)}\). Its uniform distance from \(a_j\) is \(C\lambda^{-R}\). Combining the frame Weyl-to-positive comparison and its pointwise packet residual, for some \(\delta=C_\tau N^{-\gamma}\), \(\gamma>0\), we have simultaneously
\[
 \|W_j-Q(a_j)\|\le\delta,\qquad
 \sup_{x\in X_N}\|(W_j-a_j(x))v_x\|\le\delta .                           \tag{1}
\]
Choose \(c_R,c\) small for these fixed derivative orders. There is no smoothness assumption on the limiting \(\chi\).

Both \(W_j\) and \(M_{a_j}\) are **exactly unitary**. It follows that
\[
 \|VW_j-M_{a_j}V\|^2
  =\|2I-W_j^*Q(a_j)-Q(a_j)^* W_j\|\le2\delta.                            \tag{2}
\]
The same defect applies to adjoints, by multiplying by the two unitaries. Telescoping now gives \(\|V W_j^n-M_{a_j}^n V\|\le |n|\sqrt{2\delta}\) for every signed integer \(n\), without paying a derivative cost at each power or an exponential in its degree.

For completeness let \(F_H\) be the usual mass-one Fejér kernel of degree \(H\), and use the normalized Jackson kernel \(J_H=F_H^2/\int F_H^2\) of degree \(2H\). With \(n=H+1\), \(\int F_H^2=(2n^2+1)/(3n)\), and \(J_H(t)\le C\min(n,n^{-3}|t|^{-4})\) on \([-\pi,\pi]\). Splitting at \(1/n\) gives \(\int |t|^\alpha J_H(t)\le C_\alpha n^{-\alpha}\), **including** the Lipschitz endpoint \(\alpha=1\). For \(p_H=f*J_H\), we have \(\|p_H-f\|_\infty\le C_\alpha [f]_\alpha H^{-\alpha}\) and \(|\widehat p_H(n)|\le\|f\|_\infty\). Unitary functional calculus and (2) give
\[
 \|V f(W_j)-M_{f(a_j)}V\|
 \le C_\alpha\|f\|_{C^\alpha}\{H^{-\alpha}+H^2\sqrt\delta\}
 =O_{\tau,f}(N^{-\gamma\alpha/(2(2+\alpha))})                            \tag{3}
\]
by choosing \(H\asymp\delta^{-1/(2(2+\alpha))}\). Constant \(f\) is exact. This elementary estimate is not asserted to be an optimal operator-Hölder exponent. Multiplying by \(V^*\) compares \(f(W_j)\) to its positive quantization in operator norm. A complementary vector estimate needs no polynomial approximation: the spectral measure \(\mu_{j,x}\) of \(W_j\) in \(v_x\) gives
\[
 \|(f(W_j)-f(a_j(x)))v_x\|^2
 \le C [f]_\alpha^2\int|\zeta-a_j(x)|^{2\alpha}d\mu_{j,x}(\zeta)
 \le C [f]_\alpha^2\,\delta^{2\alpha}.                                    \tag{4}
\]
Here chordal and shorter angular distances are equivalent; the last step is concavity of \(t^\alpha\) and (1). Unitary functional calculus also guarantees \(f(W_j)=U^{-j}f(E)U^j\).

## 2. Spectrum, pressures and cumulants of each genuine Hermitian sum

Sum (3)–(4) over the logarithmic clocks. The cost \(T\) is absorbed by reducing the power. The real grid function \(b=b_{f,T}|_{X_N}\) then satisfies
\[
 \|VB_{f,N}-M_bV\|+\|B_{f,N}-Q(b)\|
        +\sup_x\|(B_{f,N}-b(x))v_x\|\le C_{\tau,f}N^{-\eta_f}.
\]
Inside a grid cell, \(|b_{f,T}(y)-b(x)|\) is also a negative power: if \(\chi\) has Hölder exponent \(\beta>0\), each term is controlled by \(C(\operatorname{Lip}(F)^T/N)^{\alpha\beta}\), times \(T\) in the sum. If necessary decrease \(c\) independently of \(\alpha,f\). Sampling eigenvector labels conditional on \(v_x\) and jittering to area gives the \(W_2\) theorem by the exact spectral second-moment identity. The frame lower Jensen comparison for \(B_{f,N}\) and the upper scalar Jensen comparison for \(Q(b)\), together with min–max eigenvalue stability and the relative cell comparison, give the global all-real-tilt bound as in [the scalar proof](physical_edge_operator_thermodynamics.md). The same estimates approximate both spectral extrema by the extrema of the actual \(b_{f,T}\) to power accuracy, and give the absolute complex comparison \(O_{\tau,f}(|z|e^{CT|\Re z|}N^{-\eta_f})\). In particular no commutation of different sums was used.

Write \(g_f=f\circ\chi-m_f\), \(\Lambda_f(s)=P_F(-\phi+sg_f)-P_F(-\phi)\), where \(\phi\) is the unstable log-Jacobian for physical area. At this **fixed \(\tau\)** the Hölder Gibbs transfer makes \(\Lambda_f\) locally real analytic on all real \(s\); its tilt derivatives give the actual time cumulants. The pressure is not in general analytic in the **coupling** for nonsmooth \(f\). The full speed-\(T\) LDP for \(B_{f,N}/T\) has rate \(\Lambda_f^*\), by the relative comparison and Gibbs cylinder bound. If \(v_f=\Lambda_f''(0)>0\), the spectrum divided by \(\sqrt T\) converges to \(\mathcal N(0,v_f)\), with the usual Berry–Esseen order and the full moderate-deviation law at every \(1\ll a_N\ll\sqrt T\). Its fixed \(p\)-th cumulant (\(p\ge2\)) equals \(T\Lambda_f^{(p)}(0)+O_{\tau,f,p}(1)\) by the [two-sided endpoint and power-coupling argument](physical_edge_cumulant_hierarchy.md). Eigenbasis diagonals of \(U_N\) get only the Jensen **upper** deviations. All of these statements hold for every fixed pencil in a finite collection of \(f\)'s; classical mixed cumulants are obtained by polarization. They are not joint sharp quantum measurements. If \(v_f=0\), the centered Hölder source is a real time coboundary, the classical sum is bounded, the same operator-norm upper/lower extremal comparison bounds \(B_{f,N}\), and the \(\sqrt T\)-scaled limit is the point mass at zero. In particular “nonconstant somewhere on the whole circle” is not a sufficient positivity condition.

## 3. Infinite rank from periodic support, with actual constructive degrees

Let \(\eta_{\mathcal O}\) be the pushforward under \(\chi\) of uniform measure on a periodic orbit. A zero-variance centered Hölder pencil has zero sums on all these orbits: the coded zero-variance criterion gives a real coboundary on the finite mixing Gibbs code, and a periodic point of period \(n\) lifts after a finite multiple \(jn\), implying the base period sum already vanishes. Conversely coincident periodic means force a physical Hölder coboundary plus a constant by Livšic. Thus linear independence of any matrix of differences of periodic averages suffices for positive definiteness of the corresponding covariance. General specification theorems about density of periodic *probabilities* are unnecessary here; compare the context of [Sigmund's work on Axiom A invariant measures](https://homepage.univie.ac.at/karl.sigmund/publications.html). For this cat, every rational grid point is periodic under the integral unimodular automorphism; structural conjugacy makes physical periodic **points** dense.

The physical phase is continuous, equals zero at the protected fixed point, has \(|\Phi_\tau|<41|\tau|<\pi\), and on the protected true two-cycle its average divided by \(\tau\) is \(>19\) [by direct calculation](physical_edge_joint_law.md). Hence its image is a nontrivial interval, and the support of the area-pushforward is the whole corresponding arc: any open relative neighborhood meeting the image has a nonempty open preimage and positive area. Inductively choose a periodic orbit with a phase value absent from the finite union of all previous orbit supports. This is possible on any remaining open portion of the arc by density. Its probability measure has a new atom and is not in the linear span of the earlier measures. This rules out finite affine dimension of the periodic pushforwards, with no weak-limit or genericity assumption.

There is an effective lower bound already for polynomials of one measured coordinate. Put \(Y(z)=\operatorname{Im}(z)/\tau\). On the linear labeled torus the function \(G=Y\circ\chi\circ H_\tau\) has \(C^{1/4}\) norm \(<4001\) in eigen coordinates by [the larger source bound, §2](physical_edge_cumulant_hierarchy.md). Its range contains \([0,18]\): a point of the cited two-cycle has \(\Phi_\tau/\tau>19\), and \(|\sin u-u|\le|u|^3/6\) there. Write
\[
 \lambda^m=a_m+b_m\sqrt2,\quad \lambda=3+2\sqrt2,\quad
 S^m=\begin{pmatrix}a_m&2b_m\\ b_m&a_m\end{pmatrix},\qquad q_m=2b_m .
\]
The relation \(a_m^2-2b_m^2=1\) yields
\[
 S^{2m}-I=q_m\begin{pmatrix}2b_m&2a_m\\a_m&2b_m\end{pmatrix}.
\]
Thus every point of the entire \(q_m\)-grid is fixed by \(S^{2m}\) and by its inverse. Also \(q_m=(\lambda^m-\lambda^{-m})/\sqrt2>5^m/2\) for \(m\ge1\). Every torus point has an original-coordinate grid neighbor within \(1/(2q_m)\) in sup norm. The inverse eigenbasis matrix has row sums \(1/2+1/(2\sqrt2)<1\), so the same bound works in the required quotient eigen metric. Therefore the grid values of \(G\) form a \(4001\,5^{-m/4}\)-net of \([0,18]\) (centers may lie outside); there are at least \((9/4001)5^{m/4}\) **distinct** grid values. All are achieved on true periodic orbits of length \(\le2m\).

Given a fixed integer \(k\ge1\), set \(u=\lceil\log_5(1000(k+1))\rceil,\ m=8u\). The preceding lower bound exceeds \(2mk+1\): \(5^{m/4}\ge10^6(k+1)^2\) and \(u\le5+k\). Start with \(\mathcal O_0\) the protected zero fixed orbit. After \(j-1\) choices the union \(D_{j-1}\) of the real \(Y\)-values on \(\mathcal O_0,\ldots,\mathcal O_{j-1}\) has size at most \(1+2m(j-1)\). Choose another grid orbit \(\mathcal O_j\) containing a value not in it. The explicit test
\[
                         f_j(z)=\prod_{a\in D_{j-1}}(Y(z)-a)^2
\]
is nonnegative, vanishes on all previous orbit supports, and has strictly positive average on \(\mathcal O_j\). Therefore the \(k\times k\) matrix \(\int f_j\,d(\eta_{\mathcal O_i}-\eta_{\mathcal O_0})\) is triangular with positive diagonal. The Green–Kubo covariance of \(f_1,\dots,f_k\) is strictly positive definite. To avoid deciding exact coincidences one may use the multiset of previous values with multiplicity; the same degree bound holds. The degree of each test as a polynomial of \(Y\), hence its trigonometric degree, is at most
\[
                2+4m(k-1)=2+32(k-1)\lceil\log_5(1000(k+1))\rceil .         \tag{5}
\]
Inverting (5) gives the claimed \(\Omega(D/\log D)\) lower bound. No uniform conditioning of these covariance matrices or uniform semiclassical law for \(k=k(N)\) is asserted.

## 4. A single genuine sequential unsharp measurement of the entire path

There is also an operational joint statement, distinct from a simultaneous sharp measurement of multiple sums. Fix any finite partition of unity \(p_1,\ldots,p_s\ge0\) by Hölder functions on the endpoint circle. At times \(j=0,\ldots,T-1\) perform the actual unsharp endpoint measurement with Lüders Kraus operators \(K_{a,j}=\sqrt{p_a}(W_j)\) in the Heisenberg picture. The probability of a record is the usual time-ordered quantum instrument probability, not a product of one-step marginals. The square roots are Hölder with at least half the original exponent by \(|\sqrt u-\sqrt v|\le\sqrt{|u-v|}\).

For **any** input density \(\rho\), compare this record with a classical hidden grid point \(x\) distributed as \(\|\,|x\rangle\langle x|V\rho^{1/2}\|_{\mathrm{HS}}^2=N^{-1}\langle v_x,\rho v_x\rangle\), followed by conditionally independent reads of \(p_a(\chi(F^jx))\). The two full length-\(T\) record laws have total variation distance \(O_{\tau,p}(T\sqrt{s}\,N^{-\eta})\) for some \(\eta>0\), uniformly in \(\rho\). In fact each quantum record isometry \(K_j\psi=\sum_a |a\rangle K_{a,j}\psi\) and its classical counterpart \(\widetilde K_j=\sum_a |a\rangle M_{\sqrt{p_a}(a_j)}\) are exact isometries. Equation (3) bounds \((I\otimes V)K_j-\widetilde K_j V\) in norm by the square root of the sum of the \(s\) squared defects. Telescope the composed isometries, retaining all earlier record registers as identities. The total joint-vector error is at most the sum of these single-clock bounds, **not exponential in the number of records**. Measuring those registers and tracing the final state changes probabilities by at most the trace distance; purify a mixed state (and tensor the same intertwining with any spectator identity). The commuting multiplication model has exactly the stated hidden-point record law. At maximally mixed input \(x\) is uniform on the \(N^2\)-grid; jittering it to true area changes path total variation by another negative power via the single-clock Hölder modulus summed over \(sT\). No projective sharp-angle measurement, detector-independent backaction claim, or Heisenberg-time path limit follows.

For separate finite-dimensional commuting *approximants* and their joint statistics see [the common-pinching construction](physical_edge_high_dimensional_joint_law.md). The dilation here lives in a larger space; the estimates distinguish that operational object from a commuting family on the original Hilbert space.
