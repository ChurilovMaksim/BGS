# Logarithmic-clock maximal-comb block flatness

**Claim:** `BGS-TRACE-1121`.

Use the literal \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero characteristic at \(N=41^n\). Let \(L=41^{\lfloor n/2\rfloor}\), \(P=N/L^2\in\{1,41\}\), and \(P_\chi\) the rank-P maximal isotropic comb projections. The proofs use the actual plane kernels and analytic leaf geometry, with no averaging of \(\tau\), of boundary characters, or of the operator. They do not estimate the collision-free canonical contribution or the BGS limit.

There exist \(c,\gamma,C>0\), \(H=\lfloor c\log N\rfloor\), such that
\[
  \max_{\chi,\psi}\|P_\chi U_N^rP_\psi\|_{\rm op}\le a_N:=C N^{-\gamma},
                       \qquad 1\le |r|\le H.                     \tag{1}
\]
In particular every native eigenstate has \(\max_\chi\|P_\chi u\|^2=O(1/\log N)\) uniformly; a sufficiently small fixed polynomial number of colors has the same upper bound for its combined mass. A companion [color-collision theorem](native_signed_and_monitored_color_collision_diagrams.md) uses the uniform moving-window fourth-moment estimate.

## 1. Uniform reduced plane kernel at a logarithmic number of clocks

Use the exact original plane comb and saturation contour from [fixed-power plane-comb theorem](fixed_power_plane_comb_flatness.md), §§1–3. With \(h=(2\pi N)^{-1}\), \(F_t=F_0+G_t\), the internal action at r factors is \(S^{\rm int}_r=\sum_{j=0}^{r-1}F_t(q_{j+1},q_j)\) over \(u=(q_1,\dots,q_{r-1})\) and fixed endpoints \((q_0,q_r)=(q,Q)\). Its real internal Hessian is uniformly in a fixed negative definite interval: the bare tridiagonal gap is constant and each vertex occurs in only two small analytic perturbation Hessians. It is coercive in the internal variables and has its unique real critical point \(u_*\). Put \(S_r(Q,q)=S^{\rm int}_r(u_*)\).

The preceding fixed-r maximal comb result used the stationary expansion with constants depending on r. Here those constants can be bounded exponentially. On the saturation contour \(u_*+t-i\psi(t)\) the imaginary action relative to \(S_r\) is at least \(c_0\sum_j|t_j|\min(|t_j|,a_0)\), with constants independent of r and endpoints. The one-variable contour integral is \(\le C\sqrt h\). If at least one \(|t_j|>h^{2/5}\), keep half that factor for all variables and gain \(e^{-c' h^{-1/5}}\) from this one; summing the bad variables costs r. After restoring one-step amplitudes and prefactors the contribution is \(\le C^r h^{-1/2}r e^{-c' h^{-1/5}}\). Inside \(\max |t_j|\le h^{2/5}\) the contour is exactly \(u_*+(1-i)t\). Each edge is a quadratic plus analytic perturbation with fixed third derivative bound. Thus the cubic Taylor remainder for the full exponent is \(O(rh^{1/5})\), because the unscaled remainder is \(O(rh^{6/5})\). For \(r\le c\log N\) it is \(o(1)\). The product amplitude differs from its stationary value by at most \(C^r r h^{2/5}\) by telescoping the r fixed-strip edge factors. The exact centered Gaussian integral (negative Hessian) gives its determinant prefactor; extending its internal region costs the same product tail bound. Consequently, uniformly in real endpoints and \(1\le r\le c\log N\),
\[
 K_r(Q,q)=h^{-1/2}e^{iS_r(Q,q)/h}
          \big(A_{r,h}(Q,q)+O(C^r h^{1/5})\big),\qquad
 \|A_{r,h}\|_{C^1}\le C^r.                                      \tag{2}
\]
The same bound for its derivatives follows explicitly by differentiating its stationary amplitude product and \(\det(-H_r)^{-1/2}\): the source of a derivative of \(u_*\) with respect to Q or q occurs on one boundary edge and has bounded \(\ell^2\)-norm; \(H_r^{-1}\) is uniformly bounded in \(\ell^2\), so \(\|u_*'\|_{\ell^2}=O(1)\). The Hessian derivative is tridiagonal with bounded entries, so \(\operatorname{tr}(H_r^{-1}H'_r)=O(r)\); the determinant itself and its inverse are bounded by \(C^r\). All required fixed derivatives of the analytic edge amplitudes are uniformly bounded on the global strip, which handles q translated by any integer in periodization. This argument costs only \(C^r\), not \(r^r\). The exact periodization has \(b_r\le(3+2\sqrt2)^r\) images, as in the preceding plane proof.

