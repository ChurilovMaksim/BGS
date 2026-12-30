# A genuinely centered Planck contact survives: native Weyl tangent energy, finite Heisenberg packing and recurring late bands

**Result and limits.** For the smooth physical Planck relation \(B(x,y)=|\langle g_x,g_y\rangle|^2\), remove its *entire* scalar covariance: \(C=B-N^{-1}{\bf1}{\bf1}^*\). The remaining one-contact response of the full unmarked signed trace pair is exactly a positive sum of traceless marked power traces (1), and exactly the susceptibility of a genuinely unitary, trace-free real perturbation (2). On the actual \(41\)-power tower it has a dimension-independent positive floor on a positive fraction of late-clock windows even when the scalar term is absent. Separately, a finite inequality at clocks \(O(N)\) forces centered response unless the *unheated scalar low-band energy* becomes large. It does not assert a centered response floor on the original specific tent, that a small finite perturbation changes that tent by a fixed amount, or a value of \(V_N\). Phase-resolved late-time windows must not be interchanged with the original joint limit.

## 1. Exact signed physical susceptibility and Gaussian-weighted Weyl traces

Use the original TRACE556 finite Gaussian tight frame, \(E_x=|g_x\rangle\langle g_x|/N,\ g_x=W_x g\) up to harmless scalar phases, \(x\in X=(\mathbb Z/N)^2\). Put \(G_d=\langle g,W_dg\rangle\) for the normalized seed and \(u_d(m)=N^{-1}\operatorname{Tr}(W_d^*U^m)\). The Weyls are normalized-trace orthonormal. The scalar-capacity result for this relation (742b48b7) gives \(C\succeq 0\) and \(C{\bf1}=0\). One fixed contact at any chosen two dates collapses the signed cycles on the remaining dates. With \(q_x(m)=\langle g_x,U^m g_x\rangle\), its remaining centered value is exactly
\[
  D(m)=N^{-2}\sum_{x,y} q_x(m)\overline{q_y(m)} C(x,y)
      =N\sum_{d\ne0}|G_d|^4 |u_d(m)|^2
      ={1\over N}\sum_{d\ne0}|G_d|^4|\operatorname{Tr}(W_d^*U^m)|^2 . \tag{1}
\]
Before centering there is additionally \(|p_m|^2/N\). Indeed \(q_x\) has Weyl–Fourier coefficients \(G_d u_d(m)\), up to character convention. Writing \(P=|g\rangle\langle g|\) in Weyls gives the exact ambiguity self-duality \(N^{-1}\sum_x |G_x|^2 e(\omega(d,x)/N)=\operatorname{Tr}(P W_d P W_d^*)=|G_d|^2\) by trace orthogonality. Thus the translation kernel \(B(x,y)=|G_{y-x}|^2\) has Fourier eigenvalues \(N|G_d|^2\), and subtraction removes precisely the constant one. Character signs do not affect either \(|G_{-d}|=|G_d|\) or the formula. In particular \(D(-m)=D(m),\ D(0)=0\), and no estimate cancels a complex overlap by treating it as positive before summation.

Let \(z\) be a centered **real** Gaussian on labels with covariance \(C\), and \(H_z=\sum_x z_x E_x\). Almost surely it is Hermitian and traceless: \(\sum_x z_x=0\) has variance zero. Using the same realization in every factor of the genuinely unitary evolution,
\[
 {1\over m^2}\mathbb E\left|\left.{d\over d\epsilon}
   \operatorname{Tr}\big[(e^{i\epsilon H_z}U)^m\big]\right|_{\epsilon=0}\right|^2
     =D(m),\qquad m\ge1 .                                             \tag{2}
\]
Cyclicity gives the derivative \(im\operatorname{Tr}(H_z U^m)\); no commutation is needed. This is a linear response, not the second derivative of an expected square, which would contain further terms. A scalar random phase cannot produce this traceless tangent response.

For fixed \(R\), all centered residue labels \(|d|\le R\sqrt N\) satisfy \(|G_d|\ge c_R>0\) for large odd \(N\). The normalized plane Gaussian at displacement \(d/N\) has overlap modulus \(\exp(-\pi|d|^2/(2N))\) by the unsqueezed FM013 (10). The torus images other than the nearest are \(O_R(e^{-cN})\), since for large \(N\) this displacement is less than \(1/4\); the seed normalization is \(1+O(e^{-cN})\). Only a fixed bounded multiple of the Planck radius is used. Conversely at a fixed positive distance from zero modulo the torus the same image bound is exponentially small.

