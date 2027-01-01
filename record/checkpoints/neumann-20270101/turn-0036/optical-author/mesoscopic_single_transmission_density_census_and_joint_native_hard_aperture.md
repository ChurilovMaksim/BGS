# One genuine transmission measures lost closed density; complete open matrices on a widened native mesoscopic corridor

Let U_N be deterministic unitary with multiplicities allowed, theta one uniform independent common angle in radians, d>=2 fixed, E a Haar orthonormal d-frame or a TRACE2011 closed-pulse fixed-degree superpolynomial design frame independent of the observation angle. The pulse is only the physical preparation of the measuring frame; the closed operator is not heated or perturbed by this measurement. Take any Y=Y_N tending to infinity with h=Y/N tending to zero. Write, for Im z>0,
\[
 q_z=e^{i\theta+ihz},\quad f_z(t)=(1-q_z e^{-it})^{-1},\quad
 g_z=\operatorname{tr}_N(I-q_z U_N^*)^{-1},\quad w_z=1-1/g_z,
 \qquad G_z=E^*(I-q_zU_N^*)^{-1}E,\quad S_z=I-G_z^{-1}.
\]
All statements of convergence of analytic fields below use the locally uniform topology.

**One bounded optical census.** With one frozen prepared frame form its actual angular average
\[
 R_N(E)=\mathbb E_\theta \Psi(2Y|(S_i)_{12}|^2),\qquad
 \Psi(v)=\tfrac12-4e^{-v}+\tfrac92 e^{-2v}.
\]
There is no physical target phase or readout of a diagonal component. For every deterministic input,
\[
 R_N(E)= \mathbb E_\theta P(L(w_i))+o_{L^2(E)}(1),\quad
 L(w)=|1-w|^2(1-|w|^2),\quad
 P(s)=\frac{(s-1)^2}{(1+s)(1+2s)}.                                      \tag{1}
\]
Although the instantaneous observable is signed, its limiting mean is nonnegative. It vanishes in probability **if and only if** the true unweighted closed field g tends to 1 in probability locally uniformly at this schedule. More quantitatively, with B_N the nonnegative deterministic leading term in (1),
\[
             \mathbb E_\theta |w_i|^4\le 8\sqrt{45B_N}+540 B_N .             \tag{2}
\]
For the actual closed arrays admitting the canonical tagged cold limits of 8ebf2209 and 642bd09c (in particular the original fixed-strength tower), vanishing on *every* such joint divergent mesoscopic schedule is equivalent to unit component density and zero escaped unweighted Hilbert tag on every original cold limit. It does not impose or imply Sine even for simple spectra. The literal fixed-strength trace prefix already proves vanishing if h log N tends to infinity by 33d17a39. We do not have it on every physical joint schedule at that fixed strength.

**Complete matrix, not just transmission.** The tight finite limits of the full scaled fields \(\sqrt{Y}S\) are exactly of the form
\[
                     \mathcal X(z)+D(z)I_d,                                  \tag{3}
\]
where D ranges over the corresponding tight subsequential limits of the genuine unweighted bias \(D_N(z)=\sqrt{Y}(g_z-1)\). Tightness of one of these two field families along a sequence is equivalent to tightness of the other. The entries of the matrix \(\mathcal X\) are independent proper centered Hardy Gaussian analytic fields with covariance \(i/(z-\bar v)\); this full matrix is independent of D. The law of D is determined by the law of even one diagonal entry of (3) by Gaussian characteristic-function division on all finite endpoint lists. In particular full convergence to the centered reference is equivalent to \(D_N\to0\) in probability locally uniformly. This square-root condition is stronger than vanishing in (1). When it holds, the actual interior eigenvalues of the rank-d hard compression in this mesoscopic chart converge to the weighted Bergman process (hyperbolic area intensity \(d/[4\pi (\Im z)^2]\) against ordinary planar area). This is weak point-process convergence; no unbounded prelimit count moments are inferred.

**Genuine widened physical application.** For the true 41-tower \(U_N(\tau_N)\), put \(\alpha=|\tau_N|N^{3/2}\), and adopt value zero for \(b\log(1+Y/b)\) at b=0. The whole uncentered centered-reference conclusion above, including the actual hard compression poles, holds whenever
\[
   \alpha^2\sqrt{\log(2N)}=o(\sqrt Y),\qquad
   \alpha^2\log(1+Y/\alpha^2)=o(\sqrt Y).                                    \tag{4}
\]
Consequently *every joint* \(1\ll Y\ll N\) works if \(\alpha=O((\log(2N))^{-1/4})\); at \(Y=N^\beta,\ 0<\beta<1\), every \(\alpha=N^\gamma,\ 0<\gamma<\beta/4\) works as well. This latter regime is not a statement of an arithmetic microscopic closed law. In the narrower genuine nonzero corridor of TRACE2278 whose microscopic limit is known to have repeated arithmetic teeth, all these diverging-scale complete experiments have exactly this same joint open reference. Even a perfectly simple regular unit clock passes them. There is no nonzero fixed-strength or microscopic BGS conclusion from (4). The iterated one-port limit in 8bd70a54, and the actual fixed-strength off-diagonal/discriminant law under h log N tending to infinity in 33d17a39, are prior distinct statements.

