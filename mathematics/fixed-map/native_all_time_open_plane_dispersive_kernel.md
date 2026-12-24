# Uniform exponentially decaying native open-plane propagator: all times, exact amplitude

**Registry:** BGS-TRACE-1258.


**Theorem.** For the literal plane lift \(V_h\) of the same native fixed map, \(h=(2\pi N)^{-1}\), \(\tau=10^{-80}\), with exact analytic amplitude, there exist constants \(C,N_0\) such that simultaneously for every odd \(N\ge N_0\), every integer \(m\ge1\) and every real pair of position endpoints,
\[
 |K_{N,m}(Q,q)|\le C\sqrt{N}\,(0.42)^m .                       \tag{1}
\]
This is a true open-plane dispersive estimate at arbitrarily large times, not just fixed powers, and improves the prior growing \(10^m h^{-1/2}\) bound in fixed_power_plane_comb_flatness. It implies exponential \(L^1(\mathbf R)\to L^\infty(\mathbf R)\) decay, and for any two compactly supported or measurable finite-length position apertures A,B,
\[
 \|1_A V_h^m 1_B\|_{\mathrm{HS}},\quad
 \|1_A V_h^m 1_B\|_{\mathrm{op}}
       \le C\sqrt{N|A||B|}\,(0.42)^m.                        \tag{2}
\]
No restriction on translations or separation of the apertures. This is not a norm decay of the full unitary, or of the full finite torus unitary. The plane-to-comb periodization has exponentially many coherent images, which are not individually summed for Heisenberg times by (1).

## 1. Exact input and improved clipping contour

Use the admitted exact one-step amplitude source exact_amplitude.md §§2,6: \(K_{N,1}(Q,q)=C_h e^{i(F_0+G)(Q,q)/h}B_h(Q,q)\), with
\[
 F_0=-\frac{3Q^2-2Qq+3q^2}{8},\qquad
 |C_h|=(8\pi h)^{-1/2},\qquad
 \|B_h-1\|_{.001}<10^{-69},\qquad
 \|G\|_{.003}\le10\,|\tau/(2\pi)|.
\]
All real parts unrestricted on the strips. Cauchy on the .002 strip gives every second derivative in either variable bounded, conservatively, by \(10^{-70}\). The actual \(G\) is real on real arguments. For \(n=m-1\) internal positions the exact open-chain Abel integral is (1) of fixed_power_plane_comb_flatness; its translation/Weyl expansion justifies arbitrary real centered Gaussian regulator and passage to the exact kernel at every finite m,h. Its exact real action has negative definite Hessian (diagonal dominant quadratic part and uniformly tiny nearest-neighbour perturbation at each row) and is coercive for fixed endpoints. Center internal variables at its unique real critical point. Linear jets cancel in the full action; each edge can first have its constant and linear Taylor terms subtracted, so perturbation estimates never depend on endpoints or the center.

