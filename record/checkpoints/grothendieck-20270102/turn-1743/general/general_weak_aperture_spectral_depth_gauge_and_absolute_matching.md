# Weak-aperture spectral equivalence and absolute microscopic phase matching without eigenvector-local Gram control

**Scope.** Use the general setting of general_weak_aperture_matrix_return_fourier_exponential_law.md SHA 1727b35646145b2cc226c70bbd0527a4e3d1ecbcb562c588cbdda355f4b1ba9c. Let \(U=U_N\) be any unitary, \(0\le C=C_N\le I\), \(r=\operatorname{Tr}C\to\infty\), \(a=r/N\), and assume
\[
 \sigma=a^{-1}\left\|T^{-1}\sum_{j=1}^T U^{-j}CU^j-aI\right\|_{2,N}\to0,
 \qquad NT/r^2\to0.
\tag{1}
\]
Choose fixed \(s>0\), either \(D=e^{-sC/r}\) or \(D=I-(1-e^{-s/r})C\), \(K=DU\). Define \(\gamma=-\log\det D=s+O_s(r^{-1})\) (exact \(s\) in the exponential case), \(\rho=e^{-\gamma/N}\), \(K_0=\rho U\), and
\[
 \epsilon_N=\sigma+NT/r^2+T/r\to0.
\]
We prove:
* Under (1) alone, the damped normalized radial depths \(y_j=-N\log|\lambda_j(K)|\) converge to \(s\) in label-averaged \(L^1\). The original and damped angular microscopic processes, coupled at the **same** uniform origin, have identical weak limits and their distance in the vague topology tends to zero in probability. All bounded integer products of shifted scalar Blaschke phases balanced separately at each fixed strength transfer, without an extra phase gauge assumption on the processes.
* Under the additional mild rate \(\epsilon_N\log(N/r)\to0\), there exists a permutation matching the actual eigenvalues of \(K\) and those of \(\rho U\) with **unnormalized total absolute complex displacement \(o(1)\)**. In particular the normalized scalar Blaschke determinants transfer in boundary \(H^2\), with their absolute constant-coefficient phase gauges, including unbalanced products across distinct strengths.

The rate condition holds for the actual native hard and soft slow moving apertures (caf44741, a632c443 and their relative QE constructions). This is not a weak heat perturbation of the target: the normal comparison has precisely the original unchanged phases. Neither the actual Sine₂ law nor a scalar Laplace upper pin is evaluated.

## 1. Radial concentration under only (1), and determinant degree

The direct block expansion of 1727b356 §1 yields, with the exact \(\rho\) above,
\[
 \|K^m-\rho^m U^m\|_{2,N}
   \le C_s[(m/N)\epsilon_N+T/r],\qquad m\ge0.
\tag{2}
\]
Indeed \(D=I-(s/r)C+O_{op}(r^{-2})\), the difference from using \(\gamma\) instead of \(s\) in the scalar block is \(O_s(T/(Nr))\), absorbed in the right side. Contractivity permits all complete-block telescopes; no compact-time truncation of (2) is needed (one may cap the right side at 2). Thus \(\|K^N\|_{HS}^2/N\to e^{-2s}\).

By invertibility of \(D\), every eigenvalue of \(K\) is nonzero and \(y_j\ge0\). The determinant identity gives \(N^{-1}\sum_j y_j=\gamma\to s\). In a unitary Schur basis, diagonal entries of \(K^N\) are the powers of its eigenvalues; hence
\[
 e^{-2\gamma}\le N^{-1}\sum_j e^{-2y_j}
                 \le N^{-1}\|K^N\|_{HS}^2\to e^{-2s},
\]
where the first inequality is Jensen. The nonnegative strictly-convex tangent remainder
\(g_s(y)=e^{-2y}-e^{-2s}+2e^{-2s}(y-s)\)
therefore has label mean tending to zero. It is positive away from \(s\), grows linearly at infinity, and for each \(\eta>0\), \(|y-s|\le\eta+C_{s,\eta}g_s(y)\) on \(y\ge0\). This proves \(N^{-1}\sum|y_j-s|\to0\). In particular all except \(o(N)\) labels lie in any fixed strip \(|y-s|<\eta\); the number with \(|\lambda_j|<1/2\) is eventually zero since any such label contributes \(y_j/N\ge\log2\) to the mean depth deviation.

