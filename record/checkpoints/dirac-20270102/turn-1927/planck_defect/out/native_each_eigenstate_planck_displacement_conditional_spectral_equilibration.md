# Individual native Floquet phase equilibration, conditional on a true Planck displacement gate and an arbitrarily sharp input window

**Theorem.** Work with the literal unheated zero-boundary \(U_N=e^{iN10^{-80}A_N}M_N\), any large odd dimension. Write Θ for the spectral angle in **turns**, \(P_I=1_I(\Theta)\). Given a nonnegative \(f\in C_c^\infty(\mathbb R^2)\) with positive integral, set \(f_N(k)=\sum_{n\in\mathbb Z^2} f((k+Nn)/\sqrt N)\), \(Z_N=N^{-1}\sum_{k\in\Omega_N} f_N(k)\to\int f\), and use the exact finite physical Weyl operators in
\[
 \Phi_f(X)=\frac1N\sum_{k\in\Omega_N}f_N(k) W_k^*XW_k .
\]
This is a deterministic sum of actual matrix elements of the original closed system, not an ensemble replacing that system. Let \(\ell_N\to0\) be arbitrary, possibly zero. There are system \(a>0\), \(K=\lfloor a\log N\rfloor\), \(\epsilon_N=\epsilon_N(f,\ell_N)\to0\), \(C_f\) such that **simultaneously for all input arcs** \(I\) of width at most \(\ell_N\), and all output arcs \(J\), endpoint atoms allowed,
\[
 \left\|P_I\,[\Phi_f(P_J)-Z_N |J|\,1]\,P_I\right\|_{\rm op}
 \ \le\ |J|\,\epsilon_N+C_f/K.                                      \tag{1}
\]
Input arcs can be individual eigenangles, degenerate if necessary. No simplicity, density-one eigenstate exception, spacing assumption, or random averaging of the initial state or phase origin. In particular for every shrinking or fixed output length with \(|J|\log N\to\infty\), (1) is a **relative** asymptotic, uniform even for arbitrary coherent superpositions in \(P_I\). For any genuine eigenbasis and every eigenvector \(i\), the deterministic critical displacement and output-angle measure
\[
 {1\over N}\sum_{k,j}|\langle\psi_j,W_k\psi_i\rangle|^2
       \delta_{k/\sqrt N}\otimes\delta_{\theta_j-\theta_i}
\]
(using principal \(k\)) has the local product limit \(d^2x\,d\theta\), uniformly in \(i\). Fixed nonnegative compact Riemann-integrable displacement gates, including sharp Planck annuli/sectors, have the same relative \(|J|\log N\to\infty\) law by smooth positive sandwiching from above and below (for the indicator formulation the boundary has area zero). This is an evaluated **conditional** transition law for the true Floquet eigenvectors, not a reconstruction equivalence. The output circle is measured at logarithmic, not mean-spacing, resolution. A bare eigenstate without the displacement sum of course has point-mass output.

The estimate and proof also cover \(f(x)=s e^{-\pi s|x|^2}\) for each fixed \(s>1\), exactly the dual Gaussian of the true two-width mark. An explicit consequence for its signed quantum residual is given in §4.

## 1. Exact twisted frame for Planck displacements

Write \(P_y=|G_y\rangle\langle G_y|\) for the actual coherent grid, \(K_G(k)=|\langle G_0,W_kG_0\rangle|^2\). The finite-channel identity
\[
 {\cal E}(X)=N^{-1}\sum_y\langle G_y,XG_y\rangle P_y
          =N^{-1}\sum_k K_G(k)\,W_k^*XW_k
\]
is exact: both sides act on \(W_u\) by the same real multiplier \(K_G(u)\), using the Weyl basis, coherent covariance and pure ambiguity self-duality \(F_\sigma K_G=K_G\) (native_centered_planck_weyl_packing_and_true_phase_variance.md §1). Normalized \({\cal E}\) is unital. In particular the operator norm of a synthesized, even complex symbol in this coherent frame is at most its maximum modulus, by the isometry of analysis. For \(\chi_l(k)\) the character acquired when \(W_k^*W_lW_k\) is commuted to \(W_l\), there is the **signed complex** twist
\[
 W_l^*{\cal E}(W_lX)=N^{-1}\sum_k K_G(k)\chi_l(k) W_k^*XW_k.          \tag{2}
\]
The sign of \(l\) is immaterial if used consistently; no positivity of an individual twisted term is assumed.