Write A for the positive \(n\times n\) tridiagonal matrix with diagonal 3/2 and adjacent entries -1/4. Its eigenvalues lie in [1,2] by the elementary quadratic-form bound. Choose the fixed \(a=10^{-4}\). In centered coordinates deform each internal line to
\[
                        u_j-i y_j,\quad y_j=\operatorname{clip}(u_j,-a,a),
                   \qquad z_j=u_j-y_j .
\]
This piecewise linear contour is within the amplitude and phase strips. For a Gaussian regulator \(\exp(-\varepsilon \sum u_j^2)\) shifted to the same critical point, the vertical sides at infinity vanish as in the existing open-chain proof, with bounded imaginary parts and real Gaussian damping dominating linear exponential growth; the deformed regulator has modulus ≤1 since \(|y_j|\le |u_j|\). Piecewise linear corners do not change the Cauchy deformation (split the finite contours at them, or smooth the clipping and pass to the dominated limit). On this contour the exact imaginary quadratic phase is
\[
               \operatorname{Im}[-(u-iy)^T A(u-iy)/2]
                   =u^T A y=y^T A y+z^T A y.
\]
Whenever \(z_j\ne0\), \(y_j=a\operatorname{sign}z_j\) and its neighbors have magnitudes ≤a, so \(z_j(Ay)_j\ge a|z_j|\). Thus the imaginary quadratic phase is at least
\[
                              y^T A y+a\|z\|_1.             \tag{3}
\]
The imaginary perturbation edge after subtracting its real constant and linear jet is bounded by integrating its derivative along the vertical segment from the real point. At the real point its imaginary part is zero. Its first derivative after subtraction is bounded by the strip second derivatives times the sum of magnitudes of the two complex coordinates, so the total modulus of the imaginary perturbation is at most
\[
  C10^{-70}\sum_j (|u_j|+|u_{j+1}|+|y_j|+|y_{j+1}|)
                         (|y_j|+|y_{j+1}|),
\]
with omitted endpoints set to zero **as displacements**. Since \(|y_i|\le|u_i|\), and clip is monotone in magnitude, the mixed products obey
\(|u_i||y_j|+|u_j||y_i|\le |u_i||y_i|+|u_j||y_j|\). Sum edges, obtaining at most \(C'10^{-70}\sum |u_j||y_j|=C'10^{-70}(\|y\|_2²+a\|z\|_1)\). For example C'=32 by each edge counted once. Since A≥I, (3) implies for \(\eta=10^{-3}\) the very conservative bound
\[
                    \operatorname{Im}S
                  \ge (1-\eta)(y^T A y+a\|z\|_1).          \tag{4}
\]
The clipping map has contour Jacobian magnitudes \(\sqrt2\) when |u_j|<a, 1 when |u_j|>a. Equations (3),(4) give integrability on every m-dimensional deformation, so dominated convergence removes the regulator. All constants independent of m and real endpoints.

## 2. Determinant-normalized bound without an exponential loss of a rough constant

Set \(c=1-\eta\), \(Z=\int_{\mathbf R^n}e^{-c y^TAy/h}dy=(\pi h/c)^{n/2}/\sqrt{\det A}\). Partition the deformed integral by the saturated subset J and the signs of its entries. On its complement \(z_j=0\) and \(|y_j|\le a\), while each \(y_j\) in J is fixed ±a and its \(z_j\) is the corresponding sign half-line. Enlarge the complementary y-domain to all \(\mathbf R^{n-|J|}\). The resulting Gaussian integral equals Z times the marginal density of the J coordinates at those prescribed signs. The centered Gaussian covariance is \(h A^{-1}/(2c)\) with eigenvalues in \([h/(4c),h/(2c)]\); its principal covariance submatrix has the same bounds by quadratic forms. Thus that marginal density is at most
\[
                (C h^{-1/2})^{|J|}
                       \exp(-c a²|J|/h).
\]
Indeed its inverse covariance is ≥\(2c I/h\) and the determinant is ≥\((h/(4c))^{|J|}\). Each half-line z integration in (4) contributes \(h/(ca)\). Hence summing over all signs and saturated subsets, and bounding each contour Jacobian by \(\sqrt2\), the exact integral in the kernel has modulus at most
\[
 (1+10^{-69})^m\,(\sqrt2)^n\, Z
     \left(1+C_a\sqrt h\,e^{-ca²/h}\right)^{n}.             \tag{5}
\]
The empty J contributes precisely the full determinant normalization upper bound; the binomial summation absorbs all rare saturated coordinates even when m is arbitrarily large at a fixed h. There is no assumption \(m e^{-c/h}\ll1\).

For n=0 the integral factor is 1 and the subsequent determinant formula is read with \(\det A_0=1\). For n≥1 expansion along the last row gives \(d_n=(3/2)d_{n-1}-d_{n-2}/16,\ d_0=1,d_1=3/2\). With \(\lambda=3+2\sqrt2\) this is
\[
                  d_n=4^{-n}
                       \frac{\lambda^{n+1}-\lambda^{-(n+1)}}{\lambda-\lambda^{-1}}.
\]
Multiplying (5) by \(|C_h|^m\), \(n=m-1\), hence produces
\[
 |K_{N,m}(Q,q)|\le
 \frac1{\sqrt{8\pi h}}
    \left(\frac{\lambda-\lambda^{-1}}{\lambda^m-\lambda^{-m}}\right)^{1/2}
 (1+10^{-69})^m c^{-(m-1)/2}
 \left(1+C_a\sqrt h\,e^{-ca²/h}\right)^{m-1}.               \tag{6}
\]
The first factor is the *exact bare metaplectic absolute kernel normalization*, not a dimension-dependent rough bound. Choose N sufficiently large that \(C_a\sqrt h e^{-ca²/h}<10^{-3}\). The per-time decay base is then at most
\(\lambda^{-1/2}(1+10^{-69})c^{-1/2}(1.001)<0.42\).
Also \((1-\lambda^{-2m})^{-1/2}\le(1-\lambda^{-2})^{-1/2}\) uniformly. This proves (1), and (2) follows by integrating the square of the kernel on A×B. Negative times obey the same bound by the adjoint kernel relation.