## 1. Conditional analytic fields even without an a priori density or rank-count bound

Write mu for the true empirical angular probability measure. The exact product identities are
\[
 \int f_z\bar f_v\,d\mu=\frac{g_z+\bar g_v-1}{1-q_z\bar q_v},\qquad
 \int f_z f_v\,d\mu=\frac{q_z g_z-q_v g_v}{q_z-q_v}.                         \tag{5}
\]
The coincident second expression is the removable derivative. Normalize the centered matrix \(X_N=\sqrt Y(G_z-g_z I)\). For a Haar frame write \(E=N^{-1/2}ZT^{-1/2},\ T=Z^*Z/N\), with independent standard circular Gaussian row vectors. Before multiplying on each side by \(T^{-1/2}\), this is exactly the sum of independent centered row matrices with coefficients \(\sqrt{h/N}(f_z(t_j)-g_z)\). Their maximum is O_K(1/sqrt Y). On any sequence of deterministic centers where g converges locally uniformly to g_*, (5) gives the limits of the balanced and unbalanced coefficient sums
\[
 K_*(z,v)=\frac{i(g_*(z)+\overline{g_*(v)}-1)}{z-\bar v},\qquad
 P_*(z,v)=\frac{g_*(z)-g_*(v)}{i(z-v)}.                                      \tag{6}
\]
The subtracted h times products of g tend to zero; locally uniform convergence also gives the removable derivative by Cauchy. Conditional Lindeberg follows from bounded squared coefficient sums and vanishing maximum. Balanced row covariance between (a,b) and (c,d) is \(\delta_{ac}\delta_{bd}\); unbalanced is \(\delta_{ad}\delta_{bc}\). Consequently X_N at these centers tends to the Gaussian matrix field with covariance tensors (6) times those respective symbols. Every fixed moment converges (expand centered row moments, with the largest coefficient removing higher index blocks); raw moment bounds and Gram correction for fixed d use the same subgaussian Gram proof as 33d17a39 §1. The original matrix entries of X_N in the physical E are balanced polynomials of fixed degree: at fixed endpoints their coefficient sums grow at most polynomially since h inverse is at most N and g bounded by the deterministic resolvent norm. The design transfers every fixed moment. Gaussian determinacy, and local second moment submean bounds over a larger compact, give the same conditional analytic-field convergence for the true physical frame. All these arguments apply to two or more windows in the same frame.

For a uniform origin g is locally tight for every array: \(H=2g-1\) has positive real part, center value one in the disk, and \(\mathbb E_\theta\Re[H/(s+H)]=1/(1+s)\) by harmonic mean. On |H|>=s the integrand is at least 1/4. This yields tightness at i, then compact normality by the half-plane Schwarz--Pick inequality. Along any joint convergent subsequence of g, conditional convergence (6) holds with the sample-dependent g_*; for bounded continuous finite-dimensional tests this follows by realizing the convergent center fields on one common probability space and applying the deterministic-center argument. The same proof allows any bounded observables of the centers, even varying with N, by taking a joint convergent subsequence with those observables. The estimate \(\mathbb E_{\theta,E}\|X_N(z)\|^2\le C_{d,K}\) holds even before such extraction: the Haar variance formula bounds this by a constant times \(h\mathbb E_\theta\int|f_z|^2d\mu=h/(1-e^{-2h\Im z})\), and the physical second-moment design error is negligible. Integrating on larger compacts gives unconditional local tightness of X_N.

In particular on approaching any such g_* (with Re g_*>=1/2), invert G to get \(\sqrt Y[S_z-(1-g_z^{-1})I]=g_z^{-2}X_N(z)+o_p(1)\) locally. The scalar term is absent in (S_z)_{12}. At z=i its conditional limit is proper circular Gaussian, including the permitted degenerate zero; its variance is \((2\Re g_*(i)-1)/(2|g_*(i)|^4)=L(w_*(i))/2\). Hence T in (1) is conditionally exponential of mean L, with T=0 at L=0. Integration against the exponential law gives exactly \(\mathbb E\Psi(T)=P(L)\). For the single-frame second moment use independent uniform origins theta,phi in the same E. Their scaled angular separation tends to infinity in probability. On joint compact center subsequences both raw cross-products times h in (5) tend to zero by the separated denominators (including the same-side denominator), so the two conditional Gaussian noises are independent. The independent origins in a deterministic array make their two unweighted center fields independent at each N. Thus first and second moments of the bounded angular difference between the one-frame average and its deterministic prediction in (1) tend respectively to zero and zero. More explicitly, on every subsequence where g has a limit, the single-angle expectation tends to its predicted mean, and the two-angle expectation tends to the square of that mean. This gives (1) along the whole sequence and justifies self-averaging in probability, not a gratuitous almost-sure rate.