## 2. A uniform high derivative of the long reduced action

The stationary reduced action generates the actual r-fold plane map. For fixed real input position q, the real vertical line of all input momenta maps to the output momentum graph \(p_{\rm out}=\partial_Q S_r(Q,q)\), with the consistent sign of the kernel convention; the unique real stationary path gives the graph for every output position. We need not lower-bound one fixed third derivative of \(S_r\) uniformly as r increases.

The actual perturbed cat has the uniform analytic local stable/unstable graphs, their centered contraction, and its nonconstant slope fields from [the actual leaf-contact theorem](native_log_clock_torsion_color_analytic_leaf_contact.md) and [relative extension](native_relative_leaf_contact_growing_conductor.md). In the adapted expanding/contracting coordinates the initial vertical line has centered analytic slope of modulus one. Its graph transform is available also for initial slope bounded by 2: the proof uses the same fixed invertible longitudinal map, with expansion \(\lambda-O(\tau)\), and bounds the new slope by \((2\lambda^{-1}+O(\tau))/(\lambda-O(\tau))\). In fact starting at slope modulus one the first transformed slope is \(<.04\) and the second \(<.01\), so the graph enters the standard contracted family after two steps. The centered graph-transform argument then gives uniform \(C^K\) proximity \(O_K(3^{-r})\) of the real output vertical-leaf graph to the genuine expanding leaf through its endpoint, for every fixed K. Passing from adapted longitudinal coordinate to real output position preserves this proximity, by the analytic inverse on a fixed smaller chart (the horizontal projection of the relevant cone has derivative uniformly bounded above and below). Whether the graph is a stable or unstable leaf of F depends on the plane convention; both are already covered.

No actual global analytic leaf is a straight line. Otherwise the projection of that line is a dense native leaf (topological conjugacy to the cat), so its constant slope would make the actual continuous slope field constant on the torus, contrary to its nonzero Fourier witnesses. If at one real native point all derivatives of the momentum graph of orders \(j\ge2\) vanished, analyticity would make a straight arc and then the whole leaf straight by global analytic continuation. Compactness of the centers, with continuity of every fixed analytic leaf derivative, therefore furnishes fixed \(K\ge3,\epsilon_0>0\) such that at every center at least one momentum derivative of order \(2,\ldots,K-1\) has absolute value \(\ge2\epsilon_0\). Thus for all large enough **fixed** \(r_0\), all \(r\ge r_0\), and all endpoints,
\[
           \max_{3\le j\le K}|\partial_Q^j S_r(Q,q)|\ge\epsilon_0 .       \tag{3}
\]
The same graph argument bounds \(\partial_Q^j S_r\) uniformly for \(j=2,\ldots,K+1\), in particular the next derivative after any witness. It is insensitive to the integer input images q of periodization, as all graph estimates are centered uniformly on the real cover. For the finitely many \(1\le r<r_0\), use the existing audited fixed-r comb flatness, and take a minimum exponent later.

## 3. Exact discrete cancellation uniformly over those clocks

