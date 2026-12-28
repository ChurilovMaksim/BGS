# Strictly subcubic algebraic count in an inverse-log-squared annulus of the literal hard Green monitor

**Registry:** BGS-TRACE-1832. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

This is an upper bound on the algebraic spectrum of a specified monitored finite tensor map. It is not a fixed-radius subcubic count, a lower bound for eigenvalues, an orthogonal decomposition into eigenvectors, or a bound on the unmonitored BGS statistic.

## Result

Let \(D=PQP\) on the retained physical four-endpoint space or the orthogonal complement of its reducing two-dimensional permutation subspace, with \(N=41^n\), \(\tau=10^{-80}\), the actual broad ordinary total-residue aperture of TRACE-1603 and \(Q=(\operatorname{Ad} U_N)^{\otimes2}\). Put \(L=\log N\), \(\lambda=3+2\sqrt2\) and let \(D_2\) be the actual collision dimension. There are constants \(c_0,C>0\) such that at every sufficiently large tower level the number of eigenvalues, counted with algebraic multiplicity, in
\[
  |z|\ge 1-c_0/(\log N)^2
\]
is at most \(C N^{4-(1/2+10^{-160})D_2}\le C N^{3-10^{-161}}\). In particular for every integer \(t\ge1\),
\[
 |\operatorname{Tr}D^t|
 \le C N^{3-10^{-161}}+N^4\exp[-c_0t/(\log N)^2].
\]
The complete **monitored** trace is strictly subcubic already for \(t\ge C'(\log N)^3\) with sufficiently large fixed \(C'\). The constants are not effective claims about accessible tower levels. The smooth-monitor estimate outside a fixed-radius disk gives an almost-cubic, not strictly subcubic, upper bound at that larger annular width.

## 1. Both unitary directions from the literal algebraic projection

Let \(0\le\delta\le1/2\) and let \(J\) be the *orthogonal range projection* onto the full generalized invariant subspace of \(D\) for eigenvalues of modulus at least \(1-\delta\); \(M=\operatorname{rank}J\). The spectral idempotent itself need not be orthogonal. If \(M=0\) there is nothing to prove; otherwise \(J\le P\), also on the indicated reducing complement. As a map on \(J\mathcal H\), \(JQJ\) is exactly the invariant restriction of \(D\). Schur triangularization on that space gives \(\|JQJ\|_{\rm HS}^2\ge M(1-\delta)^2\) without normality. The compressed adjoint has the same Hilbert–Schmidt norm even though the subspace need not reduce \(D\). Hence for **each** \(U=Q,Q^*\),
\[
 \|(I-J)UJ\|_{\rm HS}^2=M-\|JUJ\|_{\rm HS}^2\le2M\delta. \tag{1}
\]
Put \(\Gamma=J/M\), \(\sqrt\Gamma=J/\sqrt M\), and define its actual four-leg product-grid Husimi probability
\[
 \mu_\Gamma(z)=N^{-4}\langle\Gamma_z,\Gamma\Gamma_z\rangle.
\]
There are \(N^8\) centers and \(\sum_z N^{-4}|\Gamma_z\rangle\langle\Gamma_z|=I\).

For one sign \(U\), suppose a subset of centers possesses a witnessing date \(0\le j\le h\) at which \(\|P U^j\Gamma_z\|^2\le C_B N^{-B}\). Then its probability is at most
\[
     2C_B N^{4-B}/M+4h^2\delta. \tag{2}
\]
To see this, take an isometry \(X:\mathbb C^M\to J\mathcal H\), set \(V_j=(JUJ)^j X\), \(\Delta_k=U^{-k}(I-J)U V_{k-1}\). At every date, including zero,
\[
 X=U^{-j}V_j+\sum_{k=1}^j\Delta_k,\quad
 \|\Delta_k\|_{\rm HS}^2\le\|(I-J)UJ\|_{\rm HS}^2\le2M\delta,
\]
because \(V_{k-1}\) takes values in \(J\) and is a contraction. Give each center one witnessing date. In the first term \(\|V_j^*U^j\Gamma_z\|^2\le C_B N^{-B}\). After squaring the sum, only \(h\) terms enter Cauchy. For a fixed \(k\), the frame effects of classes with \(j\ge k\) sum to at most \(I\), by the exact frame identity. Thus the partial-sum contribution is at most \((2h/M)\sum_k\|\Delta_k\|_{\rm HS}^2\). This proves (2); using both signs costs at most a factor two. Neither a reversed compressed inverse nor a repeated factor for the number of classes has been used.