For \(B=(I-D^2)^{1/2}\), the unitary colligation return of 1727b356 is \(W(z)=D-zBU(I-zK)^{-1}B\). Since \(D\) is invertible and \(D+BD^{-1}B=D^{-1}\), ordinary determinant multiplication and \(\det(I-AB)=\det(I-BA)\) give
\[
 F(z):=\det W(z)=\det D\,\frac{\det(I-zD^{-1}U)}{\det(I-zK)}.
\tag{3}
\]
Here \(D^{-1}U=(K^*)^{-1}\) exactly; thus \(F\) is the normalized scalar finite Blaschke product with zeros \(\overline{\lambda_j(K)}\), allowing the boundary zeros to cancel and contribute constant 1 factors. Its constant coefficient is real positive \(\det D\); it is an inner of degree at most \(N\). The original width-\(s\) inner is \(F_0(z)=\det(e^{-s/N}I-zU)/\det(I-e^{-s/N}zU)\) with degree \(N\), real positive constant.

## 2. Joint local holomorphic equivalence and phase-balanced hierarchy under (1)

For a common uniform angle \(\Theta\), define the analytic functions on the upper half-plane
\[
 f_N(\zeta)=F(e^{i\Theta+i\zeta/N}),\qquad
 f_{0,N}(\zeta)=F_0(e^{i\Theta+i\zeta/N}).
\]
The weak-aperture trace-norm defect law 1727b356 §6 states for every fixed \(d>0\) the \(L^1(d\Theta)\) convergence of \(|F(e^{-d/(2N)+i\Theta})|^2-|F_0(e^{-d/(2N)+i\Theta})|^2\) to zero. By stationarity this applies at every fixed \(\zeta\) with positive imaginary part. Both holomorphic fields are uniformly bounded by one. Their joint laws are tight in the compact-open topology by Montel (the unit ball is a compact metrizable family on compact exhaustions of the upper half-plane). Every paired subsequential limit \((f,f_0)\) has equal moduli at a countable dense set and hence throughout the domain. If not identically zero, \(f=\kappa f_0\) for a sample-dependent unimodular constant \(\kappa\), by the open mapping theorem after removing common zeros of identical order.

The common zero function has probability zero. For any finite Blaschke \(B_N(z)=\sum_{m\ge0}b_mz^m\) of degree at most \(N\), Parseval plus winding give \(\sum|b_m|^2=1\), \(\sum m|b_m|^2\le N\). Hence for fixed \(h>0\),
\[
 \mathbb E|B_N(e^{-h/N+i\Theta})|^2\ge1-2h,\qquad
 \mathbb E|B_N(e^{-h/N+i\Theta})-B_N(e^{i\Theta})|^2\le h.
\tag{4}
\]
The second uses \((1-e^{-x})^2\le x\); the first uses \(1-e^{-2x}\le2x\). The first inequality persists under every paired analytic local limit. Since \(|f_0(ih)|\le1\), the probability \(f_0\equiv0\) is at most \(2h\) for all \(h>0\), hence zero.

The interior zeros of \(f_{0,N}\) are exactly the original eigenphase points at height \(s\), in angular microscopic units of period \(2\pi N\); those of \(f_N\) are the damped angular eigenphase points at their heights \(y_j>0\). Local analytic convergence of nonidentically-zero functions yields vague convergence of their zero divisors with multiplicity (Rouché on isolating circles, whose boundaries avoid the locally finite limiting zeros). Therefore every paired local limit has identical interior zero divisors. Radial concentration in §1 ensures that the expected count of damped labels outside \(|y_j-s|<\eta\) in any fixed angular interval of length \(L\) is \(L/(2\pi)\) times their label fraction, hence \(o(1)\), even for canceled real-axis zeros. Choose fixed \(\eta<s/2\). The remaining zeros lie in an interior compact height strip on every compact angular interval; a continuous compact height cutoff equal to one on the narrower strip transfers their angular weak law to the same zero divisor of \(f_0\). All discarded local counts vanish in probability. Thus at the SAME origin the distance of original and damped angular point measures in the vague topology tends to zero in probability, as claimed. This conclusion requires no unit-intensity premise for their common weak limits.