## 2. Positive rigidity, and the distinction between unscaled and central-limit-scale bias

At each finite dimension \(|w|\le1\) and \(\mathbb E_\theta w=0\) exactly: w is a disk Schur function with w(0)=0 in its q variable. Set r=|w|. The exact identity
\[
                 1-L=2(1-r^2)\Re w+r^4
\]
implies (2) as follows. On L>=1/2 one has \(1-r^2=L/|1-w|^2\ge1/8\); divide by it and use the exact zero angular mean of Re w. Adding the bad event gives \(\mathbb E r^4\le 8\mathbb E|1-L|+3\Pr(L<1/2)\). Since \(0\le L\le4\) and \(\mathbb E(L-1)^2\le45B_N\), (2) follows. Conversely \(w_i\to0\) in probability implies \(B_N\to0\) by boundedness. At every real horizontal offset on the same height the law is identical by rotation. Thus bounded analytic normality and countably many horizontal offsets force every subsequential w limit to vanish identically, equivalently g tends to 1 locally uniformly in probability.

For the all-schedule criterion, put \(a_N(y)=\mathbb E_\theta|1-1/g_N(e^{i\theta-y/N})|^2\), using the unscaled disk argument here. This is nonincreasing in y by the nonnegative Taylor-coefficient square formula, bounded by one. On every convergent joint canonical tagged microscopic subsequence, for fixed y it tends to the expected squared Cayley transform of the original unweighted field at height y. By 642bd09c §1 (with unit marks), as y tends to infinity this tends to the mean squared modulus of
\[
              \frac{\Lambda+iG_0/\pi-1}{\Lambda+iG_0/\pi+1}. 
\]
Here Lambda is the component density in unit-spacing coordinates and G_0 the escaped unweighted tag in that source's sign convention; vacuum may carry a real tag. Joint compactness of the canonical fields and finiteness of the tag are the established 8ebf2209 inputs. Thus each cold limit has Lambda=1 and G_0=0 iff \(a_N(Y_N)\to0\) for every divergent sublinear Y_N: if a bad joint schedule exists, extract its cold limit and compare to each fixed y by monotonicity. Conversely a bad cold limit gives a divergent sublinear schedule with a_N bounded away from zero by slow diagonal selection along that subsequence. Extending a schedule arbitrarily off a subsequence changes neither implication. Together with (1)--(2) this gives the claimed physical two-port criterion. It is not a proof of native all-schedule vanishing.

For (3), if D_N is tight then g tends to 1 and (6) is the iid proper Hardy matrix. The conditional version makes it independent of every limiting D. Inversion gives \(\sqrt Y S=D_N I+X_N+o_p(1)\). Conversely tightness of \(\sqrt Y S\) gives \(\sqrt Y(G-I)=\sqrt Y S(I-S)^{-1}=O_p(1)\) on compacts; subtract the universally tight X_N to obtain tight D_N. Distinct limiting laws of D cannot be identified through the same law of a single diagonal entry: its finite-dimensional characteristic function is that of D times that of the fixed independent Gaussian, which never vanishes. This proves the equivalence in the first section. If several windows either separate in angle relative to the larger h, or have scale ratios tending to zero at the same origin, their normalized Gaussian innovations are independent: multiply (5) by the geometric mean of the two h's. In the widely differing-scale case the mixed prefactor ratio is O(sqrt(h_small/h_large)) for endpoints on compacts; in the comparable far-angle case it tends to zero by separation. The statement concerns the innovations; unweighted biases in distinct windows are not independently postulated.

