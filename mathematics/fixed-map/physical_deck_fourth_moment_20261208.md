# A power saving at four neutral clocks for the literal fixed kick

Let \(T_{u,v}=\operatorname{tr}_N(W_u^*K_N W_vK_N^*)\) be the actual Weyl matrix of the nonlinear kick \(K_N\), at the original fixed \(\tau=10^{-80}\). For all odd \(N\) there is a constant \(\eta_\tau>0\) such that
\[
  \sum_{(u,v)\ne(0,0)} |T_{u,v}|^4=O_\tau(N^{1-\eta_\tau}).
\]
Consequently the neutral translation experiment on any \(s\ge4\) specified clocks has ordinary squared-trace expectation \(1+O_\tau(N^{1-\eta_\tau})\), uniformly in the placement and physical time gaps. This is \(o(N)\) at the pair-law scale, not a claim that the expectation tends to one. The translations are averaged subject to zero total translation; the unmarked experiment has no such average and its pair law remains open.

## A projected Hessian with an integrable density

Use angular coordinates \((\theta,P)=(2\pi q,2\pi p-\alpha)\), the [physical generating action](physical_full_deck_weyl_matrix_20261208.md) \(f=\Phi/\tau\) with \(\|f-g\|_{.17}<10^{-59}\), and \(b_j=100B^{(j)}/7^j\), where \(g=V/100+B\cos P\) and \(100B=(1+\cos7\theta)(1-\cos\theta)\), as in the [four-derivative proof](physical_deck_order_four_sparse_star_20261208.md). The projection \(F=(f_{PP},f_{\theta P})\) of the physical Hessian has scaled Jacobian \(J=(10^4/49)\det DF\); for \(g\) the scaled Jacobian is
\[
 J_0=b_1^2\cos^2P+b_0b_2\sin^2P .
\]
An [exact integer interval replay](../../computations/verification/physical_deck_fourth_jacobian_replay.cjs) verifies that each angle \(\theta\) meets one of two conditions:
\[
 \max(|b_1^2|,|b_0b_2|)>10^{-10},
 \qquad \text{or}\qquad (b_1^2)''>10^{-6}\text{ and }(b_0b_2)''>10^{-6}.
\]
Indeed, for \(J_0=A\cos^2P+C\sin^2P\), the \(P\)-derivatives of orders one and two capture both quadratures of \(A-C\). In the first branch at least one of \(|J_0|,|J_{0,P}|,|J_{0,PP}|\) exceeds \(10^{-11}\); in the second branch \(J_{0,\theta\theta}>10^{-6}\). The angular two-jet of \(J-J_0\) has norm less than \(10^{-40}\) by the fixed strip Cauchy estimate on derivatives of \(f-g\) through order five and the finite support of \(g\). A finite fixed box cover and first/second derivative sliced sublevel inequalities give \({\rm area}\{|J|\le z}\ll_\tau z^{1/2}\). In particular \(|J|^{-2/5}\) is integrable.

The regular fibres of \(F\) have uniformly bounded cardinality, by restricted-analytic uniform finiteness on finitely many compact charts. Sard's theorem and the sublevel bound remove the critical values and critical domain. The area formula gives a pushforward Haar density \(\rho\in L^{7/5}\): bound the \(p\)-th power of the sum of inverse Jacobians on each regular fibre by the sum of their \(p\)-th powers times the multiplicity to the power \(p-1\). On changing variables back, \(p-1=2/5\). Young's inequality gives \(\rho*\widetilde\rho\in L^{7/3}\). Testing on a two-dimensional ball proves
\[
  \operatorname{meas}\{(x,x'):\ |F(x')-F(x)|\le z\}\ll_\tau z^{8/7}. \tag{1}
\]
This estimate concerns two independent torus points; it is not asserted on every fixed-shift slice separately.

## Weyl reindexing and the small-joint-Hessian layers

The full deck bijectively reindexes by the shift \(h=(-a_1,b_2)/N\) and carrier \(
u=(b_2-b_1,a_2-a_1)\). First apply Poisson summation to the **unsplit smooth** physical graph. As in the all-deck proof, noncentral aliases contribute \(O_A(N^{-A})\) per entry and the WKB column residual costs \(O_\tau(N^{-1})\) per entry. Up to these errors and unit phases, the relevant coefficients are therefore those of \(a_h(x)e^{iN\tau(f(x+h)-f(x))}\) at \(
u\), with uniformly smooth \(a_h\). The fourth power of the errors over every entry sums to \(O(1)\). In the estimates below we may sum over all continuous Fourier carriers. The zero shift gives \(O(1)\) by Parseval and the Fourier supremum bound.