For finite lists of interior offsets, any product of values of \(f_N\) and their conjugates with equal numbers of each has paired subsequential difference zero, because \(\kappa\) cancels. Its magnitude is bounded, so the difference tends to zero in \(L^1\). For any finite list of fixed strengths one can apply joint Montel compactness and the same argument with a possibly distinct gauge for each; balanced products at every strength transfer. Finally take real offsets by first shifting all arguments to height \(h>0\); (4), stationarity and bounded-product telescopes give a uniform error at most a constant times \(\sqrt h\). Let \(N\to\infty\) then \(h\downarrow0\). This gives the full bounded phase-increment hierarchy under (1). It does not silently identify the absolute gauges across different strengths.

## 3. Stronger absolute total angle matching under the mild rate

Choose a single unitary Schur basis \(v_j\) of \(K\), in which all \(K^m\) and \(K^{-m}\) are upper triangular for positive integer \(m\). Define the normal unitary \(V=\sum_j e^{i\arg\lambda_j(K)}v_jv_j^*\). We show
\[
 \sum_{m\ge1}m^{-2}\|U^m-V^m\|_{HS}^2\to0
 \quad\text{if}\quad \epsilon_N\log(N/r)\to0.
\tag{5}
\]

First, for \(m\le r\), the inverse product has the analogous estimate
\[
 \|K^{-m}-\rho^{-m}U^{-m}\|_{2,N}
       \le C_s[(m/N)\epsilon_N+T/r].
\tag{6}
\]
Indeed \(K^{-1}=U^{-1}D^{-1}\), \(D^{-1}=I+(s/r)C+O_{op}(r^{-2})\). The reversed/origin-shifted \(T\)-average of conjugates of \(C\) is unitarily conjugate to the one in (1). Both block telescopes now use inverse operator norm at most \(\exp(sm/r)\le e^s\) for the combined duration; the scalar comparison powers add only an \(s\)-dependent constant. Complete-block first-order expansion and the same incomplete interval estimate give (6). For \(m<T\), directly telescope \(K^{\pm m}\) against \(U^{\pm m}\): \(\|D^{\pm1}-I\|_{HS}\le C_s/\sqrt r\) by \(\operatorname{Tr}C^2\le r\), and all inverse powers in this range cost at most \(e^s\) (eventually \(T<r\)). Also \(\sqrt N|1-\rho^{\pm m}|\le C_s m/\sqrt N\). Hence both exact forward and inverse scalar comparison errors in unnormalized HS are at most \(C_s m/\sqrt r\) for \(m<T\).

Write \(\Lambda_m=\operatorname{diag}(\lambda_j^m)\) in the Schur basis. The lower-triangular and diagonal parts of \(\rho^m U^m-\Lambda_m\) are bounded in HS by \(\|K^m-\rho^m U^m\|_{HS}\). Its strictly upper part is \(\rho^m\) times the norm of the strictly lower part of \(U^{-m}\), hence bounded by \(\rho^{2m}\|K^{-m}-\rho^{-m}U^{-m}\|_{HS}\) using triangularity of \(K^{-m}\). For each basis column,
\[
 |\rho^m-|\lambda_j|^m|\le\|\rho^m U^m v_j-\lambda_j^m v_j\|.
\]
Consequently phase rounding gives
\[
 \rho^m\|U^m-V^m\|_{HS}\le 2\|\rho^m U^m-\Lambda_m\|_{HS}.
\tag{7}
\]
Combining (2), (6), and (7) for \(m\le r\) proves
\[
 \|U^m-V^m\|_{HS}^2
 \le \begin{cases}
  C_s m^2/r,&m<T,\\
  C_s N[(m/N)\epsilon_N+T/r]^2,&T\le m\le r.
 \end{cases}\tag{8}
\]

For larger clocks \(r<m\le MN\) with \(M>1\) fixed, use ONLY the forward estimate (2), not an exponentially growing inverse. The strict Schur off-diagonal energy of \(K^m\) satisfies
\[
 \|K^m-\Lambda_m\|_{HS}^2=\|K^m\|_{HS}^2-\sum_j|\lambda_j|^{2m}
   \le \|K^m\|_{HS}^2-N\rho^{2m}
   \le 2N\|K^m-\rho^m U^m\|_{2,N}.
\]
The first bound uses determinant AM--GM (exact choice \(\rho\)); the second uses contraction bounds. Thus (2), the triangle inequality and (7), with \(\rho^{-m}\le C_{s,M}\), give
\[
 \|U^m-V^m\|_{HS}^2\le C_{s,M}(m\epsilon_N+NT/r).\tag{9}
\]
No derivative of eigenvectors or physical spectral gap is used.

