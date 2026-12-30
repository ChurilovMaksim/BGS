# The full late law of centered Planck response and simultaneous small-ball exclusion

On the literal projectively independent tower \(N=41^n\), let \(D(m)\) be the actual traceless real-unitary Planck susceptibility in (1)–(2) of the physical Weyl-packing result (exact ecaddfeeffd99f72e11cb2d01eafe66573a30e29f98f6c0e3950bb8686a5e9e0). Write \(U\phi_j=e(\theta_j)\phi_j\) with turns, let \(a_j\) be its proof's vectors on all nonzero Weyl displacements, \(H=(\langle a_i,a_j\rangle)_{ij}\), \(\mu_N=\operatorname{Tr}H/N\ge c_*>0\). For any finite normalized nonnegative profile \(w=(w_l)_{l\in\mathbb Z}\), set
\[
 T_w(A)=\sum_l w_lD(A+l),\qquad H_w=\sum_l w_l \Delta_l^* H\Delta_l,\quad
 \Delta_l=\operatorname{diag}(e(l\theta_1),\ldots,e(l\theta_N)),\quad
 K_w=H_w/\operatorname{Tr}H .
\]
This covers one clock, a full original Heisenberg-length tent, any shorter or longer finite window, and arbitrary non-contiguous fixed date sets, uniformly. Only the integer translation \(A\) is averaged *at fixed dimension first*. Use \(\mathbb E_{\rm late}\) for the limit of such clock means; it is uniform in the averaging interval's starting integer for each fixed dimension and profile.

**Full joint law mechanism.** For any finite family of profiles \(w_r\) and nonnegative Laplace arguments \(s_r\), letting \(s=\sum_r s_r\),
\[
 \left|\mathbb E_{\rm late}\exp\left(-\sum_r s_r T_{w_r}/\mu_N\right)
       -\det\left(I+\sum_r s_r K_{w_r}\right)^{-1}\right|
       \le C s^2/\log N.                                                \tag{1}
\]
Different profile matrices need not commute; the Gaussian comparator is one common standard complex vector for the entire family, not independent samples. Uniformly in one or more profiles, this identifies every fixed-dimensional weak law via its positive Laplace transform whenever the comparator converges. In particular for any single profile, after selection of any subsequence on which the ordered eigenvalues \(\lambda_{j,N}(K_w)\) tend to \(\lambda_j\) at each fixed \(j\), one has the normalized late law
\[
 T_w/\mu_N\ \Longrightarrow\
    1-\sum_{j\ge1}\lambda_j+\sum_{j\ge1}\lambda_j E_j,\qquad
 E_j\ {\rm independent}\ {\rm Exp}(1).                               \tag{2}
\]
Here \(\sum\lambda_j\le1\); no particular eigenvalue profile is asserted achieved by the native maps. In particular concentration at one is equivalent to \(\|K_w\|_{\rm op}\to0\); a single macroscopic mode is not ruled out merely by removal of the scalar.

**Quantitative near-zero exclusion** for the *actual* response: uniformly for \(x\ge0\), every profile as above and all sufficiently large tower dimensions,
\[
 \overline{\mathrm{dens}}\{A:T_w(A)\le x\mu_N\}
          \le C\big(x+\log\log N/\log N\big).                        \tag{3}
\]
This improves a fixed positive fraction of successful translates to vanishing upper density of unusually small ones for every \(x_N\downarrow0\). It does not assert that every translate avoids a small value or provide a bound at translation zero.

## 1. Uniform small influence of each physical Floquet eigenstate

The native short coherent-state prefix (see 9890da4f and its independently recovered native propagation) gives a uniform spectral mass bound for the actual \(g_x\): for every arc \(I\) its spectral probability is \(\le C(|I|+1/\log N)\). For completeness the short sum \(\sum_{1\le j\le L}|\langle g_x,U^j g_x\rangle|\le C\), \(L=\lfloor c\log N\rfloor\), bounds the convolution with the Fejér kernel by \(C\), and its central order-\(L\) peak bounds the mass of a single spectral atom by \(C/L\), uniformly in \(x\). Thus \(|\langle g_x,\phi_j\rangle|^2\le C/\log N\) for each actual eigenstate. Tightness gives their sum over \(x\) equal to \(N\).

