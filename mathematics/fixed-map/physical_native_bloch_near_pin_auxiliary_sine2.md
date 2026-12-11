# Compatible Sine₂ in shrinking boundary neighborhoods, including neighborhoods of a recurrent exceptional pin

**BGS-TRACE-535 (scoped).**

Use the [auxiliary, changing-kick ensemble](physical_native_bloch_auxiliary_sine2_polynomial_clocks.md) at \(t_N=N^{-3}\), so \(\beta_N=N^{-2}\). At any clocks \(m_N\ge N^{20}\), its conclusions remain valid if the compatible twist is drawn **only from an arbitrary axis-parallel rectangle** whose two side lengths are at least \(w_N\), where
\[
                            \frac{N w_N}{\log(2N)}\to\infty .                             \tag{1}
\]
All assertions are uniform in the center. In particular a density-one fraction *inside the rectangle* have individual conditional Sine₂ laws under a uniform spectral origin, in the weak-metric sense in (4) of the parent theorem. The rectangle may be centered at zero, but this does not assert anything about the zero twist itself.

There is a complementary **same-clock, arbitrary-nearness example**. For every prescribed sequence \(0<w_N\le1\), however rapidly it tends to zero, one can choose genuine clocks \(m_N\) such that at that same \(t_N\) and those clocks a density-one fraction inside the \(w_N\)-square centered at the zero twist have Sine₂, yet the pinned return has local law tending to the **empty** point process. The clocks can be taken between the explicit stride in (8) below and that stride times \(N^{3N}\). For tiny prescribed windows no polynomial upper time bound is asserted. This is a distinction between the pin and our particular late-return ensemble, not a result at fixed literal coupling or at Heisenberg times.

## Why a noncommuting insertion requires a genuine power estimate