For \(h\ne0\) put \(d=|h|_\infty\) using a shortest lift. On a dyadic shell \(d\asymp H\) set \(r=NH\) and \(\psi_h=(f(x+h)-f(x))/d\). Use hard cutoffs in the **continuous** oscillatory integral, after the alias removal. Partition by Hessian size \(\delta\) from a fixed maximum down to \(\delta_*\asymp r^{-1/2}\). On each higher dyad partition further by a direction in \(\{(1,0),(0,1),(1,1)\}\) whose directional Hessian exceeds \(c\,\delta\) in absolute value. The number of slice intervals is uniformly finite: in the charts \(h=d\,\omega\), \(\psi_h\) extends real analytically to \(d=0\) by integrating a directional derivative. Restricted-analytic cell decomposition applies to the finitely many compact families of level inequalities and their affine directional slices. See [van den Dries and Miller](https://doi.org/10.1215/S0012-7094-96-08416-1). The second-derivative van der Corput estimate gives a coefficient bound \(O_\tau((r\,\delta)^{-1/2})\); the bottom layer gives \(O_\tau(r^{-1/4})\) by the uniform [four-derivative test](physical_deck_order_four_sparse_star_20261208.md) on fixed patches. Both bounds also hold with an extra smooth monotone cutoff in \(|D|\), where \(D(x,h)=\det(D^2 f(x+h)-D^2 f(x))\): the cutoff has uniformly bounded slice variation since \(D\) is monotone on a uniformly finite number of intervals along each slice. The normalized action and the finite carrier shift do not affect these bounded-variation constants.

For one shell and layer, the total squared Fourier mass is at most \(C_\tau N^2(H\,\delta)^{8/7}\) by Parseval and (1). To pass from grid shifts to the continuous integral, thicken each grid point \(h\) by its disjoint square of side \(1/N\). Lipschitz continuity enlarges the threshold in (1) by \(C/N\), which is absorbed in \(CH\,\delta\) because \(r\,\delta\gg1\). The torus shear \((x,h)\mapsto(x,x+h)\) then gives precisely the joint area in (1); one may drop the shell condition. The bottom layer uses \(\delta=\delta_*\). Multiplying by the squared coefficient supremum gives the fourth-moment bound
\[
 C_\tau N H^{1/7}\delta^{1/7}
\]
on each layer, including the bottom. Summing the fourth norms by Minkowski is geometric in \(H,\delta\). Thus the union with \(H<N^{-a}\) or \(\delta<N^{-a}\) costs \(O_\tau(N^{1-a/7})\), allowing harmless logarithmic rounding losses.

## Determinant cutoff on the bulk

The real-analytic \(D\) is not identically zero. For \(g\), at \(\theta=2\pi/7\) and the two values \(P=0,\pi\) its difference Hessian is diagonal with nonzero entries \(-2B'',2B\); the same nonvanishing holds for \(f\) by the strip estimate. A finite cover by boxes with a nonzero directional jet therefore gives \({\rm meas}\{|D|\le z}\ll_\tau z^{\beta}\) for some \(\beta>0\). Here analyticity on the connected torus rules out flatness at any point.

For small fixed \(b>0\) choose a smooth monotone cutoff in \(|D|/N^{-b}\). On the good side \(|D|\gg N^{-b}\), the full smooth oscillatory integral has Fourier supremum \(O_\tau(N^{-2/3+Ab})\) for some finite \(A\). To see this, cover its support by \(O(N^{2b})\) boxes of diameter \(cN^{-b}\), on which freezing the Hessian makes the gradient injective with inverse polynomially bounded in \(N^b\). On the part where the full gradient including the Fourier carrier has norm below \(O(N^{-1/3})\) use the gradient map and its Jacobian to bound the area. Else integrate by parts three times with the gradient vector field. A derivative of order \(j\) of that field costs \(O(N^{(1+j)/3})\) in nonstationary region and cutoff derivatives give only fixed polynomial losses in \(N^b\). The resulting bound is uniform in \(h,
u\). Parseval bounds the squared mass by \(O(1)\) per shift, so the good part costs \(O_\tau(N^{2/3+2Ab})\) in fourth power.

On the remaining bulk \(H,\delta\gg N^{-a}\) with \(|D|\ll N^{-b}\), the above slice supremum gives \(O_\tau(N^{-1/2+a})\). Summed squared mass is \(O_\tau(N^{2-b\beta})\) by determinant sublevel and the same grid thickening, now with threshold \(CN^{-b}+C/N\). Thus this part costs \(O_\tau(N^{1+2a-b\beta}\operatorname{polylog}N)\). Choose \(b<\min(1/2,1/(12A))\) and then \(0<a<b\beta/4\). All three parts save a positive power, proving the theorem.

## Pair-law scope and the cubic barrier

The [exact neutral-star Schatten bound](physical_temporal_affine_offset_ramp_20261208.md) makes the fourth estimate uniform in the physical gap times. Combining it with the companion bound \(O_\tau(q_\tau^{s-9})\) for \(s\ge9\), only \(A_1,A_2,A_3\) remain uncontrolled at order \(N\). The signed recovery formula there can accordingly use three distinct logarithmic means \(c_i=d_i\log N\), \(0<d_i<1/q_\tau\): terms of degrees \(3\) through \(7\) are \(O_\tau(N^{1-\eta_\tau}(1+\log N)^7)\), and the rest are \(O_\tau(N^{q_\tau\max_i d_i})\). This only recovers the first coefficient **if** the three amplified auxiliary measurements are supplied at the required precision.

On the \(L=N^2-1\) non-scalar Weyls the matrix \(T\) is unitary. By the \(\ell^3\)-to-\(\ell^2\) norm inequality in each column, \(\sum_{u,v\ne0}|T_{u,v}|^3\ge\sqrt L\). Thus the underlying absolute-column method cannot bound the cubic intensity at \(o(N)\), regardless of improvements in entrywise estimates. Signed cancellation remains a separate question, even with auxiliary marks. No statement about physical unmarked universality follows.