Insert (2) in the exact comb quotient, then use the position comb basis at both endpoints as in the fixed-r maximal result. Each image gives a normalized \(L\times L\) comb sum with phase \(2\pi N S_r(q'_0+j/L,q_0+k/L+\ell)\) plus separated linear phases and amplitude \(C^1\)-bounded by \(C^r\). Its scalar normalization before summing is \(O(1/(\sqrt P L^2))\). Consequently the periodized error in (2) remains \(O(C^r h^{1/5})\).

At each source coordinate q, partition the target Q interval into only a fixed number of short intervals. Pick a midpoint witness in (3) and use the bounded next derivative to preserve its sign and absolute lower bound \(\epsilon_0/2\) through the interval. Use ordinary partial sums inside each interval for amplitude summation. The phase as function of the integer target j now has some derivative order \(k\in[3,K]\) of constant sign and size comparable, above and below, to \(L^{2-k}\), since \(N=PL^2\), \(P\le41\). Incoming detuning is linear and does not change it.

For clarity a power saving with uniform fixed K follows from elementary repeated finite differencing. Pick \(\varepsilon<1/(10K)\), shift cutoff \(J=\lfloor L^{1-\varepsilon}\rfloor\), apply Weyl differencing \(k-2\) times on common intervals, noting each term obtained has length \(\le L\). The normalized raised-power estimate costs \(O_K(J^{-1})\) plus the average of the resulting normalized sums over positive shifts \(h_1,\dots,h_{k-2}\le J\); this follows inductively from the one-step finite Weyl inequality and Cauchy, with amplitudes handled later. The fraction with some \(h_i<L^{1-2\varepsilon}\) is \(O_K(L^{-\varepsilon})\) and costs the trivial bound. For all other terms the second derivative of the differenced phase, by its k-th derivative integral over the rectangular shift parameters, is comparable to \(\Lambda=L^{2-k}\prod_i h_i\), has the same sign, and obeys
\[
                 c L^{-2\varepsilon(k-2)}\le\Lambda\le C L^{-\varepsilon(k-2)}.
\]
Use the usual second derivative estimate \(O(L\sqrt{\Lambda}+\Lambda^{-1/2})\); constants depend only on the derivative ratio, uniformly bounded here. The intersections are intervals on which the full shift span remains inside the chosen witness interval; for very short intervals the trivial length bound is compatible with the same finite inequality using normalization L. Thus each normalized inner sum is \(O(L^{-\eta})\) with some fixed \(\eta>0\) depending on K. Partial summation costs \(C^r\) for the amplitude. Taking absolute values in the remaining source-average and all \(b_r\) images costs at most another \(C^r\). Choosing \(c\) in \(r\le c\log N\) small relative to \(\eta\) and the exponent in (2) proves (1); use adjoints for negative r. No estimate for a full \(r\asymp N\) generating action by stationary phase was used.

For arbitrary unit v and any h consecutive clocks \(d\) with \(h\le H\), choose at each clock a maximizing color and a normalized component in that color of \(U^d v\). The resulting back-propagated vectors have offdiagonal overlaps at most \(a_N\), even though the maximizing color varies, by (1) at differences. Gershgorin/Bessel gives
\[
   \frac1h\sum_{d}\max_\chi\|P_\chi U^d v\|^2
       \le h^{-1}+a_N .                                             \tag{4}
\]
Longer windows partition into such blocks, giving \(O(H^{-1}+a_N)\). For an eigenstate the maximum is independent of d, yielding the asserted uniform weight. If each optimizing projection is instead onto a union of at most \(N^\sigma\) colors with \(\sigma<\gamma\), the overlap row/column sum costs \(N^\sigma a_N\) and the same result holds. This is a true arbitrary-state, moving-window fourth-moment consequence, not diagonal expectation at a sparse Pell progression.


For every set \(\mathcal S\) of at most \(N^\sigma\) maximal colors with fixed \(\sigma<\gamma\), every unit vector in its span satisfies
\(|\langle v,U^j v\rangle|\le N^\sigma a_N\) for \(1\le |j|\le H\). Use a nonnegative degree-\(H\) arc majorant from Fejér convolution with an enlarged arc as in TRACE-1114. Its mean is \(O(|I|+H^{-1})\) and its Fourier coefficient sum is at most \(C H\) times that mean. Integrating against the spectral measure of any such \(v\) gives the uniform bound
\[
 \|P_{\mathcal S} E_U(I)\|^2
       \le C(|I|+H^{-1})(1+H N^\sigma a_N)
       \le C'(|I|+H^{-1})
\]
for all moving arcs including microscopic ones, where the left side equals
\(\|P_{\mathcal S} E_U(I) P_{\mathcal S}\|\). This is a color-restricted spectral projection bound, not an unweighted microscopic dimension estimate.
