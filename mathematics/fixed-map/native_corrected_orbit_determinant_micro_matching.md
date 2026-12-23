# Corrected analytic orbit determinant captures every native microscopic spacing

**Claim:** BGS-TRACE-1128.

Keep the original pinned zero-character \(U=U_N\), \(N=41^n\), \(\tau=10^{-80}\). Use the established TRACE-765 corrected contracting lift, its trace-class \(E_N\), its rank-\(N\) outer band, and the uniformly conditioned identification of that band with a matrix \(B=B_N\) satisfying
\[
 \epsilon=\|B-U\|_{\rm op}\ll N^{-2}.
\]
Write \(p_N(m)=P_N(m)\) for its explicit **corrected periodic-orbit** sum including the order-\(1/N\) phase, and use the exact large-clock band comparison
\[
 |\mathrm{Tr}B^m-p_N(m)|\le C N\beta^m\quad(m\ge1),\qquad \beta=.54<1.
 \tag{1}
\]
This note improves the transfer of that actual representation, without evaluating the corrected signed sum or asserting the BGS limit.

## 1. Analytic extension, exact outer-band zeros, and controlled derivative

Initially near zero define the actual corrected periodic-orbit determinant by
\[
 Z_N(z)=\exp\!\left(-\sum_{m\ge1}\frac{z^m p_N(m)}m\right).
\]
The series initially converges by the absolutely bounded weighted orbit count: there are \(\le\lambda^m\) fixed points, each \(\Lambda_x\ge5^m\) in the established adapted cone, and the determinant amplitude is at most \([(1-5^{-m})\,5^{m/2}]^{-1}\). The correction has modulus one by TRACE-765 §J (a fixed exponential bound would also suffice). Thus \(|p_N(m)|\le C\kappa^m\) for a fixed \(\kappa>1\), independent of N. For \(D_B(z)=\det(I-zB)\), (1) gives
\[
 Z_N(z)=D_B(z)\exp L_N(z),\qquad
 L_N(z)=\sum_{m\ge1}\frac{z^m}{m}[\mathrm{Tr}B^m-p_N(m)]
 \tag{2}
\]
first near zero and then analytically on the fixed disk \(|z|<\beta^{-1}\). The sign follows from the usual \(\log D_B=-\sum z^m\mathrm{Tr}B^m/m\). The error factor in (2) is analytic and **has no zeros**. The zeros of the corrected orbit determinant throughout that disk are therefore precisely the reciprocals of the outer-band eigenvalues, with algebraic multiplicity. Equivalently \(D_B\) is the exact Fredholm factor \(\det(I-zE_N)/\det(I-zE_N(I-\Pi_N))\), with \(\Pi_N\) the rank-\(N\) Riesz projection. The splitting uses invariant closed subspaces or the trace-class multiplicative determinant identity; the inner determinant has no zeros in \(|z|<2\).