The diagonal \(H_{jj}=\sum_{d\ne0}|G_d|^4|\langle\phi_j,W_d\phi_j\rangle|^2\) is bounded by the same sum over all \(d\) with \(|G_d|^2\) weights. Weyl Fourier Parseval applied to the Husimi values of the rank-one projector \(|\phi_j\rangle\langle\phi_j|\), with the normalization in (1) of ecaddfef, identifies the latter exactly with \(\sum_x|\langle g_x,\phi_j\rangle|^4\). It follows that
\[
  \max_j H_{jj}\le C N/\log N,\qquad
  \delta:=\max_j (K_w)_{jj}=\max_j H_{jj}/\operatorname{Tr}H
       \le C/\log N.                                                   \tag{4}
\]
The lower \(\operatorname{Tr}H\ge c_*N\) from centered pure-state Weyl packing is essential; no upper bound for the microscopic spectral density is used. Because every \(\Delta_l\) is diagonal, the influence bound is uniform in *all* selected profiles, whatever their lengths or locations. It refers to eigenstate columns, not just individual Weyl labels. The distinct TRACE1506 \(O(1/\log N)\) bound on individual nonzero Weyl rows, when combined with the same packing, also shows that no \(o(\log N)\) selected displacements can account for a nonvanishing fraction of the full centered mean. That row bound alone does not give (4).

TRACE1005 implies equality between the late mean of any continuous balanced function of \(e(A\theta_j)\) and its expectation for independent uniform unit complex numbers \(z_j\). Indeed nonzero balanced integer characters average to zero by the finite geometric series and uniform trigonometric approximation applies; common rotation invariance removes the missing single global phase. At each finite dimension, the joint response is therefore exactly the joint law of \(z^*K_{w_r}z\) for one vector \(z\). To bound upper density of an event it suffices to dominate its indicator by the continuous exponential test used below; there is no boundary mass assumption.

## 2. Dimension-independent replacement and spectral loss of mass