## 2. A multiscale rough trap estimates actual anchor defects without a logarithmic loss

Let \(u_g(z)\) be the signed total of the structural conjugacy coordinates of the four physical centers, and \(Y(z)=\operatorname{dist}_{\mathbb T^2}(u_g(z),0)\). With the uniform expansion ceiling \(\log\Lambda\) of TRACE-1318, put \(J_0=\lfloor3L/(8\log\Lambda)\rfloor\). For each integer \(0\le h\le J_0\) every signed leg has cumulative expanding sum \(\le3L/8\) on every date through \(h\). The true arbitrary-order buffered hard-packet bound of TRACE-1312 applies. If a middle center stays inside the enlarged actual ordinary aperture at every date \([-h,h]\), the structural total, subject to the small conjugacy displacement, stays in a small ordinary lift throughout. Its two linear coordinates at the middle date are bounded by \(C\lambda^{-h}\) from the respective endpoint. This is the deterministic rough trap of TRACE-1318 with a constant independent of \(h\). Therefore \(Y>C\lambda^{-h}\) has a witnessed exit in one of the two signs, and (2) gives, uniformly,
\[
     \mu_\Gamma(Y>C\lambda^{-h})
        \le C'(h+1)^2\delta+C_B N^{4-B}/M.                         \tag{3}
\]
At \(h=0\) the true zero-date hard leakage suffices. The inequalities are valid even if at very short dates the estimate is vacuous.

Let \(D_{\max}\) be the fixed torus diameter. Split into the shell \(Y>C\), the shells \(C\lambda^{-h-1}<Y\le C\lambda^{-h}\), \(0\le h<J_0\), and the last ball. Multiplying the probability from the *next smaller* ball's complement by the *current* squared radius gives
\[
 \int Y^2\,d\mu_\Gamma\le D_{\max}^2\mu_\Gamma(Y>C)
 +\sum_{h=0}^{J_0-1}C^2\lambda^{-2h}\mu_\Gamma(Y>C\lambda^{-h-1})
 + C^2\lambda^{-2J_0} = O(\delta+N^{-b})                          \tag{4}
\]
for a fixed \(b>0\), by taking \(B>5\), \(M\ge1\), and using convergence of \(\sum\lambda^{-2h}(h+2)^2\). It would cost unnecessary factors of \(L\) to retain only the last rough aperture.

For the literal two physical anchors \(R_v=\rho_2(W_v(0))\), \(v=(7,0),(0,1)\), TRACE-1318's fixed-winding character approximation gives \(R_v=\operatorname{AW}_N(e(v\cdot u_g))+O_{\rm op}(N^{-b_1})\) for a fixed \(b_1>0\). Since \(2-2\Re e(v\cdot u_g)\le C_v Y^2\), for each of these fixed \(v\) the exact unitary real-deficit identity and (4) yield, after decreasing \(b>0\),
\[
   \|(R_v-I)\sqrt\Gamma\|_{\rm HS}\le C(\sqrt\delta+N^{-b}).       \tag{5}
\]
The temporal unitary also has a *purified* small defect:
\[
    \|QJQ^*-J\|_{\rm HS}^2/M
      =2\bigl(M-\|JQJ\|_{\rm HS}^2\bigr)/M\le4\delta.             \tag{6}
\]
The claim \(\|(Q-I)\sqrt\Gamma\|_{\rm HS}\ll1\) is neither assumed nor generally true.