Use \(h(x)=e^{\pi|x|^2}f(x)\), compact smooth, or Schwartz for the extra Gaussian case. Expand \(h_N(k)=\sum_n h((k+Nn)/\sqrt N)=\sum_l\gamma_l\chi_l(k)\) by exact finite Fourier. Poisson summation with the fixed symplectic index rotation gives, for every fixed \(M\),
\[
 |\gamma_l|\le C_M N^{-1}\sum_{n}(1+|l+Nn|/\sqrt N)^{-M}.
\]
Thus \(\sum_l|\gamma_l|\le C_f\), and the sum over principal labels \(|l|>N^{3/4}\) is \(O_{f,p}(N^{-p})\) for each \(p\). The true \(K_G\) differs from the periodized Gaussian \(K_1\) uniformly by \(O(e^{-cN})\) (9bf4db1f §1). Replacing \(f_N\) by \(K_G h_N\) has error \(O_p(N^{-p})\) in \(N^{-1}\ell^1(\Omega_N)\): for compact \(f\) it is exponentially small, and for the stated Gaussian so are all mismatched-image products. Consequently for every \(\|X\|\le1\)
\[
 \Phi_f(X)=\sum_l\gamma_l W_l^*{\cal E}(W_lX)+O_{{\rm op},p}(N^{-p}). \tag{3}
\]
This manipulation of the genuine finite frame is not an inversion of a smoothing channel on arbitrary high-frequency symbols. The fixed Planck shape has finite uniformly bounded Fourier cost only after this precise calibration.

## 2. Two different native mechanisms for the retained circle harmonics

Use the maintained unheated native_uniform_coherent_hyperbolic_dispersion_and_graph_excision.md, (1)–(2): for \(1\le d\le K\),
\(\sup_{x,y}|\langle G_y,U^dG_x\rangle|\le C e^{-c d}\) and
\(\sup_y\langle G_y,P_I G_y\rangle\le C(|I|+K^{-1})\) for arbitrary \(I\).
For negative \(d\) interchange the packet centers and conjugate. These are actual packet statements, not mixing of the measured channel. At all such nonzero harmonics and every \(l\), the modulus of the synthesized symbol \(\langle G_y,W_l U^dG_y\rangle\) is at most \(Ce^{-c|d|}\) by (1) of that source and exact Weyl translation. Equations (2)–(3) give the ambient summable domination
\[
 \|\Phi_f(U^d)\|\le C_f e^{-c|d|}+O_{f,p}(N^{-p})\quad(1\le|d|\le K). \tag{4}
\]

Separately fix a *nonzero* integer \(d\), independent of \(N\). Fixed-time true packet propagation FM013 (fixed_time_wavepacket_trace_bound.md §§2–3, off-center application spelled out in 824cfe0e §3) implies, uniformly for \(|l|\le N^{3/4}\),
\[
 N^{-1}\sum_y |\langle G_y,W_lU^dG_y\rangle|\le C_d.                 \tag{5}
\]
Indeed the overlap is bounded by \(C_{d,p}(1+\sqrt N\,{\rm dist}(F^d y-y,\xi_l))^{-p}+C_{d,J}N^{-J}\), with \(\xi_l=\pm Jl/N\) up to the fixed displacement convention. These shifts converge uniformly to zero. At each of the finitely many fixed points of the true hyperbolic \(F^d\), the displacement \(F^d y-y\) has invertible derivative. Finite inverse charts and compact separation elsewhere give uniform inverse distance bounds about the shifted roots for all sufficiently small \(\xi_l\). The grid sum of \((1+\sqrt N{\rm dist}(y,y_*))^{-p}\) is \(O(N)\) for \(p>2\), uniformly in its center. The outside contribution is \(O(N^{2-p/2})\); choose \(p>4\), \(J>2\). This proves (5) without a long-time trace formula.