Sum (8)–(9) with weights \(m^{-2}\). For \(m<T\) the contribution is \(O_s(T/r)\). For \(T\le m\le r\) it is \(O_s(\epsilon_N^2 r/N+NT/r^2)\). For \(r<m\le MN\) it is \(O_{s,M}(\epsilon_N[1+\log(MN/r)]+NT/r^2)\), tending to zero by the mild rate. For \(m>MN\) use the trivial bound \(4N\) per squared norm, giving \(O(1/M)\). First \(N\to\infty\) at fixed \(M\), then \(M\to\infty\), proves (5).

Let \(\{u_i\}\) be any orthonormal eigenbasis of \(U\), \(Uu_i=e^{i\theta_i}u_i\), and \(\phi_j=\arg\lambda_j\). The overlap matrix \(P_{ij}=|\langle u_i,v_j\rangle|^2\) is bistochastic. Exactly,
\[
 \|U^m-V^m\|_{HS}^2=\sum_{i,j}P_{ij}|e^{im\theta_i}-e^{im\phi_j}|^2.
\]
For shortest angular distance \(\delta_{ij}\in[0,\pi]\), the elementary Fourier series gives
\(\sum_{m\ge1}m^{-2}|e^{im\theta_i}-e^{im\phi_j}|^2=\pi\delta_{ij}-\delta_{ij}^2/2\ge(\pi/2)\delta_{ij}\).
Use (5) and nonnegative summation to get \(\sum P_{ij}\delta_{ij}=o(1)\). A finite Birkhoff decomposition chooses a permutation \(\pi\) with total shortest angular displacement no larger than this value. From §1,
\[
 \boxed{\quad \sum_j|\lambda_j(K)-e^{-s/N}e^{i\theta_{\pi(j)}}|
 \le \sum_j\delta_{\pi(j),j}+N^{-1}\sum_j|y_j-s|=o(1).\quad}\tag{10}
\]
Both totals are genuinely unnormalized in (10). This is stronger than the bounded truncated common-origin local matching.

## 4. Absolute normalized Blaschke \(H^2\) transfer

By §1 all zeros of \(F\) have moduli at least \(1/2\) eventually; the same holds for the original inner \(F_0\). By (10), matched conjugate zeros have total displacement \(o(1)\). Apply the prior elementary matched-zero \(H^2\)-stability theorem 4cfec81f (with earlier equivalent weak-Hilbert method 7db80233 credited therein), which gives squared boundary \(H^2\) distance bounded by a constant times the total displacement for normalized positive-at-zero factors. Boundary-zero cancellation in (3) causes no problem: include its factor as the constant 1 and approximate each such zero radially from inside, for each fixed finite \(N\), then pass to the limit by elementary bounded \(H^2\) convergence of a single normalized factor. This adds arbitrarily small total matched displacement and preserves the estimate. Thus
\[
 \|F-F_0\|_{H^2}\to0.\tag{11}
\]
Since both constant coefficients were positive real, these are the actual absolute gauges, not phase-balanced quotients. In particular every fixed finite list of widths, shifts, and signed integer products of the corresponding unit-boundary scalar phases (unbalanced across widths allowed) has the same common-origin bounded limiting expectation; use product telescopes and (11) in \(L^1\). For the actual native hard and soft slow apertures the milder rate \(\epsilon_N\log(1/a)\to0\) follows directly from the coarse bump comparison: its relative HS error is \(O(R^{1/2})\) and the classical log-time averaging error is \(O((\log N)^{-1/2}R^{-C})\), with \(R=(\log N)^{-o(1)}\); the thin threshold errors are arbitrarily inverse-polylog, \(NT/r^2=T/(Na^2)\) negligible. Each factor survives multiplication by \(\log(1/a)\).

The elementary inner theory, Montel/Rouché, Schur and Birkhoff tools used above are classical. The new ingredient is the strong weighted Schur-power angle matching (5), which converts the actual relative QE damping law into a total spectral displacement estimate without local eigenbasis Gram conditioning. It transfers bounded tests of the exact native operator to its temporal aperture representation but does not establish their Sine₂ reference values.