## 2. Finite, deterministic time–Weyl packing at linear clocks

Fix any subset \(S\subset X\) with at least two points and let \(\rho_S=\min_{d\in(S-S)\setminus\{0\}} |G_d|^4\). For any integer \(L\ge1\) set \(v_L(m)=(1-|m|/L)_+\), so \(\sum_m v_L(m)=L\). Define the true centered and scalar weighted window averages
\[
   Q_a={1\over L}\sum_m v_L(m)D(a+m),\qquad
   E_a={1\over N L}\sum_m v_L(m)|p_{a+m}|^2 .
\]
Then for **every** integer \(a\), any spectrum and its actual eigenvectors, without simplicity or a spacing condition,
\[
 Q_0\ \ge\ \rho_S\,(|S|/N-E_0),\qquad
 Q_a+Q_0\ \ge\ \rho_S\,(2|S|/N-E_a-E_0).                            \tag{3}
\]
These estimates include \(p_0=N\) in \(E_0\) with its stated weight, and a negative displayed right hand side is harmless.

To prove this choose the \(|S|L\) unit vectors \(W_vU^j\) in the \(N^2\)-dimensional physical HS space with normalized trace inner product, \(v\in S,\ j=0,\ldots,L-1\). Their positive frame operator \(A\) has trace \(|S|L\); the square-trace inequality gives \(\operatorname{Tr}A^2\ge(|S|L)^2/N^2\). Right multiplication by \(U^a\) is unitary on this space and gives its translated frame operator \(A_a\). Center \(A\) on the scalar and use HS Cauchy–Schwarz against its translate, obtaining \(\operatorname{Tr}(A^2+AA_a)\ge2(|S|L)^2/N^2\). For clarity the exact cross-Gram expansion is
\[
 \operatorname{Tr}(AA_a)=
 \sum_{d,m} n_S(d)\,L v_L(m)\,|u_d(a+m)|^2,\qquad
 n_S(d)=\#\{v,w\in S:v-w=d\};
\]
this is cyclic trace of the *actual* products, not a surrogate propagator. Orientation of \(d\) can be reversed since \(n_S(d)=n_S(-d)\). Its \(d=0\) part is \(|S| L^2 E_a/N\); the nonzero part multiplied by \(\rho_S\) is at most \(|S| L^2 Q_a/N\) by \(n_S(d)\le|S|\) and (1). Combining the exact bounds proves (3), directly also when \(\rho_S=0\).

For every chosen fixed \(\alpha>0\) choose a grid square of side \(\lceil\sqrt{\alpha N}\rceil\) when \(N\) is large. Then \(|S|/N\to\alpha\), and \(\rho_S\) has a positive dimension-independent lower bound depending on \(\alpha\). Thus on finite \(L\asymp N\) a uniform upper bound \(E_0\le C\) forces \(\liminf Q_0>0\) by choosing \(\alpha>C\). Likewise uniformly capped \(E_a+E_0\) forces a positive lower bound for \(Q_a+Q_0\) for **any chosen translated linear window**. Equivalently, if the centered response vanishes on the zero-centered Fejér window, its scalar energy must tend to infinity. The latter is a much stronger alternative than merely a nonzero scalar band. It does not give a lower bound for \(Q_a\) alone, remove \(m=o(N)\) from \(Q_0\), or follow merely from boundedness of \(V_N\) on its different compact band.

## 3. All eigenstates have positive centered Planck autocorrelation

For any unit vector \(\phi\) and the same spatial set \(S\), apply the elementary rank/trace inequality to the \(|S|\) vectors \(W_v\phi\) in dimension \(N\). Their Gram-square sum is at least \(|S|^2/N\); its exact equal-label term is \(|S|\). Consequently
\[
   \sum_{d\ne0}|G_d|^4|\langle\phi,W_d\phi\rangle|^2
      \ge \rho_S (|S|/N-1).                                           \tag{4}
\]
For example take \(\alpha=2\). There is an **absolute fixed** \(c_*>0\) for the actual Gaussian sequence such that (4) is at least \(c_*\), for every unit vector and all sufficiently large odd \(N\). This packing is independent of basis choice; no assertion of eigenvector randomness, QUE or a pointwise lower for a particular traceless Weyl.