For unit \(u\in P_I\), \(v\in P_{I'}\) the matrix element of the \(l\)-summand in (3) at \(U^d\) is bounded by
\[
 {1\over N}\sum_y |\langle W_l u,G_y\rangle\langle G_y,v\rangle|
                      |\langle G_y,W_lU^dG_y\rangle|
 \ \le C_d (|I|+K^{-1})^{1/2} (|I'|+K^{-1})^{1/2}
\]
on \(|l|\le N^{3/4}\), since \(W_l^*G_y\) is again an actual coherent grid vector. The remaining \(l\)'s cost \(O_{d,f,p}(N^{-p})\) by (3). For \(I'=I\), every fixed \(d\ne0\) compressed norm tends to zero **uniformly** on the input class, even though its uncompressed norm may not. Combining this with the summable (4) by taking first a large fixed cutoff and then \(N\to\infty\) gives the crucial full Fourier budget
\[
 \sum_{1\le |d|\le K}\sup_{|I|\le\ell_N}
       \big\|P_I\Phi_f(U^d)P_I\big\|=o(1).                            \tag{6}
\]
In particular for bandlimited local output probes of degree \(\le K\) whose nonconstant coefficients are bounded by \(C/K\), the error after compression is \(o(1/K)\), with **no** sharp-endpoint loss. Nontrivial positive probes of width comparable to \(1/\log N\) are included. No bound at \(d\asymp N\) is used or claimed.

## 3. Sharp arcs with an absolute rather than relative endpoint remainder

For arbitrary input unit \(u\) let \(\mu_u(J)=\langle u,\Phi_f(P_J)u\rangle\). Directly \(\mu_u(J)\le C_f(|J|+K^{-1})+O(N^{-p})\) for any arc: \(f_N\le C_f K_G+O_p(N^{-p-2})\) by the compact/strictly narrow Gaussian profile, the positive channel in (2) at \(l=0\) and its actual coherent spectral uncertainty. Choose the normalized nonnegative even Jackson kernel \(L_K(x)=c_K(\sin(\pi n x)/\sin(\pi x))^4\) on the turn-circle with \(n=\lfloor K/2\rfloor\), degree \(\le K\), mass 1. The elementary sine bounds and the lower integral on \(|x|\le c/n\) give \(L_K(x)\le C K(1+K\,{\rm dist}(x,0))^{-4}\). Approximating \(1_J\) by \(1_J*L_K\) costs \(C_f/K\) against \(\mu_u\): on distance \(r\) from the two boundaries the pointwise error is \(\le C(1+Kr)^{-3}\); sum dyadic shells using the preceding arc concentration, including boundary atoms. For zero-length singleton arcs use that concentration directly. Every nonconstant Fourier coefficient of the convolution is at most \(|J|\), the constant one equals \(|J|\), and \(\Phi_f(1)=Z_N1\). For \(u\in P_I\), insert (6), and take the supremum of the real quadratic forms to obtain (1). For sharp fixed compact spatial gates the inner/outer smooth approximants have integral difference arbitrarily small. Since (1) is relative when \(|J|\log N\to\infty\), positivity proves the stated relative sandwich *after* dividing by the arc length. Thus no invalid absolute-error approximation at a shrinking output window is needed.

## 4. Consequence for the original signed two-width true mark

For \(t>s>1\) put \(B e_k=(K_t(k)-K_s(k))e_k\) in normalized Weyl coordinates (versus the literal 9bf4db1f mark use its exponentially small operator-norm replacement, below). Let \(C_{ij}=\langle{\rm vec}(P_i),B\,{\rm vec}(P_j)\rangle\) for an orthonormal eigenbasis and rank-one \(P_i\). Polarized Weyl Fourier expansion gives exactly
\[
 \sum_{\theta_j\in J}C_{ij}
   =\langle\psi_i,(\Phi_{f_t}-\Phi_{f_s})(P_J)\psi_i\rangle,\qquad
 f_t(x)=t e^{-\pi t|x|^2},\quad f_s(x)=s e^{-\pi s|x|^2}.
\]
The two positive transition laws have the same limiting norm, one, and their actual finite norms differ by \(O(e^{-cN})\) (their norms equal \(K_t(0),K_s(0)\)). Therefore their **signed imbalance in each individual true spectral row** is
\[
 \sup_i\left|\sum_{\theta_j\in J} C_{ij}\right|
       \le |J|\,o(1)+O_{t,s}(1/\log N).
\]
The true identity-decoupled 9bf4db1f mark changes the row sums by at most \(O(N e^{-c'N})\), e.g. by its uniform operator error and \(\|{\rm vec}P_J\|\le\sqrt N\). In particular all these mesoscopic signed imbalances are \(o(|J|)\) when \(|J|\log N\to\infty\), including arcs around the original row's own eigenangle. This cancellation is between two actual positive signal laws with quantitatively nonzero local mass, not an estimate obtained by setting the identity row to zero. It concerns a retained logarithmic bandwidth; it does not set the phase-weighted Fourier residual at \(m\asymp N\) to zero. No microscopic Sine₂, unweighted two-level correlation, heat-to-zero extrapolation, or canonical \(V_N\to8/3\) follows. The statement concerns Floquet eigenvectors, not the previously studied transition delocalization in the separate kick-generator eigenbasis (TRACE1348).
