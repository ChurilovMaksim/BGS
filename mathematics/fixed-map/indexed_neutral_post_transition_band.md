# The indexed-neutral saddle throughout the post-transition band

This result concerns the indexed-eigenphase-label neutral subtotal \(S_m\) of the physical proper pure-\(J\), positionally joint-zero expansion. The projection, including its non-artificial clock coefficients, is defined in [Indexed-neutral coefficients](indexed_neutral_joint_zero.md). It excludes nonneutral assignments and positive graph defects. In particular it is neither an asymptotic for the complete form factor nor a proof of the pair law. The [full proper pure-\(J\) bound](pure_j_charged_neutral_cancellation.md) shows that the charged terms can cancel the leading neutral exponential under the original time weight.

Let \(N\) be odd, \(L=\lceil(\log N)/8\rceil+1\), \(\beta=N/L\), and \(u=m/N\). Put \(u_*=0.79467591559\ldots\), the action zero in the [critical transition theorem](indexed_neutral_joint_zero.md). Let \((A_{u,L},W_{u,L})\) be the true finite-\(L\) stationary point with positive \(\Im W\), explained below, and write
\[
\Psi_L(u)=\Phi_{u,L}(A_{u,L},W_{u,L},1),\qquad
P_{u,L}=\partial_k\Phi_{u,L}(A_{u,L},W_{u,L},1).
\]
Primes on \(A_{u,L},W_{u,L}\) denote derivatives in \(u\); all phase derivatives in the prefactor are evaluated at the indicated finite-\(L\) stationary point. On each compact subset of \(u_*<m/N<2\), uniformly on actual integer times,
\[
\frac{S_m}{m}
=\frac{2}{\beta}\Re\!\left(C_L(u)e^{\beta\Psi_L(u)}\right)
+o\!\left(\beta^{-1}e^{\beta\Re\Psi_L(u)}\right),\qquad
C_L(u)=\frac{u A'_{u,L}}
 {A_{u,L}P_{u,L}\sqrt{1+W'_{u,L}\Phi_{WW}}}.
\tag{1}
\]
The root is the principal square root of the complex Gaussian determinant. The error is absolute on the displayed scale even where the conjugate leading terms cancel each other. For each fixed \(u\) in this interval and \(m=\operatorname{round}(uN)\), both signed parts have logarithmic envelope \(\Re\Psi_\infty(u)\) at speed \(\beta\), attained on odd-dimensional subsequences. Keep \(\Psi_L\) finite in the exponential. The [critical crossover](indexed_neutral_joint_zero.md) and [original-weight endpoint](indexed_neutral_original_weight.md) have separate results; (1) is not uniform as \(u\downarrow u_*\) or \(u\uparrow 2\).

## Exact phase and transported contour

In the exact neutral coefficient integral, set \(Y=\beta A\), \(z=e^{-W/L}\) and \(B=Ae^{-W}\), and use \(k\in[0,1]\) as the integrated hook parameter. The exact local phase is
\[
\begin{split}
 R_L(A,W,k)&=1+2k(B/L)\coth(W/(2L))+(kB/L)^2,\\
 \Phi_{u,L}(A,W,k)&=uW-A+B+
 L\log\!\left(1-\frac{B}{L\sqrt{R_L(A,W,k)}}\right).
\end{split}
\tag{2}
\]
The root and logarithm start in the Cauchy disk on the branches equal to one and zero, respectively, at \(z=0\). The limiting phase is \(uW-A+B(1-h)\), where \(h=(1+4kB/W)^{-1/2}\). At a limiting stationary point with \(k=1\) the equations reduce to
\[
 E(h)=1-\tfrac12(h+h^3),\quad W=\log E(h),\quad
 p(h)=\tfrac14(h^{-2}-1),\quad A=p(h)W E(h),\quad
 u=A+\frac{(1-h^2)^2}{8h}.
\tag{3}
\]
The companion directed-interval replays verify the same branch on all adjacent slabs \(v\in[j/1000,(j+1)/1000]\), \(790\le j<2000\). They use a contraction in a large complex square of side \(0.004\), mapping into the concentric square of side \(0.001\). Neighboring small squares lie in the large square of the neighbor, so uniqueness at the common endpoint glues the branch. They verify \(\Re A,\Im A,\Re W>0\), \(0<\Im W<5/2\), \(\Re h>0\), and \(\Re A'_v,\Re W'_v>0\) on this compact range. The contraction also proves that the derivative of the last right-hand side of (3) is nonzero. The stationary Hessian is nonsingular: locally \(\Phi_A=0\) can be solved for \(A\) in terms of \(W\) since
\(\Phi_{AA}=h^3(1+3h^2)/(E^2W)\ne0\); along that curve \(\Phi_W=v-u(h)\) and \(W_h=E'(h)/E(h)\ne0\). Equation (2) is analytic in \(1/L\) near this compact branch, so the exact stationary points and their derivatives converge uniformly. These assertions justify the actual \(A_{v,L},W_{v,L}\) throughout the transport, not just at a discrete list of limiting centers.

First truncate the **true coefficient polynomial** at \(Y=8\beta\). The raw variation bound in [the original-weight proof](indexed_neutral_original_weight.md) has exponent \(<2.61\beta\) uniformly for \(m\le2N\). The Gamma tail for degree \(p\le2\beta\) loses at least \((6-2\log 4)\beta\), using the exponential moment with parameter \(3/4\). The discarded contribution is exponentially small. This truncation precedes any complex deformation.

The coefficient on the retained range is the integral over \(k\) of the closed holomorphic two-form
\[
 \frac{m}{2\pi i L}e^{\beta(uW-A)}(D_N-1)\frac{dA\wedge dW}{A},
\tag{4}
\]
where \(D_N\) is the neutral scalar integrand of the indexed-neutral coefficient identity. Work on the upper half \(0\le \Im W\le\pi L\); the lower half contributes the complex conjugate. For clarity write \(A_v,W_v\) for the finite stationary branch. Use three consecutive portions of the upper surface:

1. Up to \(\Re A_{u_*}\), use the lower cap of the [critical contour](indexed_neutral_joint_zero.md), recentered at \((A_{u_*},W_{u_*})\).
2. In the middle use \(A=A_v,\ W=W_v+i\delta\), where \(u_*\le v\le2\) and \(-\Im W_v\le\delta\le\pi L-\Im W_v\).
3. From \(\Re A_2\) to \(8\), use the upper cap of the [endpoint contour](indexed_neutral_original_weight.md), recentered at \((A_2,W_2)\).

The joins share their complete boundary circles. The radial interpolation \(x=\Re W>0\) is monotone on the caps, with the established local slopes \(1\) and \(1/2\), and on the middle by \(\Re W'_v>0\). Similarly \(\Re A'_v>0\) gives a single parametrization by the real Borel coordinate. At fixed radius and angle, move only the height of \(A\) from \(0\) to its prescribed value. For bounded angles the limiting \(\Re R\) is affine in that height. Positive bounds at both endpoints, checked on the achieved and starting surfaces, imply positivity during the entire sweep. The strict bounds persist for the true \(R_L\) by uniform convergence on compact angular intervals; on \(|\Im W|\ge8\) use the all-angle estimate below. The initial real-\(A\) Cauchy disks are pole-free by the harmonic minimum principle on \(\Re R_L\). Thus the root and logarithm in (2) and the form (4) are legal on the swept region. Internal seams cancel by shared orientations.

## A target-independent angular gap

Write \(s_L(v)=\Re\Psi_L(v)\). By stationarity and the linear \(uW\) term,
\(s'_L(v)=\Re W_v\) and \(s''_L(v)=\Re W'_v\ge c>0\). For all target times \(u\) and comparison points \(v\) on the middle surface the exact identity is
\[
\begin{split}
 \Re\Phi_{u,L}(A_v,W_v+i\delta,k)-s_L(u)
  ={}&H_L(v,\delta,k)\\
    &-\bigl[s_L(u)-s_L(v)-(u-v)s'_L(v)\bigr],\\
 H_L(v,\delta,k)={}&
  \Re\bigl[\Phi_{v,L}(A_v,W_v+i\delta,k)-\Psi_L(v)\bigr].
\end{split}
\tag{5}
\]
The bracket is bounded below by \(c(u-v)^2/2\). The angular error has no dependence on the target \(u\). Its exact limiting expression on the branch (3) is
\[
 H_\infty(v,\delta,k)=
 \Re\!\left\{B\!\left[e^{-i\delta}
 \left(1-\left(1+\frac{4kB e^{-i\delta}}{W+i\delta}\right)^{-1/2}\right)-1+h\right]\right\}.
\tag{6}
\]
The [global replay](../../computations/verification/neutral_band_exterior.py) certifies, with outward intervals, a strict negative gap of \(1/5000\) outside the local patch \(|\delta|\le0.18,\ k\ge0.9\) on \(-5/2\le\delta\le8\), up to a rounding enlargement of at most \(2^{-65}\) of the local box. Its alternative test is direct strict derivative certification on boxes entirely in that patch. The [local replay](../../computations/verification/neutral_band_local.py) independently verifies \(\Re\partial_k\Phi>0\) on the entire patch and \(\Re\Phi_{WW}>0\) on its entire \(k=1\) segment. These signs follow from explicitly differentiating (2) at \(L=\infty\), and persist at finite \(L\). Since \(H_L(v,0,1)=\partial_\delta H_L(v,0,1)=0\), integration gives \(H_L\le-c[\delta^2+(1-k)]\) there.

The same global replay checks both swept angular sides. At \(\Im W=0\), writing \(A=a+i\eta\) and \(W=x\), discard the nonpositive cross term \(\eta\,\Im R^{-1/2}\) in \(\Re[B(1-R^{-1/2})]\). For \(a>0,\eta\ge0\), the real part of \((1+tA)^{-1/2}\) decreases with \(\eta,t\ge0\), so use the worst height and \(k=1\). For \(|\Im W|\ge8\), the inequality \(|1-z|\ge 2\sqrt{|z|}\,|\Im W|/(\pi L)\) gives \(|R_L-1|\le(0.8+o(1))|B|\), uniformly over the swept heights; the proof uses the checked upper error
\[
 |B|\bigl((1-0.8|B|)^{-1/2}-1\bigr)-\Re[B(1-h)]
\]
relative to the stationary value. The same bound includes the term \(-1\) in (4): omit the nonnegative first term. Thus all sweep contributions are smaller by a fixed exponential gap on the middle surface. The two replays reproduce respectively \(1{,}305{,}574\) nodes, \(653{,}392\) terminal leaves, depth \(23\), and \(403{,}700\) nodes, \(202{,}455\) terminal leaves, depth \(16\), over the \(1{,}210\) consecutive slabs. Floating-point Newton iterates only propose rational centers; the interval conclusions, derivative signs, and branch glue are certified independently of the proposals.

## Caps, Gaussian coefficient, and signed envelopes

On the lower cap \(x(a)\le\Re W_{u_*}\). At the target \(u\ge u_*\), the term \((u-u_*)x(a)\) raises its rate by no more than \((u-u_*)s'_L(u_*)\). The cap at \(u_*\) has rate at most \(s_L(u_*)\), using the verified critical contour and its low-\(A\) derivative argument. More precisely, the real very-low-\(A\) piece has an integrable derivative estimate at \(u_*\); changing the target Cauchy factor raises it by at most \(e^{\beta(u-u_*)s'_L(u_*)}\). The exact \(s_L(u_*)\) is positive for large \(L\), first correction \(+.01931456\ldots/L\). On the upper cap \(x(a)\ge\Re W_2\), so \((u-2)x(a)\le(u-2)s'_L(2)\) for \(u\le2\), and its rate at \(2\) is at most \(s_L(2)\). Strict convexity of \(s_L\) leaves a uniform positive gap from both tangent bounds to \(s_L(u)\) on compact interior time ranges. The finite endpoint recentrings are monotone near the joins, by the local affine slopes and the fixed margins away from them. Polynomial contour factors do not affect these gaps.

Only \(v=u,\delta=0,k=1\) survives on the upper surface. In the \((v,\delta)\) coordinates the exact stationary Hessian is
\[
 H=
 \begin{pmatrix}
  -W'_u & -i\\
  -i & -\Phi_{WW}
 \end{pmatrix}.
\]
Indeed the phase on \(\delta=0,k=1\) is \(\Psi_L(v)+(u-v)W_v\). On that branch \(\partial_W\Phi_{u,L}=u-v\), giving the mixed entry. The real part of \(-H\) is positive definite. The pulled-back oriented differential is \(dA\wedge dW=iA'_u\,dv\wedge d\delta\). The Gaussian contributes \(2\pi/(\beta\sqrt{1+W'_u\Phi_{WW}})\) and the inward \(k\)-edge \(1/(\beta P_{u,L})\). With the prefactor \(u\beta/(2\pi i)\) in (4) this is exactly the upper term in (1). The principal root gives the Gaussian branch because, after conjugating by the square root of \(\Re(-H)\), the two normalized eigenvalue arguments lie in \((-\pi/2,\pi/2)\). Uniform nondegeneracy and the strict exterior gap give the stated error by Gaussian and one-sided Laplace estimates. The lower surface is its exact conjugate.

For a fixed \(u\), replacing \(uN\) by \(\operatorname{round}(uN)\) changes the exponent by \(O(1/L)\). On a constant-\(L\) plateau of odd dimensions, the unrounded phase advances by \(2\Im\Psi_L(u)/L\), nonzero and tending to zero. The phase at the onset has positive limiting imaginary part, and its derivative is \(\Im W_v>0\). The plateaux are exponentially long in \(L\), so the cosine with the fixed nonzero prefactor phase visits both signs arbitrarily near its two extremes. This proves the claimed separate signed envelopes, not a sign at every dimension and not a statement about compensation by the other physical sectors.
