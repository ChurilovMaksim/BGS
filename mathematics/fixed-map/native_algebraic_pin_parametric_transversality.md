# Exact parametric transversality at the algebraic physical pin

**BGS-TRACE-1056.**

Let \(N\ge3\) be odd with \(7\nmid N\), with the unchanged \(A_N,M_N\) and family \(U(t)=e^{itA_N}M_N\). This includes \(N=41^n\) and the literal algebraic \(t_0=N10^{-80}\). At every nonzero real algebraic t, the eigenphases are simple by FM-008, and their instantaneous velocities \(v_i(t)=\partial_t\theta_i(t)\) are pairwise distinct. This is an exact finite-N transversality statement, not an N-scale level-speed or spacing estimate.

## 1. Polynomial eliminant and an imaginary-time witness

Write \(\chi(z,t)=\det(zI-U(t))\), \(f(z,t)=\operatorname{Tr}(A_N\operatorname{adj}(zI-U(t)))\). At each simple eigenvalue \(\lambda_i\), the rank-one spectral projector is \(P_i=\operatorname{adj}(\lambda_i I-U)/\partial_z\chi(\lambda_i,t)\). The complex logarithmic derivative is \(\lambda_i'(t)=i\lambda_i\operatorname{Tr}(A_NP_i)\). Put \(v_i=\operatorname{Tr}(A_NP_i)\), equal to the real phase velocity on the real axis. The single polynomial eliminant
\[
 H_t(w)=\operatorname{Res}_z\big(\chi(z,t),w\,\partial_z\chi(z,t)-f(z,t)\big)
       =\prod_i \partial_z\chi(\lambda_i,t)(w-v_i)
 \tag{1}
\]
holds when the \(\lambda_i\) are simple, using monicity in z. Its \(w\)-discriminant is polynomial in the entries of \(U(t),A_N\); at simple points it is
\[
 \operatorname{disc}_w H_t
 =\Big(\prod_i\partial_z\chi(\lambda_i,t)\Big)^{2N-2}
       \prod_{i<j}(v_i-v_j)^2 .
 \tag{2}
\]
This eliminates all eigenvalue labels and clears denominators. If the leading coefficient happens to vanish at other t, the discriminant is still evaluated as the fixed algebraic polynomial in the N+1 coefficients; on simple points it is the ordinary degree-N discriminant above.

We reuse only two FM-008 inputs: the real eigenvalues of \(A_N\) are simple, and all principal minors of \(M_N\) in its eigenbasis are nonzero. Sort the eigenvalues \(a_1>\cdots>a_N\), and let \(b_r\) be the principal M minor on labels \(1,\ldots,r\), \(b_0=1\). For complex \(\sigma\) with \(\Re\sigma\to+\infty\), \(|\Im\sigma|\le 2\), the elementary characteristic coefficients of \(U(-i\sigma)=e^{\sigma A_N}M_N\) obey
\[
 e_r(\sigma)=b_r e^{\sigma(a_1+\cdots+a_r)}(1+O_N(e^{-c_N\Re\sigma})).
\]
Indeed each other size-r subset has a strictly smaller real exponent; the estimate is uniform on the bounded imaginary strip. For eigenvalue j, rescale \(\lambda=e^{\sigma a_j}w\). The characteristic polynomial on a fixed disk about \(w=b_j/b_{j-1}\ne0\) has only the adjacent \(r=j-1,j\) coefficient terms at maximal exponential size. The same strict-exponent estimate on this disk and Rouché give one simple root
\[
 \lambda_j(-i\sigma)=e^{\sigma a_j}
        \big(b_j/b_{j-1}+O_N(e^{-c_N'\Re\sigma})\big)
\]
uniformly on the strip for large \(\Re\sigma\). The other roots have different exponential modulus scales, so the analytic root label is unambiguous. Cauchy's derivative estimate for the analytic rescaled root on fixed radii inside the strip now gives
\[
 v_j(-i\sigma)=\frac{d}{d\sigma}\log\lambda_j(-i\sigma)
                   = a_j+O_N(e^{-c_N''\Re\sigma})
\]
along large real \(\sigma\). Hence (2) is not identically zero.

The entries of \(A_N,M_N\) and the spectral projectors of \(A_N\) are algebraic. Each entry of \(U(t)\) is a finite linear combination of \(e^{ita_j}\) with algebraic coefficients, and (2) after elimination is accordingly an exponential polynomial with algebraic coefficients and real algebraic frequencies. At nonzero algebraic t, collect equal frequencies; Lindemann–Weierstrass (the existing FM-008 external input) excludes any zero of such a nonidentically-zero polynomial. This proves pairwise velocity separation at every prescribed nonzero algebraic t. Projective phases and global scalar choices of \(M_N\) do not affect \(P_i\) or velocities; use the standard algebraic representative in the argument.

## 2. Consequences and precise scaling

The kinetic parameter is \(U_s=e^{isA_N/N}U(t_0)=U(t_0+s/N)\). Thus
\(\partial_s(\theta_i-\theta_j)|_{s=0}=(v_i(t_0)-v_j(t_0))/N\ne0\).
For each fixed N there is a neighborhood of the pin where all these relative derivatives retain sign and magnitude at least \(\eta_N=\frac1{2N}\min_{i\ne j}|v_i(t_0)-v_j(t_0)|>0\). On a sufficiently small interval to make the individual wrapped gap lifts single-valued, each pair spends at most \(2\epsilon/\eta_N\) physical s-time in any arc of radius \(\epsilon\). This is a finite-N change-of-variables estimate, and neither \(\eta_N\) nor the admissible neighborhood is bounded uniformly here. Nonzero algebraic t does not imply the velocities are separated by a useful power of N; it only excludes exact velocity collisions.

A repository search of the current fixed-map and spectral-research mathematics plus the registry for velocity collisions, pairwise distinct phase velocities, algebraic velocity/transversality and stationary eigenphase gaps found no prior theorem of this scope. FM-008 already contains Jacobi simplicity and total minor nonvanishing, all-power simplicity, transcendence of ratios and trace squares; none is a new claim here. The balanced visit twist comparator already shows that qualitative nonconstant relative velocities alone need not control a microscale pair average. No external priority claim is made.

## 3. Finite-N positive-time averaging beyond the literal local neighborhood

There is a quantitative **speed-weighted** coarea bound that avoids the unknown minimum \(\eta_N\), but has enormous dimension dependence. Let \(\zeta=e^{i\omega}\ne1\). The algebraic multiplicative gap resultant
\[
 R_\zeta(t)=\prod_{a,b}(\zeta\lambda_a(t)-\lambda_b(t))
\]
is homogeneous of degree \(N^2\) in the entries of \(U(t)\). It is nonidentically zero for each such \(\zeta\): the large imaginary-time spectrum from §1 has mutually distinct modulus scales, and same-label terms do not vanish since \(\zeta\ne1\). On the real line its expansion has at most \(K_N=\binom{N^2+N-1}{N-1}\) distinct real frequencies, all of absolute value \(\le B_N=N^2\|A_N\|\); an upper count by multisets of \(N^2\) frequencies suffices.

An elementary zero count for any such nonzero exponential polynomial on an interval of length \(T\) is \(C K_N(1+B_NT)\), independent of how small the coefficients or \(|\zeta-1|\) are. To see it, rotate to a nonzero real part; its zero set contains the zeros of the complex function. On each subinterval of length \(<\pi/B_N\), one eliminates a sine/cosine frequency pair \(\omega'\) by \(f\mapsto f''+\omega'^2f\). The positive multiplier \(h(t)=\cos(\omega'(t-t_{\rm mid}))\) there gives \((h^2(f/h)')'=h(f''+\omega'^2f)\), so two applications of Rolle lose at most two zeros. A single surviving frequency mode has at most one zero on that subinterval, and a nonzero constant none. Summing over subintervals proves the count.

For any compact real parameter interval \(I\) and angle \(0<\delta<\pi\), apply one-dimensional coarea to the ordered phase differences modulo \(2\pi\). Local analytic labeling of eigenphases follows from real-analytic Hermitian logs in small clusters and Rellich, or away from finitely many discriminant zeros one may just use simple analytic local branches and standard continuous Lipschitz lifts across the isolated crossings. Every \(\omega\ne0\) has at most \(CK_N(1+B_N|I|)\) distinct preimage times because each is a zero of \(R_{e^{i\omega}}\); each time hosts at most \(N(N-1)\) ordered pairs. The omitted \(\omega=0\) has zero measure. Thus
\[
 \int_I \frac1{N^2}\sum_{a\ne b}
    |\partial_t(\theta_a-\theta_b)|
    {\bf1}_{|\theta_a-\theta_b|_{\mathbb T}\le\delta}\,dt
 \le C\delta\,K_N(1+B_N |I|).
\]
The same bound for the speed-weighted integral in s uses \(I=t_0+I_s/N\) and change of variables. Unlike the local pin statement this holds on arbitrary fixed finite positive-time intervals and involves no unknown minimum speed; it is not an unweighted bound and its constants provide no advantage at \(\delta\asymp N^{-1}\).

For completeness, even unweighted coupling averages decay in oscillatory clock frequency for **fixed \(N\)**, not at \(m\asymp N\). The velocity discriminant in (2) is homogeneous of degree \(D_v=2N(N-1)^2\) in \(U\): scaling \(U\) multiplies the degree-N eliminant coefficients by scale\(^{N(N-1)}\), since all \(v_i\) are unchanged; its discriminant is homogeneous of degree \(2N-2\) in those coefficients. Its exponential polynomial therefore has at most \(K_v=\binom{D_v+N-1}{N-1}\) frequencies. Any zero has multiplicity at most \(K_v-1\) by the Vandermonde in the derivatives of distinct exponentials. Along local real-analytic branch labels, (2) extends across a possible eigenvalue crossing by analyticity. Thus a velocity difference cannot vanish identically, and any zero of it has order at most \(\lfloor(K_v-1)/2\rfloor\). For any fixed \(N,I\), compactness, finite local branch labeling and finite-type van der Corput give
\[
 \int_I e^{im(\theta_a(t)-\theta_b(t))}\,dt
   =O_{N,I}(|m|^{-1/(1+\lfloor(K_v-1)/2\rfloor)})\qquad(a\ne b).
\]
If using local branch labels, sum their finitely many subinterval integrals; the symmetric pair total is unchanged by relabeling. At order-one finite type one may subdivide into finitely many intervals of monotonicity of the first derivative, by real analyticity on larger local neighborhoods. Indeed this decay also follows qualitatively from absolute continuity of the gap's pushed interval measure. It yields the diagonal \(1/N\) limit for the coupling-averaged \(|q_m|^2\) at fixed N. The exponent tends to zero extremely fast and the constant is not uniform, so this cannot be transported to a native Heisenberg-time \(m/N\) limit. No upper bound on the unweighted crowding of the pin is obtained.