## 3. Square roots of one-leg densities via a purified Hilbert–Schmidt modulus bound

For arbitrary rectangular matrices \(X,Y\) of identical size,
\[
 \|\sqrt{XX^*}-\sqrt{YY^*}\|_{\rm HS}\le\sqrt2\|X-Y\|_{\rm HS}.    \tag{7}
\]
Here is a short proof, so that no additional external analytic estimate is needed. For self-adjoint \(S,T\), diagonalize separately in orthonormal bases \(e_i,f_j\). Then
\[
 \||S|-|T|\|_{\rm HS}^2=\sum_{i,j}(|s_i|-|t_j|)^2
                 |\langle e_i,f_j\rangle|^2
       \le\sum_{i,j}(s_i-t_j)^2|\langle e_i,f_j\rangle|^2
       =\|S-T\|_{\rm HS}^2 .
\]
Apply this to the self-adjoint block dilations with off-diagonal entries \(X,X^*\) and \(Y,Y^*\). Their moduli are block diagonal with first diagonal blocks \(\sqrt{XX^*}\) and \(\sqrt{YY^*}\); their squared difference norm on the right is \(2\|X-Y\|_{\rm HS}^2\). This proves (7).

Purify \(\Gamma\) as the unit vector \(\Phi=\mathrm{vec}(J)/\sqrt M\) on the four-leg system and its conjugate auxiliary copy. Reshape \(\Phi\) as a matrix \(X_i\) from all other factors (including the auxiliary) into the chosen physical leg \(i\). Thus \(X_iX_i^*=\rho_i\), its genuine one-leg density. For \(R_v\), use the transformed purification \((R_v\otimes I)\Phi\); for the temporal direction use \((Q\otimes\overline Q)\Phi=\mathrm{vec}(QJQ^*)/\sqrt M\), *not* \((Q\otimes I)\Phi\). Each transformed physical unitary is exactly tensorwise, with the appropriate conjugate unitaries on the incoming legs. If \(Y_i\) is its reshaping, \(Y_iY_i^*=U_i\rho_i U_i^*\), where \(U_i\) is the corresponding actual one-copy unitary in that direction. The Hilbert–Schmidt distances of \(X_i,Y_i\) are the original purification distances (5) or (6). Equation (7) now gives for all three actual tests
\[
    \|U_i\sqrt{\rho_i}U_i^*-\sqrt{\rho_i}\|_{\rm HS}
         \le C(\sqrt\delta+N^{-b}).                                 \tag{8}
\]
This avoids the extra square root from passing through a trace-norm perturbation and a generic square-root bound.

Apply the previously proved phase-uniform one-copy gap of TRACE-1316 at phase one, exactly as in TRACE-1318, to the traceless component of \(\sqrt{\rho_i}\). The loss of this genuine gap estimate is \(C\log N\) in the Hilbert–Schmidt norm. Let \(c_i=\operatorname{Tr}\sqrt{\rho_i}/\sqrt N\in[0,1]\). The scalar/traceless orthogonal decomposition and (8) imply
\[
 \|\sqrt{\rho_i}-c_i I/\sqrt N\|_{\rm HS}
       \le C L(\sqrt\delta+N^{-b}).
\]
Also \(\|\sqrt{\rho_i}-I/\sqrt N\|_{\rm HS}^2=2(1-c_i)\le2(1-c_i^2)\), and applying the product trace inequality to the squared densities loses no dimension. Thus
\[
                  \|\rho_i-I/N\|_1\le C L\sqrt\delta+o(1).          \tag{9}
\]
Ordinary rather than normalized Hilbert–Schmidt is used consistently; the gap is homogeneous and its normalization cancels.

## 4. Positive retained mass at the super-half collision clock