In the notation of the [native degree-uniform tensor theorem](physical_native_bloch_tensor_quantitative_mixing.md), let \(A=L_\beta'\) restrict the true weighted transfer to the complement of the constant Haar-invariant vectors. Assume \(s|\beta|\le10^{-12}\), \(\beta\ne0\), and let \(\kappa=(C_*sN^6)^{-2}\le1\) be the [uniform raw-score square coercivity](physical_bloch_polynomial_lie_coercivity.md) on that complement: \(a^2=\|Kg\|_2^2\ge\kappa\|g\|^2\) for constants \(g\). The universal \(C_*\ge1\) includes the lower bound on the four native coefficients. Set \(\delta=c_*\beta^2\kappa\), with a fixed positive \(c_*\le1/1000\) small enough that the already-proved spectral radius bound is \(<1-2\delta\). Then on \(|z|=1-\delta\) one has
\[
               \|(z-A)^{-1}\|\le C/\delta,\qquad
               \|A^m\|\le (C/\delta)e^{-m\delta}.                                    \tag{2}
\]
The second conclusion follows by the Cauchy power formula once the first is established. A spectral-radius bound alone, though sufficient for the unweighted trace norm argument in the parent theorem, would not give (2) uniformly for a nonnormal family.

Here are details of the forced Schur calculation supplying the first bound. Retain the same \(P,Q,D\), where \(P\) projects to all allowed base-constant vectors, and write the two components of a right hand side \((z-A)(f+h)\) as \(e+q\), \(f=Pf, h=Qh\). The \(Q\)-equation gives \(h=R_\beta(q+Q A P f)\), with \(\|R_\beta\|\le50\) on this circle. Let \(g=Df\). The resulting \(P\)-equation is
\[
                    z f=g+\Delta_0(g)+d,\qquad d=e+P A Q R_\beta q ,                   \tag{3}
\]
where \(\Delta_0\) is the same unforced Schur correction as in the tensor theorem. In particular its two endpoint score estimates (3) there remain true independently of \(d\); \(P A Q,Q A P\) have norms \(\le2 G|\beta|\) with \(G=8s\).

Normalize \(\|f\|=1\), so \(\|g\|=1\), and suppose \(\|d\|<.001\beta^2a^2\). Since \(a\le G\), then \(\|zf-g\|\le1001G\beta^2 a\). Also \(\|Dg-\zeta g\|\le2\|zf-g\|\) at \(\zeta=z/|z|\) because \(D f=g\). Thus the native doublet alignment proof is unchanged except for replacing \(80\) by \(81\) in the upper bound \(h\le81s^2\beta^2a\) for its error. The aligned orbit-square still gives \(-\operatorname{Re}\langle g,S(\zeta)g\rangle\ge a^2/10\). Consequently (3) and the relative scalar bounds in the parent theorem yield
\[
 (|z|^2-1)\le -\tfrac15\beta^2 a^2+
     \big(30000\delta+2\cdot10^5 G|\beta|+.002+1001^2G^2\beta^2\big)\beta^2a^2
         \le-\tfrac1{10}\beta^2a^2 .                                                   \tag{4}
\]
This contradicts \(1-|z|^2\le2\delta\le.002\beta^2\kappa\). Hence the finite \(P\)-Schur matrix has smallest singular value at least \(.001\beta^2\kappa\); this reasoning uses a forced equation, not just absence of an eigenvector. The square finite matrix is invertible. Applying its inverse to (3) and using \(\|d\|\le(1+100 G|\beta|)\|(e,q)\|\), then the bounded \(Q\)-resolvent for \(h\), gives \(\|f+h\|\le C\delta^{-1}\|(e,q)\|\). This proves (2). The bound is required only on the chosen circle; all constants displayed as universal are independent of \(N,s,\beta\).

## Weighted positive averages and sharp conditional boxes

Let \(H_\ell\) multiply by \(e(N\ell\cdot x)\) on the true \(N\)-fold base cover. It respects equivariance, but generally does **not** commute with \(L_\beta\). Its weighted norm costs at most \(e^{C N\|\ell\|_\infty}\), by the change of Fourier weight in one shift. Let \(B\) be the commuting tensor-slot permutation for a balanced mixed trace product of degree \(s\). The trace of \(H_\ell B L_\beta^m\) is the exact compatible average of \(e(\ell\cdot\theta)\) times that product: in the [equivariant fixed-point trace formula](physical_native_bloch_higher_moment_floor.md) the start point simply contributes \(e(N\ell\cdot x)\) at \(Nx=\theta\), independent of the chosen lift. The constant invariant projector gives its Haar mixed trace multiplied by \(\mathbf1_{\ell=0}\). On the complementary space trace against this now **arbitrary** bounded insertion is controlled by (2) and the trace norm of one factor, \(\|A\|_1\le7100N^{2s-2}\). Thus the absolute error is at most
\[
           C\delta^{-1} N^{2s-2}\exp(CN\|\ell\|_\infty-(m-1)\delta).                  \tag{5}
\]
No operator-norm power bound is inferred from Lidskii or from an unweighted trace. At degree zero the average is ordinary grid counting instead: it is exact Haar on every available short frequency except zero, because its Fourier aliases are \((T^m-I)\mathbb Z^2\). For \(0\ne v\in\mathbb Z^2\), \(|v_1^2-v_2^2/2|\ge1/2\), and that form on \((T^m-I)v\) has modulus \((\lambda^m+\lambda^{-m}-2)|v_1^2-v_2^2/2|\); consequently every nonzero alias has norm \(\gg\lambda^{m/2}\).

At \(t_N=N^{-3}\), \(s\le B_0N\) with fixed \(B_0\), one has \(\delta\ge c_{B_0}N^{-18}\). Combining (5) with the tensor dimensions and summing the compactly supported microscopic Fourier expansions exactly as in the parent Sine₂ proof shows the following. If \(0\le h\le1\) is a twist polynomial of Fourier radius \(L\), its normalized compatible-weighted distinct-label factorial expectation for any fixed product of bandlimited Schwartz tests is its mean \(\int h\) times the corresponding Haar expectation, up to
\[
 O_{\mathbf f,k}\!\left(\mathrm{poly}(N,L)\exp[C N L + C_{\mathbf f,k} N\log(2N)-c_{\mathbf f,k} m_N/N^{18}]\right).     \tag{6}
\]
The polynomial prefactor includes \(O(L^2)\) base modes, \(\delta^{-1}\), zero-block powers and the fixed factorial-reduction terms; all test translations are harmless. For the zero-degree constant use the preceding no-alias criterion. For \(m_N\ge N^{20},\ L=o(N)\), (6) is smaller than every inverse polynomial, uniformly in the centers. Counting measure satisfies the analogous unweighted estimate.

To pass to sharp rectangles with side lengths \(\ge w_N\), take a positive powered-Fejér kernel as in the [near-grid window proof](physical_native_bloch_near_grid_energy.md). Its power \(S\), bandwidth \(L\) and trimming/enlargement scale \(\Delta=O(S/L)\) can be chosen so \(\Delta=o(w_N)\) and its outside-square mass \(O(e^{-4S})=o(w_N^2)\). Under (1), choose \(S=\lceil4\log(2N)\rceil\), \(r=Nw_N/\log(2N)\to\infty\), \(L=\lfloor N/\sqrt r\rfloor=o(N)\). The positive polynomial convolutions of each trimmed/enlarged rectangle have means \((1+o(1))|I|\) uniformly. Sandwich \(\mathbf1_I\) between these up to the kernel tail (and the factor \(1/(1-\mathrm{tail})\) for the upper convolution). Initially use nonnegative bandlimited microscopic tests: their factorial score is nonnegative, and its global expectation is uniformly bounded by the parent theorem. Hence the lower-tail correction costs \(o(|I|)\), not a bound by the largest individual raw trace. The uniform counting denominator is \((1+o(1))|I|\). This proves the *conditional* version of the bandlimited factorial comparison, also uniformly for independent translations of the microscopic tests.

For arbitrary signed real bandlimited Schwartz \(f\), there is a nonnegative bandlimited Schwartz envelope \(p\ge|f|\). Indeed choose one nonnegative bandlimited Schwartz \(\psi\ge1\) on a unit interval, and sum its integer translates with weights equal to the respective interval suprema of \(|f|\). These weights decrease faster than every power, so the sum stays Schwartz and bandlimited. Write \(f=(p+f)-p\), and handle imaginary parts separately. This extends the conditional bounds to signed test products. The translation-uniform positive unit-box majorants, Schwartz approximation, removal of diagonal repetitions on compacts and Bonferroni argument of the parent theorem now prove the conditional Sine₂ limit. Uniform tightness and ergodic extremality similarly give its density-one conclusion **within each prescribed box**.

## Arbitrarily close genuine returns with incompatible local laws

For general \(0<w_N\le1\), let
\[
 d_N=1+\log(2N)+|\log w_N|,\quad
 S=\lceil4 d_N\rceil,\quad L=\lceil N d_N/w_N\rceil,\quad
 Q_N=\left\lceil N^{21}(1+w_N^{-1})^2 d_N^2\right\rceil .                           \tag{8}
\]
Then \(\Delta=O(S/L)=o(w_N)\), and the smoothing tail is \(o(w_N^2)\). On **every** clock \(m_N\ge Q_N\), \(m_N/N^{18}\gg N L+N\log N+\log(2L)+|\log w_N|\) with ratio tending to infinity. Thus (6) is \(o(w_N^2)\) for each fixed test, and \(L\ll\lambda^{m_N/2}\) prevents counting aliases. The same proof gives the conditional density-one law on the centered square of side \(w_N\). Finally apply the [actual simultaneous pinned recurrence](physical_native_auxiliary_sine2_pinned_scope.md) with this stride \(Q_N\) and \(K=N^3\), obtaining \(Q_N\le m_N\le Q_N N^{3N}\). The middle matrix and the polygon of phases used in that pigeonhole argument are the true pinned \(U_N(t_N)^{Q_N}\), not a surrogate. Thus the same-clock pin is nearly scalar and its individual random-origin law tends to empty, while arbitrarily close compatible twists in that square are typically Sine₂. The instability here is in a joint long-clock limit. It does not contradict continuity at a fixed clock or imply a law at any given untwisted Heisenberg clock.

[Finite forced-resolvent and noncommuting-power controls](../../computations/verification/replay_native_fgr_twisted_resolvent.py); [weighted twisted-cover interface](../../computations/verification/replay_native_bloch_conditional_boxes.py). None is a simulation of the asymptotic point process.