Moreover, for some \(\delta>0\) and fixed \(R>1\) with \(R\beta<1\), uniformly on \(|z|\le R\) one has
\[
 N^{-1}\big(|L_N(z)|+|z L'_N(z)|\big)\ll N^{-\delta}.
 \tag{3}
\]
This is not inferred by summing absolute orbit errors at Heisenberg time. Split at \(J=\lfloor c\log N\rfloor\). For \(m>J\) use the already established **signed** estimate (1), giving the normalized \(O((R\beta)^J)\) tail. For \(m\le J\) independently bound \(|p_N(m)|\le C\kappa^m\) by the orbit weights above, \(|\mathrm{Tr}U^m|\le Ca_0^m\) by TRACE-113, and \(|\mathrm{Tr}(B^m-U^m)|/N\le m\epsilon(1+\epsilon)^{m-1}\) by telescoping. Choose \(\kappa\) greater than \(a_0\) as well, and c so small \(c\log(R\kappa)<1/2\) and \(c\log(2R)<1/2\). The normalized short absolute series, even with no \(1/m\), is \(O((R\kappa)^J/N + J^2(2R)^J/N^2)\); this is a power error. These two separate comparisons prove (3), without presupposing angular UI, the BGS limit, or convergence of individual absolute orbit amplitudes at \(|z|\sim1\).

## 2. Pointwise positive microscopic Poisson transfer

Let \(r=e^{-a/N}\) with fixed \(a>0\), \(z=r e^{i\theta}\). Normalize matrix traces by N. Write
\[
 f_U(\theta)=2\Re\,\mathrm{tr}_N(I-zU)^{-1}-1,\qquad
 f_B(\theta)=2\Re\,\mathrm{tr}_N(I-zB)^{-1}-1.
\]
These are positive, Haar-mean-one Poisson intensities of the actual unit spectrum and the outer-band eigenvalues, respectively: for B use algebraic multiplicities in the trace and \(|r\lambda(B)|<1\) since \(r(1+\epsilon)<1\). Nonnormality causes no problem in that identity. Put \(G_U=(I-zU)^{-1}\), \(G_B=(I-zB)^{-1}\). For \(r\epsilon/(1-r)\le1/2\), the normality of U and Neumann give \(\|G_B\|_{\mathrm{HS}}\le2\|G_U\|_{\mathrm{HS}}\). The exact resolvent identity and Schatten Cauchy--Schwarz yield
\[
 |f_B-f_U|\le 4r\epsilon\,\|G_U\|_{\mathrm{HS}}^2/N
           =\frac{4r\epsilon}{1-r^2}\,f_U.
 \tag{4}
\]
The last equality is the exact unitary Poisson Ward identity. Thus the relative pointwise error is \(O_a(N^{-1})\), even on any large angular peak. The same formula works on thinner radii \(r=e^{-a_N/N}\), \(a_N\gg N^{-1}\), with relative error \(O((Na_N)^{-1})\) when \(a_N\le1\); no UI at such thinner scales is asserted.

Define the corrected orbit Poisson function \(f_{\rm per}=1+2\Re\sum_{m\ge1} z^m p_N(m)/N\). At the stated radius the signed series converges ordinarily, by (1) and \(|\mathrm{Tr}B^m|\le N(1+\epsilon)^m\). It is also \(1-2\Re[z(\log Z_N)'(z)]/N\) via (2) and the near-zero germ. Equations (3)--(4) give \( |f_{\rm per}-f_U|\le O_a(N^{-1})f_U+O(N^{-\delta})\) pointwise. For the absolute estimate, the actual short TRACE-113 prefix already gives the arc cap
\[
   \#\{\theta_j(U)\in I\}/N\le C(|I|+1/\log N) \quad\text{for every arc }I.
 \tag{5}
\]
Indeed a Fejér kernel of degree \(H=c_0\log N\) convolved with the empirical law is uniformly bounded because \(N^{-1}\sum_{m\le H}|\mathrm{Tr}U^m|=o(1)\), and a Fejér peak has height \(\gtrsim H\) on an arc of radius \(c/H\). Cover arbitrary arcs by these, without any spectral statistics assumption. Using (5) on radius \(1/\log N\) and the global mass one on its complement gives \(f_U\ll_a N/\log N\): the peak kernel is \(O_a(N)\), while the kernel outside that radius is \(O_a((\log N)^2/N)\). Hence
\[
 \|f_{\rm per}-f_U\|_\infty \ll_a (\log N)^{-1}+N^{-\delta}.
 \tag{6}
\]
The nonnegative part \((f_{\rm per})_+\) obeys the same bound since \(f_U\ge0\). For every fixed finite power, full uniform integrability of its power is equivalent to that of the corresponding physical Poisson power, by this uniform additive error (or use pure relative (4) for \(f_B\)). This transfers **peak tails**, not just one integrated canonical-band functional.

## 3. Uniform full eigenangle matching without normality or microscopic UI

For \(0\le t\le1\), \(\sigma(U+t(B-U))\) lies in the distance-\(\epsilon\) union about \(\sigma(U)\), by the unitary resolvent bound. Therefore every intermediate eigenvalue has radius \(\big||\lambda|-1\big|\le\epsilon\) and angular distance at most \(3\epsilon\) from some angle of U, for all large N. If \(\epsilon=0\) the conclusion is immediate. Otherwise split the cyclically ordered U angles into consecutive clusters, joining neighbors only if their angular gap is at most \(10\epsilon\), in radians. A separating gap exists because \(10N\epsilon<2\pi\). For every separating gap its midpoint ray stays disjoint from the spectra of \(U+t(B-U)\) for all t. Hence each corresponding wedge has constant algebraic multiplicity throughout the path; this follows from a finite contour projector between two fixed annular radii enclosing all spectra, or from continuity of the multiset. The B angles in a wedge must be within \(3\epsilon\) of original angles in that wedge, not across a midpoint ray.

A cluster with \(d\) points initially has angular diameter at most \(10\epsilon(d-1)\le C/N\). Apply the *actual* cap (5) on this crude cluster span to obtain \(d\ll N/\log N\). Matching the equal-size B and U lists in order within every wedge, with a cut at any separating gap, therefore gives
\[
 \max_j|\theta_j(B)-\theta_j(U)|
     \ll \epsilon N/\log N
     =O(1/(N\log N)),
 \qquad
 \max_j\big||\lambda_j(B)|-1\big|\le\epsilon.
 \tag{7}
\]
No minimum spacing, normality of B, or eigenvector comparison is used. Reciprocation turns B angles into the negatives of the argument of zeros of the corrected orbit determinant by (2). All these reciprocals lie in the stated disk for large N and no other zero of (2) occurs there.

Thus the angular counts of the physical spectrum are sandwiched by counts of the corresponding determinant angles on the shrunken/enlarged arcs with collars \(O(1/(N\log N))\). In cyclic order every unfolded nearest-neighbor spacing, or spacing at any fixed index lag, differs by \(O(1/\log N)\) uniformly. This immediately transfers bounded uniformly continuous tests of these empirical spacing arrays, irrespective of how many eigenvalues cluster in a microscopic arc. General pair-correlation tests weighted by multiplicities still require control of angular occupancy; (7) alone does not supply it.

This strengthens TRACE-765’s existing normalized trace and canonical-band energy **comparison**: it identifies the entire corrected analytic determinant near the unit circle, matches its individual angular zeros below the microscopic scale, and transfers the full positive Poisson tail pointwise. It does not evaluate those zeros or the signed corrected periodic-orbit sum, make (5) an \(O(1)\) microscopic count, or give the value \(8/3\).

## 4. Weak microscopic point process and window-count transfer without any UI

Lift the physical eigenangles and the matched, reflected reciprocal-zero angles of \(Z_N\) periodically to the unfolded real line, of period N. By (7) there is a periodic bijection of points at displacement at most \(\eta_N=O((\log N)^{-1})\) in unfolded units. Couple the same uniform origin \(o\in[0,N)\) for their two locally finite point processes \(\mathcal X_N,\mathcal Y_N\) on \(\mathbb R\). For any compactly supported continuous \(f\), say supported in \([A,B]\), this matching gives
\[
  \left|\int f\,d\mathcal X_N-\int f\,d\mathcal Y_N\right|
  \le \omega_f(\eta_N)\,\mathcal X_N([A-\eta_N,B+\eta_N]),
\]
where \(\omega_f\) is the uniform modulus of continuity of the entire compactly supported function. The expected count of either process on any fixed interval is exactly its length, by averaging the uniform origin and using N points per unfolded period N. Thus the difference is \(o(1)\) in \(L^1\) (and in probability). For \(f\ge0\), the maps \(x\mapsto e^{-x}\) are 1-Lipschitz on the nonnegative axis, so all compactly supported positive Laplace functionals differ by \(o(1)\). These functionals determine weak convergence of locally finite point processes in the vague topology; local tightness also follows immediately from the common first-moment bound. In particular **weak Sine\(_2\) convergence of the uniformly rooted physical spectrum is equivalent to weak Sine\(_2\) convergence of these corrected orbit determinant zeros**, without an unweighted microscopic square-integrability assumption.

For a fixed finite set of compact unfolded intervals the conclusion is even a coupling bound in count law: counts can differ only if some physical point is within \(\eta_N\) of an endpoint of one interval. The union of these endpoint collars has total Haar-averaged count at most \(4k\eta_N\) for k intervals, so the count-vector total variation distance is at most \(4k\eta_N\). This allows \(k=o(\log N)\) deterministic intervals and in particular transfers finite void probabilities. Neither argument transfers unbounded factorial moments without a separate uniform-integrability estimate, nor does it demonstrate the point-process limit for either side.

## 5. Direct orbit-series formula for microscopic counting laws, no boundary continuation

A second positive kernel avoids the logarithmic smoothing loss of a single Poisson kernel. Put \(\xi=a_N/N\), \(r=e^{-\xi}\), with \(0<a_N\le1\), \(N a_N\to\infty\), and define
\[
 J_\xi(t)=2P_r(t)-P_{r^2}(t).
\]
It has Haar mean one and is nonnegative. In fact with \(A=\cosh \xi\) and \(c=\cos t\), the exact formula \(P_{e^{-\xi}}=\sinh\xi/(A-c)\) gives
\[
 J_\xi(t)=\frac{2\sinh\xi\,(A-1)(A+1+c)}
                   {(A-c)(\cosh(2\xi)-c)}
 \ll \frac{\xi^3}{(\xi^2+t^2)^2},\qquad -\pi\le t\le\pi .
\]
The bound uses \(\cosh \xi-1\asymp\xi^2\) and \(1-\cos t\asymp t^2\) on this domain. Therefore an unfolded periodic random displacement \(Y=Nt/(2\pi)\), \(t\sim J_\xi(t)\,dt/(2\pi)\) with the centered representative, satisfies \(\mathbb E|Y|\ll a_N\).

Use actual angles in the reflected convention of the Poisson formula \(f_U\) (or reverse the signs throughout) and a common origin \(x\) uniform on \([0,N)\). For a bounded unfolded interval \(I\) define the real corrected orbit expression
\[
 \mathscr W_{I,N}(x)=|I|+
 \frac{2}{N}\Re\sum_{m\ge1} (2r^m-r^{2m})p_N(m)\,
       e^{2\pi i m x/N}\int_I e^{2\pi i m u/N}\,du.
 \tag{8}
\]
This series converges ordinarily by (1) and \(r(1+\epsilon)<1\); no evaluation of the determinant on an exterior contour is involved. It is the interval integral of \(2f_{{\rm per},r}-f_{{\rm per},r^2}\) in unfolded units. The corresponding physical version, using \(f_U\) instead, is the sharp periodic count convolved in its uniform origin with Y. For an interval of fixed bounded length, the length of its symmetric difference with its translate by y on the unfolded circle is at most \(2|y|\). The Haar-origin expected count of original points in that symmetric difference is exactly its length. Jensen and the first moment of Y therefore bound the expected sharp-versus-smoothed count error by \(C a_N\). This estimate uses no pair moment.

By (3)--(4) at the two radii \(r,r^2\), the \(L^1\) difference between the corrected and physical doubled-radius density is \(O((N a_N)^{-1}+N^{-\delta})\): each positive reference \(f_U\) has Haar mean one. Integrating over the window and then averaging the uniform origin yields the direct quantitative comparison
\[
 {\mathbb E}_x\left|\,\mathcal X_N(x;I)-\mathscr W_{I,N}(x)\,\right|
 \ll_I a_N+(N a_N)^{-1}+N^{-\delta}.
 \tag{9}
\]
In particular take \(a_N=N^{-1/2}\) for \(O_I(N^{-1/2}+N^{-\delta})\). Rounding \(\mathscr W\) to the nearest nonnegative integer transfers the sharp window-count law in total variation with at most twice this error, by the same coupling and Markov. For finitely many windows take the sum of errors. Equivalently, if \(I_1,\ldots,I_k\) are fixed and \(s_1,\ldots,s_k\) are bounded real numbers, the joint characteristic function of the actual sharp counts differs by \(o(1)\) from
\[
 \frac1N\int_0^N\exp\!\left(i\sum_{j=1}^k s_j\mathscr W_{I_j,N}(x)\right)\,dx .
\]
This is an explicit corrected periodic-orbit formula for a microscopic zero/count law. It does not evaluate that integral or deliver weak Sine\(_2\). The choice \(a_N\to0\) samples orbit clocks up to and beyond \(N/a_N\) through the Abel series; the all-clock corrected lift makes this legitimate. Alternatively take fixed a, pass to \(N\to\infty\), then let \(a\downarrow0\) in (9). Fixed Heisenberg-band information alone is not being substituted for the all-clock representation.