For \(s>0\), \(K=\sum s_r K_{w_r}/s\) is PSD with trace one and the same diagonal influences. Write \(v_j=K^{1/2}e_j\), so \(z^*Kz=\|\sum_j z_jv_j\|^2\) with \(\sum_j\|v_j\|^2=1,\ \sum_j\|v_j\|^4\le\delta\). Replace the \(z_j\) one by one by independent standard circular complex Gaussians \(g_j\) of variance one. Treat the complex Hilbert space as real and use \(f_s(u)=\exp(-s\|u\|^2)\). Its fourth multilinear derivative has operator norm bounded by \(C s^2\) independently of the dimension: differentiating gives terms bounded by \(C(s^2+s^3\|u\|^2+s^4\|u\|^4)e^{-s\|u\|^2}\). Conditional on all other coordinates, the real two-dimensional moments of \(z_j\) and \(g_j\) through degree three agree (centered, same isotropic covariance, all third moments zero). Third-order Taylor thus leaves an error \(C s^2\|v_j\|^4\), since both scalar fourth absolute moments are bounded. Summing yields \(C s^2\delta\). After replacement, diagonalizing the *combined* matrix \(K\) and integrating each circular Gaussian gives the determinant in (1); \(s=0\) is immediate. The replacement principle is classical (context: S. Chatterjee, [A generalization of the Lindeberg principle](https://arxiv.org/abs/math/0508519)); this fourth-order Hilbert estimate is proved directly here.

For (2), pad each finite eigenvalue list by zeros. Passing to ordered coordinate limits gives a summable nonnegative sequence by Fatou. For each fixed \(s\) and tail after rank \(h\),
\[
 0\le \sum_{j>h}(s\lambda_{j,N}-\log(1+s\lambda_{j,N}))
      \le s^2\lambda_{h+1,N}/2.
\]
Let \(N\to\infty\), then \(h\to\infty\). The determinant limit is precisely the Laplace transform of (2), including the **constant** mass left by infinitesimal modes. The exponential series converges almost surely and in \(L^1\) by nonnegativity and summability. The nonnegative response laws are tight since their mean is one. Laplace uniqueness implies (2). If the maximal eigenvalue vanishes the limit is one; if some positive limit stays, the exponential summand has positive variance, so convergence to one fails.

## 3. Small balls beyond the additive Taylor error

We prove a sharper small-ball estimate than follows by optimizing (1) alone. Test the actual Steinhaus law by an *auxiliary* independent standard complex Gaussian \(\zeta\) in the Hilbert space. For fixed vector \(u\),
\(\mathbb E_\zeta e^{2i\sqrt{s}\operatorname{Re}\langle\zeta,u\rangle}=e^{-s\|u\|^2}\).
Conditioning on \(\zeta\) and averaging the independent \(z_j\), the actual Laplace transform is the expectation of the product of scalar factors
\[
 J_0(2\sqrt s|\langle\zeta,v_j\rangle|),\qquad
 J_0(r)=(2\pi)^{-1}\int_0^{2\pi} e^{ir\cos u}\,du.
\]
Their global moduli are at most one. For \(0\le r\le1\) one has \(0\le J_0(r)\le e^{-c r^2}\): the integrand's real part is positive there, and \(1-\cos t\ge c t^2\) for \(|t|\le1\) with mean \(\cos^2 u=1/2\). This elementary bound does not require the factors to be positive outside that interval.

Put \(u=1/(4s)\). On the event \(\max_j |\langle\zeta,v_j\rangle|^2\le u\) the product is at most \(\exp(-c s\sum_j|\langle\zeta,v_j\rangle|^2)\) with an absolute constant. If \(u\ge\delta\), the complementary probability is at most \(\delta^{-1}e^{-u/\delta}\): union bound and, writing \(b_j=\|v_j\|^2\), for \(0<b_j\le\delta\le u\) one has \(e^{-u/b_j}\le(b_j/\delta)e^{-u/\delta}\) by monotonicity of \(b^{-1}e^{-u/b}\). Coordinates with \(b_j=0\) contribute nothing. No independence of the Gaussian projections in this event is required. Integrating the good upper bound over all \(\zeta\), diagonalization gives a factor \(\det(I+c sK)^{-1}\le(1+c s)^{-1}\) via its positive eigenvalues and trace one. Hence
\[
 \mathbb E_{\rm late} e^{-s T_w/\mu_N}
      \le (1+c s)^{-1}+\delta^{-1}\exp[-1/(4s\delta)] \quad
       (s>0,\ 4s\delta\le1).
\]
Choose \(s=\min(x^{-1},[16\delta\log(2/\delta)]^{-1})\), omitting the first term for \(x=0\). For all requested large dimensions \(4s\delta\le1\); the exponential error is at most \(\delta^3/16\) and \(e^{sx}\le e\). Markov's inequality for the decreasing exponential test, (4), and monotonicity of \(\delta\log(2/\delta)\) in the small-\(\delta\) range prove (3).

**Boundary.** TRACE1238 already transferred the *scalar* trace-window form to a late phase ensemble, and TRACE1506 already treated four marked Weyl moments. Here the preparation is the particular, non-scalar normalized physical Planck susceptibility and the leverage comes from its lower quantum uncertainty and upper eigenstate Husimi concentration. No assumed microscopic repulsion, independent eigenvectors, or short-time-to-late-time interchange. A hypothetical profile with one nonzero limiting eigenmass gives an exponential fluctuation, not universal concentration; identifying the eigenmasses for the literal Heisenberg tent, or controlling its value at the original translation \(A=0\), remain open.