Set \(\zeta=10^{-160}\), \(T=\lfloor(1/2+\zeta)\log_\lambda N\rfloor\). TRACE-1318 proves from its actual entropy gap and Gibbs estimates that on each signed ordinary grid all but inverse-power fraction of the single-leg centers have every signed prefix through \(T\) within \((1/2-\mu_*)L\) for some fixed \(\mu_*>0\). By the exact tensor frame, the \(i\)-th Husimi marginal of \(\mu_\Gamma\) is the true Husimi law of \(\rho_i\). A grid indicator has positive anti-Wick norm at most one, so (9) implies that the probability under \(\mu_\Gamma\) of any leg failing the good-prefix condition is at most \(C L\sqrt\delta+o(1)\). Ordinary area-good fractions alone would not justify discarding those points conditionally.

Among the remaining all-good centers that exit the ordinary enlarged buffer at some date through \([-T,T]\), the true hard packet estimates apply all the way to their selected signed exit. Apply (2) again to this subset to bound its total probability by \(C(1+T)^2\delta+o(1)\). Every remaining center is structurally confined to \(Y\le C\lambda^{-T}\) by the same small-lift geometry. Therefore
\[
 \mu_\Gamma(Y\le C\lambda^{-T})
 \ge 1-C_1 L\sqrt\delta-C_2L^2\delta-o(1).                         \tag{10}
\]
Choose a single small \(c_0>0\) so that \(C_1\sqrt{c_0}+C_2 c_0<1/4\). For all \(\delta\le c_0/L^2\), the right side is at least \(1/2\) eventually. Since \(\Gamma\le I/M\), this probability is bounded above by \((N^4/M)\) times the unweighted grid fraction in the ball. The established signed collision pressure and TRACE-1318 grid-to-area comparison give that fraction \(O(\lambda^{-T D_2})\); the structural Hölder error \(N^{-b_\tau}\) is smaller than the radius. Thus \(M\le C N^{4-(1/2+\zeta)D_2}\). The quoted strict saving follows from \(D_2>2-10^{-244}\). On the reducing Haar complement nothing in the argument changes; if one instead counts all retained algebraic eigenvalues, the two exact unit modes are included. Take \(\delta=c_0/L^2\). Schur triangularization identifies the trace of every positive integer power with the sum of algebraic eigenvalue powers, even for defective matrices. The near-unit eigenvalues contribute at most \(M\) by contraction; the rest contribute at most \(N^4(1-\delta)^t\le N^4e^{-\delta t}\). In particular, the strictly subcubic bound holds when \(t\ge C'L^3\) with \(c_0C'\ge1+10^{-161}\). This directly counts the invariant subspace; no conversion of a singular approximation into an eigenvalue lower bound is involved.

## Provenance and guardrails

Canonical direct dependencies: TRACE-1307 (collision dimension), 1312 (actual arbitrary-order packet propagation and signed good-prefix inputs), 1318 (literal character approximants, one-copy gap application, area Lyapunov data, grid coupling and comparison), 1603 (actual monitor). The common-prefix finite-frame accounting is independently rederived here, also the substance of the new capped-pressure source SHA-256 `6226f3d5690a2dd67909aa387e1a40a11b1688ec643042b0615ea4b66142096c`. TRACE-1318 canonical source SHA-256 `216e4f4fa192906a1f316739291bd7e1f40c9b8c0a90ff8a39eec98fe6ce393c`. There is no new external load-bearing theorem. The new chain consists of the common-prefix first-exit estimate for a Schur projection, the exponentially weighted multiscale anchor estimate, and the explicit purification/matrix-modulus argument; simply substituting a slower sequence in TRACE-1318's inverse-power assumptions does not prove (10). No claim that all constants \(c_0\) are admissible, that fixed-radius subcubic counts follow, that a single invariant low-rank approximant controls powers, or that unmonitored signed spectral statistics have been obtained.