If \(U\) has simple spectrum write \(U\phi_j=e(\theta_j)\phi_j\) with phases in turns, and let \(a_j\) be the vector of the nonzero Weyl expectations in (4), weighted by \(|G_d|^2\), using \(W_d^*\) in their definition. Then (1) is \(N^{-1}\|\sum_j e(m\theta_j) a_j\|^2\). In particular
\[
    \lim_{T\to\infty} {1\over T}\sum_{m=A}^{A+T-1}D(m)
       ={1\over N}\sum_j\|a_j\|^2=:\mu_N\ge c_* .                     \tag{5}
\]
The limit is uniform in \(A\) for each fixed \(N\) by finite geometric sums. Native simplicity (indeed a stronger projective independence) holds on \(N=41^n\) by TRACE1005, source bd2ddbae6da70c65db1963b0e94b0e99eeac995d9a1704747c917a1af0e5bc73. For other odd levels (5) is explicitly a simple-spectrum statement.

There is an effective *conditional on the actual spacing* finite window version of (5). Put \(\delta=\min_{j\ne k}\|\theta_j-\theta_k\|_{\mathbb R/\mathbb Z}\). The normalized triangularly weighted exponential Gram on a window centered at \(A\), of radius \(L\), has diagonal one and off-diagonal moduli at most \((2L\|\theta_j-\theta_k\|)^{-2}\) by the geometric series. On either circular side of \(\theta_j\), its \(h\)th nearest point within half a turn is at distance at least \(h\delta\). Hence each off-diagonal absolute row sum is at most \(\pi^2/(12 L^2\delta^2)\). The matrix is bounded below by \(1-\pi^2/(12 L^2\delta^2)\) times the identity (the usual direct quadratic-form row bound). Applying it to the vector-valued amplitudes shows \(Q_A\ge\mu_N/2\) for **all** starts whenever \(L\delta\ge2\). No native \(1/N\) spacing bound is known or assumed.

On the literal tower one obtains a much stronger late-time *frequency* statement without any estimate of \(\delta\). For any finite normalized nonnegative clock profile \(w_j\) (may depend on \(N\), e.g. a window of precisely the original Heisenberg length), put \(T_A=\sum_j w_jD(A+j)\). As \(A\) ranges over late integer translations, the long means satisfy \(\overline{T_A}=\mu_N,\ \overline{T_A^2}\le2\mu_N^2\). Indeed the degree-two and degree-four balanced functions of the phases \(e(A\theta_k)\) have exactly their independent uniform unit-phase expectations: TRACE1005 rules out every nonzero balanced integer relation with product one, and finite character averages then vanish. \(D(A)\) has the distributional time moments of the PSD Gram form \(z^*H z/N,\ H_{ij}=\langle a_i,a_j\rangle\) (complex conjugate conventions are immaterial). For independent uniform phases its fourth expansion gives
\[
 \mathbb E (z^* H z)^2=(\operatorname{Tr}H)^2+\operatorname{Tr}(H^2)-\sum_i H_{ii}^2
    \le 2(\operatorname{Tr}H)^2 .
\]
Jensen in the fixed weights transfers the second-moment bound to \(T_A\). The elementary second-moment inequality on finite translation intervals, followed by their long limits, gives **lower asymptotic density at least \(1/8\)** of starts for which \(T_A\ge\mu_N/2\ge c_*/2\). The finite character estimates are uniform in the starting point of those averaging intervals, for each fixed \(N\). This is a recurrent centered derivative response of the actual unmarked pair, not a scalar or an artificially introduced angular origin. It still gives no upper bound for the first successful translation as \(N\) grows.

**Negative controls and novelty boundary.** A bare clock \(U=W_{(1,0)}\) has simple equally spaced spectrum. For \(5N/4\le m\le7N/4\) the only nonzero \(u_d(m)\) is a centered residue at distance at least \(N/4-O(1)\) from zero. Thus both \(|p_m|^2\) and (up to an exponential error) \(D(m)\) vanish on exactly that finite unshifted band. This comparator is not the native map and is not projectively phase-independent. It shows why the finite packing, the resolved long-window result and positive late recurrence cannot be claimed to isolate the original specific tent. The rank/frame-potential inequality is classical; earlier TRACE1797 uses a related elementary frame potential for a different complete-channel pin obstruction. No novelty is claimed for that inequality, finite Weyl orthogonality, or Gaussian coherent overlaps. New here is their actual centered tangent observable, finite scalar/centered time–Weyl tradeoff, and non-scalar native late-window response.