For the hard roots let C be the compression of U to E-perpendicular, omitting dummy zeros. A block Schur complement and then the unitary inverse give \(\det S(q)=q^d\det(U^*)\det(C-qI)/\det(I-qC^*)\). The denominator is nonzero for |q|<1. The deterministic factor at q=0 lies outside each moving chart. At zero bias, local uniform convergence of the determinant gives the actual interior roots by Rouché, since the limiting determinant is not identically zero almost surely. Via the Cayley map the reference iid Hardy matrix is a scalar nonvanishing analytic multiple of the iid Ginibre matrix power series. M. Krishnapur, *From random matrices to random analytic functions*, Ann. Probab. 37 (2009), Theorem 4, https://doi.org/10.1214/08-AOP404, https://arxiv.org/abs/0711.1378, identifies its singular points: in disk coordinates the kernel is \((1-u\bar v)^{-(d+1)}\) relative to \(d(1-|u|^2)^{d-1}dA/\pi\); pullback gives the above limiting intensity. No unit-circle dark roots are counted. The same two-origin argument as for (1) gives convergence in probability of one-frame angular empirical laws against bounded a.s.-continuous tests in the centered case; it is not an assertion of rate-uniform convergence for all possible Y at once.

## 3. Actual all-layer estimate and logarithmic, rather than linear, angular transport

On the exact bare 41 ladder with D=41/5 let \(T=N/D\). The spectrum is the singleton plus eight copies of each rotated regular polygon of size \(T/41^k,\ 0\le k<n\), all retained together. Such a polygon contributes to centered g a circle geometric sum of fraction \(\rho_k=8/(D41^k)\): \(\rho_k v_k/(1-v_k)\) with uniform phase of \(v_k\) and modulus \(\exp[-yY/(D41^k)]\), y=Im z. The singleton has fraction 1/N and modulus exp(-yY/N). Orthogonality *within* each layer and Minkowski, not independence of layers, give
\[
 \|\sqrt Y(g^0_z-1)\|_{L^2(\theta)}
 \le \frac8{\sqrt Y}\sum_{k<n}\frac{t_k}{\sqrt{e^{2yt_k}-1}}
         +\frac1N\sqrt{\frac Y{e^{2yY/N}-1}}
 \le C_y(Y^{-1/2}+N^{-1/2}),\qquad t_k=Y/(D41^k).                         \tag{7}
\]
The geometric list at t<=1 sums its sqrt(t) envelope, at t>1 its exponential envelope; constants are uniform on compact y intervals. The submean inequality gives the same order in compact-supremum L². A uniform simple unit N-clock has instead only one full layer and \(g^0_z-1=v/(1-v),\ |v|=e^{-yY}\), so it too passes every schedule but is not microscopic Sine.

For any coupling of source and target eigenlabels with turn distance x<=1/2, angular integration of the true unweighted resolvent gives
\[
       \mathbb E_\theta|g_z-g_z^0|\le C_K\,\mathbb E\log(1+Nx/Y).              \tag{8}
\]
Indeed if the angular displacement u=2 pi x is <=h, angular L¹ of the derivative of the individual f is O_K(1/h), giving O(u/h). For u>h integrate the sum of the two separate absolute resolvents on the union of the two arcs of radius 2u about their singular directions. Their full integral there is O_K(log(1+u/h)) by the inverse (h+angular-distance) envelope. On its complement the exact product difference is bounded by O_K(u)/distance squared, costing O_K(1). The common origin includes the real part of z; constants are uniform on any compact in the upper half-plane. This log cost is not the linear uncapped Wasserstein estimate.

The chronological finite native inequalities TRACE2278 (3)--(4) hold in one common eigenbasis transport coupling, with constants dependent only on the fixed prime. Their tail integration *before* extracting (5) gives for s>=1
\[
 \Pr(Nx>s)\le C\min(1,A^2/s+Z^2/s^2),\qquad
 A\le C\alpha,\quad Z\le C\alpha^2\sqrt{\log(2N)} .
\]
The mixed term is absorbed by geometric mean. The published estimate up to s=cN extends to the end of the compact distance range by monotonicity and adjusted constants. Integrate with density 1/(Y+s). For A²<=Y and Y>=1 this yields
\[
 \sqrt Y\,\mathbb E\log(1+Nx/Y)
 \le C\big[1+Z+A^2\log(1+Y/A^2)\big]/\sqrt Y .                            \tag{9}
\]
For the A² tail split at A²: the integral is at most \(\log(1+A^2/Y)+(A^2/Y)\log(1+Y/A^2)\); since A²<=Y the former is absorbed by the latter. The Z² tail is bounded by \(Y^{-1}\int_0^\infty\min(1,Z^2/s^2)ds=2Z/Y\); add the interval below 1. Condition (4) ensures eventually A²<=Y and makes the right side vanish. Equations (7)--(9), analytic submean on slightly larger compacts and (3) prove the claimed true joint-scale application. Multiple prescribed separated scales satisfying (4) have the joint independent Gaussian reference and independent hard-root laws. This comparison neither changes the physical U nor asserts that its unweighted microscopic labels are simple in the widened regime. In particular all these positive mesoscopic conclusions still leave the original literal cold Sine and signed pair questions open.