## 3. Transfer and scope

The exact comb periodization in the admitted fixed_power_plane_comb_flatness theorem is unchanged. With \(|b_m|=4(\lambda^m-\lambda^{-m})/(\lambda-\lambda^{-1})\) image terms, the triangle bound combined with (6) improves its exponent to
\[
 \max_{x,y}|(U_N^m)_{xy}|
 \le C N^{-1/2}(\sqrt\lambda)^m
 (1+10^{-69})^m c^{-(m-1)/2}
 (1+C_a\sqrt h\,e^{-ca²/h})^{m-1}.
\]
For large N the growth base is <2.42. Directly from (1) a weaker safe base is \(0.42\lambda<2.45\). This gives an enlarged logarithmic finite-torus entrywise flatness range only. It cannot yield exponential long-time finite-torus decay, and its phase cancellation over exponentially many comb images is still missing.

On the plane (1) is unrestricted in m and in moving real positions. In particular for m≥N and A,B each of any fixed polynomial length in N, the true open unmatched propagator through compact position endpoints has exponentially small norm. This may be useful for mixed-period transfer if the exact winding seam can be reduced to such a polynomial-size sum of localized open-plane blocks. No such reduction for the entire paired return grid is presently proved; the open unmatched block of the full comb includes exponentially many translations and simply dropping them would be invalid. No BGS asymptotic claim.



## 4. Exact plane Lebesgue spectrum, infinite multiplicity and all-time aperture escape

These are consequences of (1), still on the actual plane lift rather than the finite quantum torus. Let \(\rho=.42\). For each fixed large N and every compactly supported \(f,g\in L^2(\mathbf R)\), (1) gives
\[
               |\langle V_h^m f,g\rangle|
           \le C\sqrt N\,\|f\|_1\|g\|_1\rho^{|m|}
                              \quad(m\ne0).
\]
Thus their unitary cross-spectral measures have absolutely convergent Fourier series, even analytic densities on a positive-width strip in the angle variable. This follows directly from uniqueness of finite complex measures with their Fourier coefficients (trigonometric polynomials dense in continuous periodic functions). In particular all vectors in the dense compact-support subspace have absolutely continuous spectral measures. For every Lebesgue-null Borel set E the spectral projection P(E) kills that dense subspace, hence by boundedness is zero. The entire plane unitary is purely absolutely continuous.

There is in fact countably infinite Lebesgue spectral multiplicity almost everywhere. Choose a nonzero interval A with \(|A|=\epsilon N^{-1/2}\), with fixed positive epsilon sufficiently small and put \(H_A=L^2(A)\) as a subspace of \(L^2(\mathbf R)\), \(P_A\) its orthogonal projection. Equations (1),(2) give
\[
  \sum_{m\ne0}\|P_A V_h^m P_A\|\le
       2 C\epsilon \sum_{m\ge1}\rho^m\le\tfrac12 .
\]
For finitely supported sequences of \(f_j\in H_A\), the synthesis map \(T(f_j)=\sum_{j\in\mathbf Z}V_h^j f_j\) therefore satisfies
\[
 \tfrac12\sum_j\|f_j\|²\le\|T(f_j)\|²\le\tfrac32\sum_j\|f_j\|².
\]
Expand the square, grouping off-diagonal k−j=m; absolute sum in each group is bounded by the displayed compression norm times \(\sum_j\|f_j\|\|f_{j+m}\|\le\sum_j\|f_j\|²\). Extend T to \(\ell^2(\mathbf Z;H_A)\); it is bounded and bounded below with closed range. It exactly intertwines the bilateral shift with V_h, and the range is invariant under both V_h and V_h^{-1}. Its polar unitary onto this reducing subspace also intertwines: \(T^*T\) commutes with the shift by unitarity of V_h, hence so does its inverse square root. Fourier transform of the bilateral shift has Lebesgue measure and constant fibre dimension \(\dim H_A=\aleph_0\). Since the full plane Hilbert space is separable, purely AC by the preceding argument, and contains this reducing subspace, its multiplicity is exactly countably infinite a.e., with full unit circle spectrum. No point/singular continuous spectrum remains on the plane.

Moreover the compression estimate directly supplies a uniform all-time quantum observation/escape bound
\[
  \sum_{j\in\mathbf Z}\|P_A V_h^j f\|_2²\le \tfrac32\|f\|_2²
\]
for every plane state f (take the adjoint of the synthesis map and reverse time). More generally, take any countable family of pairwise distinct integer dates t_j and any measurable moving position apertures A_j of measures ≤\(\epsilon N^{-1/2}\) at those dates. For their direct sum synthesis \(\sum_j V_h^{t_j} f_j,\ f_j\in L²(A_j)\), each off-diagonal compression norm is ≤\(C\epsilon\rho^{|t_i-t_j|}\) by (2), irrespective of where the apertures move. Since the dates are distinct, every row and column sum of these scalar off-diagonal bounds is at most \(2C\epsilon\sum_{m\ge1}\rho^m\le1/2\). The Schur or Cauchy convolution estimate yields the same two-sided norm bound, then adjoint gives
\[
          \sum_j\|P_{A_j} V_h^{-t_j}f\|_2²
                                  \le\tfrac32\|f\|_2².
\]
Alternatively for arbitrary common bound |A_j|≤L, the right side is \((1+C'\sqrt N L)\|f\|²\), without the lower synthesis bound. These exact all-time moving aperture statements concern the lifted plane unitary. They cannot be asserted on the torus, where finite-dimensional recurrence is unavoidable; any transfer must control coherent deck summation.

## 5. Uniform fundamental Bloch-section correlation by the exact unitary Zak transform


The same estimate gives a dimension-controlled contraction for smooth test sections of the **fundamental** rank-N Bloch bundle, not just the rank-N² adjoint transport. This does not rely on any transfer spectral-gap or resolvent constant.

In the exact odd-comb convention of physical_dense_winding_mass_and_sign_20261202.md (final section), the fibre map on Schwartz functions is
\[
 (\Theta f)_{(\alpha,\delta),j}
  =N^{-1/2}\sum_{a\in\mathbf Z}e(-\alpha a)
                      f((j+\delta)/N-a),\quad
       \alpha,\delta\in[0,1),\quad 0\le j<N.
\]
These representatives give a measurable coordinate frame for the bundle on this unit square (boundary transitions preserve the fibre metric). Integrating squared norm in α and applying Fourier Parseval, then integrating δ and summing a,j shows
\(\|\Theta f\|_{L²(\mathbb T²;\mathcal H)}²
=N^{-1}\sum_{a,j}\int_0^1|f((j+\delta)/N-a)|²d\delta=\|f\|_2²\).
Here \(q=(j+\delta)/N-a\) ranges over pairwise disjoint half-open intervals tiling the real line. Conversely for an arbitrary measurable L² section F take its α-Fourier coefficients \(F_a(\delta)\) with the matching sign, and define f on those intervals by \(f((j+\delta)/N-a)=\sqrt N(F_a(\delta))_j\). This yields an L² function with Θf=F, establishing exact unitarity of the direct integral, without imposing chart boundary conditions on measurable sections. The admitted deck covariance gives \(\Theta V_h=\mathscr V\Theta\), where \(\mathscr V F(\xi)=V_{B^{-1}\xi}F(B^{-1}\xi)\) is the actual fundamental fibre section transport. (Use the same one-step metaplectic scalar as in the exact plane map; a global phase cannot affect absolute estimates.)

For s>1/2 define the norm \(\|F\|_{H^s_\alpha L²_{\delta,j}}²=\sum_a(1+a²)^s\|F_a\|_{L²_\delta(\ell²_j)}²\) in these exact representatives. No derivatives in δ or across its chart seam are needed. The inverse formula and Cauchy-Schwarz give
\[
 \begin{split}
 \|f\|_1
   &=N^{-1/2}\sum_{a,j}\int_0^1|(F_a(\delta))_j|\,d\delta\\
   &\le\sum_a \|F_a\|_{L²_\delta(\ell²_j)}
    \le \left(\sum_a(1+a²)^{-s}\right)^{1/2}
                        \|F\|_{H^s_\alpha L²_{\delta,j}} .
 \end{split}
\]
Every F of finite displayed norm thus corresponds to an L¹∩L² plane vector with no N-dependent loss. The exact kernel (1), extension from compact approximants in L¹∩L², and unitarity imply for all such test sections and m≠0,
\[
 \left|\int_{\mathbb T²}
          \big\langle (\mathscr V^m F)(\xi),G(\xi)\big\rangle\,d\xi\right|
  \le C_s\sqrt N\,\rho^{|m|}
         \|F\|_{H^s_\alpha L²_{\delta,j}}
         \|G\|_{H^s_\alpha L²_{\delta,j}} .
\]
This is a uniform exponential correlation estimate for the actual **single** fundamental Bloch unitary transport, in one explicit directional Sobolev test norm. It is independent of the corresponding adjoint Ruelle contraction. It allows polynomially growing test-section norms at Heisenberg times. It does not provide a point evaluation or a periodic grid trace bound, since these are distributional and the relevant test norm can grow exponentially (or be infinite). To control a mixed-period physical return via this estimate, its unmatched fundamental leg must first be expressed with admissible test sections of controlled norms; no such full finite-torus seam identification is asserted here.


### A limitation on near-zero graph localization using only the absolute plane kernel

For completeness one simple smooth-kernel readout of the fixed twist cannot be combined directly with (1). Consider a smooth bundle integral kernel R(\xi,\eta) in the above unit-square coordinates, supported in local charts where the near-zero unwrapped branch \(\eta=B^m\xi\in\mathbb R²\) lies in the chosen representatives (translate each chart if needed). Suppose on that local branch \(R(\xi,B^m\xi)=r(\xi)T_\xi\), with \(r\ge0,\ \int_{\rm branch}r(\xi)d\xi=1\), and \(T_\xi\) any unitary matrix identifying the fibres. This normalization represents a probability-weighted matrix trace readout of the local hyperbolic graph. Restrict to one unwrapped branch (no multiple graph points from different deck integers at the same projected pair below).

The exact inverse Zak operator kernel on the plane is, in coordinates \(q=(j+\delta)/N-a,\ q'=(k+\delta')/N-b\), up to the consistent Fourier signs, \(N\,\widehat R_{ab;jk}(\delta,\delta')\) with two α-Fourier indices. Thus its L¹(\(\mathbb R²\)) norm is exactly
\[
 N^{-1}\sum_{a,b,j,k}\int |\widehat R_{ab;jk}(\delta,\delta')|\,d\delta d\delta'.
\]
Assume finite so the Fourier series absolutely converges for a.e. δ,δ' (smooth R ensures this under a smooth chart with compact support). For each such pair, the Fourier sum of absolute values is at least \(|R_{jk}(\xi,\eta)|\) at any specified α,α′. On the unwrapped graph, projection \((\alpha,\delta)\mapsto(\delta,\delta')\), with \(\delta'=(B^m)_{21}\alpha+(B^m)_{22}\delta\), is one-to-one and has constant absolute Jacobian \(|(B^m)_{21}|\). Choosing the graph-selected pair α,α′, and summing j,k, gives pointwise at least \(r(\xi)\sum_{j,k}|(T_\xi)_{jk}|\ge Nr(\xi)\), since each unit row has ℓ¹≥1. Integrate only the projected graph domain and change variables. The inverse Zak L¹ kernel norm is therefore at least \(|(B^m)_{21}|\), of size comparable to \(\lambda^m\) in the fixed dual integer coordinate axes.

Consequently a bound obtained solely by pairing this inverse Zak kernel in absolute value with the plane dispersive sup norm loses at least this graph-normalization factor; the allowed majorant \(C\sqrt N\rho^m\|R_{\rm plane}\|_1\) cannot yield a vanishing estimate using this specific local graph reconstruction. This is not a lower bound for the actual oscillatory pairing, and it rules out neither a signed kernel estimate nor more general distributional/other graph readouts. It isolates the exact geometric cost that prevents transferring the plane theorem to the exceptional fixed twist in this straightforward manner.
