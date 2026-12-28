# Complete Green-potential characterization of the weak phases attainable by deterministic circular Gibbs spectra

**Registry:** BGS-TRACE-1593.


**Theorem (attainment as well as necessity, nonnative in the converse).** For \(m>0\) let \(\mathsf S_{2,m}\) be the unitary sine process of intensity \(m\); let \(\mathsf S_{2,0}\) be vacuum. For a finite positive subprobability \(\mu\) on \((0,\infty)\), set
\[
 \mathcal P_\mu=(1-\mu((0,\infty)))\,\mathsf S_{2,0}
                     +\int_{(0,\infty)}\mathsf S_{2,m}\,\mu(dm).
\]
The following are equivalent:

1. There exists a sequence of deterministic simple spectra with \(N\) labels on the unfolded circle of circumference \(N\), seen from one uniform common origin, converging weakly to \(\mathcal P_\mu\) and satisfying the full physical finite-circle count-preserving beta-two bounded local Laplace residual (C) on each fixed bounded rational interval.
2. With the half-plane Green function \(G(z,m)=\log|(z+m)/(z-m)|\),
\[
             \int G(z,m)\,\mu(dm)\le G(z,1)
             \qquad(\Re z>0,\ z\ne1).                                      \tag{G}
\]

The same criterion applies to subsequential limits of any (C) sequence: all such laws are of this form by the circular tilted-DLR classification and Green domination. The converse below constructs a full sequence, in fact for every sufficiently large dimension or just the prescribed \(41^n\) tower. It does *not* reconstruct the literal fixed-coupling propagator or prove (C) for it. No finite-second-moment assumption is imposed. All weak topologies refer to locally finite point measures and all residuals are for bounded observables, not for unbounded pair statistics. The complex analysis part is a one-dimensional Jensen-measure/analytic-disc approximation principle; it is not claimed new. For related prior work on approximating Jensen measures see [Bu and Schachermayer (1992), Trans. Amer. Math. Soc. 331, 585–608](https://doi.org/10.1090/S0002-9947-1992-1035999-6). The precise bounded-disc version needed here is proved below rather than imported. The construction connects this description to deterministic empirical spectra satisfying the *literal* circular conditional residual.

## 1. Recover the whole boundary measure from (G)

Necessity is the circular residual classification and its Green-potential consequence. Conversely assume (G). Define \(P_x(y)=x/[\pi(x^2+y^2)]\). For each \(y\ne0\), divide (G) at \(z=h+iy\) by \(h>0\) and take \(h\downarrow0\). The log-derivatives of each Green term in \(h\) are bounded by \(2/|y|\); this gives the positive density
\[
        g(y)=P_1(y)-\int P_m(y)\mu(dm)\ \ge0 .
\]
This holds pointwise off zero; the value at zero is immaterial. Its mass is \(1-\mu((0,\infty))\) by positivity of the original Poisson densities and their unit integrals. Define a probability \(\Pi\) on the closed right half-plane by placing \(\mu\) on the positive real ray and \(g(y)dy\) on the imaginary axis. There is no atom at infinity. For every bounded harmonic function continuous on the compactified closed half-plane, the \(\Pi\)-mean is its value at 1: the harmonic measure at \(m>0\) is \(P_m(y)dy\), and the displayed density subtracts precisely its material mixture from \(P_1(y)dy\). These identities can equivalently be checked by the disk Poisson kernel under the Cayley change of coordinates.

Let \(c(z)=(z-1)/(z+1)\), \(c(1)=0,\ c(\infty)=1\), and let \(\nu=c_*\Pi\) on the closed unit disk. For each harmonic function continuous there, \(\int u\,d\nu=u(0)\). For smooth subharmonic \(\varphi\) on a neighborhood of the closed disk, disk Green representation writes
\[
 \varphi(w)=H(w)-\frac1{2\pi}\int_{\mathbb D}
         G_{\mathbb D}(w,\zeta)\,\Delta\varphi(\zeta)\,dA(\zeta),
 \qquad G_{\mathbb D}(w,\zeta)=\log\left|\frac{1-\bar\zeta w}{w-\zeta}\right|,
\]
where \(H\) is the harmonic extension of the boundary data. This formula follows by Green's identity on the disk minus the radius-\(\epsilon\) circle about \(w\); the small circle term produces \(2\pi\varphi(w)\) and the disk-boundary term is the Poisson extension. On its boundary the Green term is zero. Its conformal change for real \(m>0\) gives \(G_{\mathbb D}(c(m),c(z))=G(z,m)\) directly. By (G), for \(\zeta\ne0\) the \(\nu\)-integral of that nonnegative kernel is at most \(G_{\mathbb D}(0,\zeta)\). Tonelli and the harmonic mean now imply \(\varphi(0)\le\int\varphi\,d\nu\). This is the precise Jensen property used next.

## 2. Elementary centered analytic-disc approximation in the closed disk

**Lemma.** A probability \(\nu\) on \(\overline{\mathbb D}\) with the above Jensen inequality for every smooth subharmonic function on a neighborhood of that compact set is a weak limit of laws \(p(e^{i\theta})\) for complex polynomials with \(p(0)=0,\ \max_{|z|\le1}|p(z)|<1\). Here \(\theta\) is uniform.

Write \(C\) for the weak closure of those laws in the compact convex space of probabilities on \(\overline{\mathbb D}\). It is convex: for two such polynomials \(p_1,p_2\), approximate the indicator of an arc of mass \(s\) in \(L^1\) by real trigonometric polynomials \(\chi\) with \(0\le\chi\le1\) (positive Fejér convolution). On the circle put
\[
 p(e^{i\theta})=\chi(\theta)p_1(e^{ik\theta})
                     +(1-\chi(\theta))p_2(e^{ik\theta}).
\]
For \(k\) larger than the trigonometric degree, there are only *strictly positive* Fourier modes, since both \(p_i(0)=0\). Thus this is a centered analytic polynomial, uniformly in the strict disk by convexity and the maximum modulus principle. For fixed continuous \(\chi\), the laws of \((\theta,k\theta\bmod2\pi)\) converge to product Haar as \(k\to\infty\), by exact character integration and trigonometric approximation. Taking the \(L^1\) cutoff limit gives the convex combination. Continuity of the operation on probability measures gives convexity of \(C\).

For a real continuous \(\phi\) on the closed disk define
\[
 (T\phi)(z)=\min_{0\le r\le1-|z|}
                  (2\pi)^{-1}\int_0^{2\pi}\phi(z+r e^{it})\,dt .
\]
It is continuous, since \(r=(1-|z|)s,\ 0\le s\le1\), and continuous functions on a compact product are uniformly continuous. It is order-preserving and \(T\phi\le\phi\). Therefore \(u_n=T^n\phi\) decreases to a bounded upper semicontinuous \(u\le\phi\). From \(u_{n+1}(z)\le\int u_n(z+r e^{it})dt/(2\pi)\) one obtains all circular submean inequalities in the open disk by dominated convergence. Thus \(u\) is subharmonic there. For \(0<\lambda<1\), \(u(\lambda\,\cdot)\) is subharmonic on a neighborhood of the closed disk and bounded there (on a slightly smaller neighborhood inside its definition region). Smooth nonnegative radial mollifiers at scale \(\epsilon\downarrow0\) yield smooth subharmonic functions there converging pointwise to \(u(\lambda z)\): the circle submeans dominate the value while upper semicontinuity bounds the limsup. Boundedness permits their Jensen inequalities to pass to the limit. Hence
\[
            \int\phi(\lambda z)\,d\nu(z)\ge u(0),
       \qquad \int\phi(z)\,d\nu(z)\ge u(0).
\]

It remains to show \(\inf_{\eta\in C}\int\phi\,d\eta\le T^n\phi(0)\) for every finite \(n\). The following one-step construction suffices, applied successively with the continuous remaining costs \(T^{n-1}\phi,\dots,\phi\). Starting with any centered strict-disk polynomial \(p\) and continuous cost \(v\), a centered strict-disk polynomial \(q\) can be chosen with
\[
 \int v(q(e^{i\theta}))\,d\theta/(2\pi)
         \le \int Tv(p(e^{i\theta}))\,d\theta/(2\pi)+\epsilon .
\]
Indeed use the finite grid \(s\in\{j/M:0\le j\le M\}\) for the radius fraction \(r=(1-|p|)s\); the best available circle mean is uniformly within \(o_M(1)\) of the minimum. The first minimizer on this finite list is a Borel function \(s(\theta)\). Approximate it in \(L^1\) by continuous real functions valued in \([0,1]\) (again Fejér). Shrink the resulting radius by \(1-\epsilon'\). The radial capacity \(1-|p|\) is continuous and has a positive minimum; a uniform real trigonometric approximation to the shrunken radius gives a Laurent polynomial \(b(e^{i\theta})\) with \(|b|<1-|p|\). Its possible tiny negative values cause no difficulty since uniform circles are unchanged by radius sign. All these perturbations change the integrated cost arbitrarily little by uniform continuity, boundedness and Markov. Finally \(q(e^{i\theta})=p(e^{i\theta})+e^{ik\theta}b(e^{i\theta})\) is a centered analytic strict-disk polynomial for \(k>\deg b\), and its mean cost tends to the chosen integrated circle mean by the same joint-torus equidistribution. This proves the claimed finite iteration, beginning with \(p=0\). Taking \(n\to\infty\) gives \(\int\phi\,d\nu\ge\inf_C\int\phi\) for every real continuous \(\phi\). If \(\nu\notin C\), Hahn–Banach separation of a point and a compact convex set of probability measures in the weak topology contradicts this inequality (change sign of \(\phi\) if necessary). The disk is compact metrizable, so sequences suffice. This proves the lemma including its centering and strict range requirements.

Let \(p_j\) be approximating polynomials and \(H_j=(1+p_j)/(1-p_j)\), analytic on a neighborhood of the closed disk, with strictly positive real part there on the disk and \(H_j(0)=1\). Write their smooth boundary data as \(u_j(\phi)+iv_j(\phi)\). Their law for uniform \(\phi\) converges to \(\Pi\) in the ordinary plane, not just its compactification: \(c^{-1}\) is continuous off the point 1 of zero \(\nu\)-mass. In particular \(\int u_j\,d\phi/(2\pi)=1\), the laws of \(u_j\) converge to that of \(M\), and for all \(\delta,\epsilon>0\)
\[
 \operatorname{Leb}_{\rm norm}
   \{\phi:u_j(\phi)\ge\delta,\ |v_j(\phi)|\ge\epsilon\}\longrightarrow0
                                                                    \tag{1}
\]
by closed-set Portmanteau and the cross support \(M\,Y=0\). No a priori uniform derivative, lower bound on \(u_j\) or bound on \(v_j\) as \(j\) varies is required. All geometric estimates below first fix \(j\).

## 3. Materialize a smooth profile and its conjugate force on a finite spectrum

At fixed \(j\) write \(u=u_j>0,\ v=v_j\). The orientation-preserving circle diffeomorphism \(A'(\phi)=u(\phi)\) uses a degree-one lift \(A\). Push each angle of the \(N\)-label finite circular Vandermonde projection ensemble through \(A^{-1}\). (The initial ensemble has density \(\prod_{k<l}|e^{i\theta_k}-e^{i\theta_l}|^2\); its determinantal kernel is the finite geometric sum relative to normalized Haar.) Use the same one-realization derivation as the hard-arc conductor, now with no endpoints. For completeness:

* The macroscopic empirical probability converges in probability to \(u\,d\phi/(2\pi)\), by the projection variance bound \(O(\|f\|_\infty^2/N)\) for each normalized fixed continuous macro test. On an unfolded microscopic window at angle \(\phi\), the new projection kernel in a scalar gauge tends locally uniformly to the sine kernel of intensity \(u(\phi)\), by Taylor of \(A\) and the exact geometric sum. At two distinct fixed angles the off-diagonal block vanishes since their image points are distinct modulo \(2\pi\). Fredholm expansion and averaging over two macro centers show that the empirical uniform-origin law evaluated on each bounded fixed local Laplace test converges in probability to \(\int\mathsf S_{2,u(\phi)}(F)\,d\phi/(2\pi)\).
* For a fixed unfolded interval \(I\) relative to angle \(\phi\), let \(K^{A}_{N,I}\) be the **actual** conditional of this transformed random parent, given exterior and inside count \(n_I\); \(K^{\rm circ}_{N,I}\) is the different native chord sampler used in (C) evaluated on this very array. The former uses the transformed chords and one factor \(u\) of angular Jacobian per trial particle. The smooth real function on the two-torus
\[
 D_A(\phi,\psi)=\log\frac{|e^{iA(\phi)}-e^{iA(\psi)}|}{|e^{i\phi}-e^{i\psi}|}
\]
has a smooth removable diagonal because \(A'>0\). Its exterior-average derivative is
\[
       2\int \partial_\phi D_A(\phi,\psi)\,u(\psi)\frac{d\psi}{2\pi}
                       =-v(\phi).                                  \tag{2}
\]
Indeed the \(A\)-chord potential is constant after change of variables to uniform Haar; the derivative of the untransformed chord potential is half the principal-value cotangent transform of \(u\). This transform equals \(v\) since \(H_j\) is holomorphic, \(\Im H_j(0)=0\): directly on a Fourier mode \(e^{ik\phi}\) the cotangent kernel has multiplier \(-i\,\mathrm{sgn}(k)\); equivalently use the conjugate Poisson kernel at \(r<1\) and pass to smooth boundary data. The singular principal values cancel in the displayed smooth derivative.
* Uniformly in \(\phi\) at fixed profile, the empirical mean of the smooth derivative in (2) differs from its \(u\)-integral by \(o_{\mathbb P}(1)\) by a finite net of continuous tests. Restrict to \(n_I\le J\); deleting the old inside terms changes the mean by \(O_{j,J}(N^{-1})\). Trial angular displacements are \(O_I(1/N)\). Thus the oscillation of the log ratio of the two conditional densities over the entire fixed-count fiber is at most \(2\pi |I|\,J\,|v(\phi)|+o_{\mathbb P,j,I,J}(1)\) uniformly over \(\phi\) with that count. The factor \(2\pi\) is from the unfolded change; (2) includes the square of each chord. The finitely many internal \(D_A\) factors and \(\log u\) Jacobians vary by \(O_{j,I,J}(1/N)\). Trial-independent constants do not affect normalized laws. A log ratio with oscillation \(b\) gives TV at most \(\min(1,e^b-1)\).
* The expected spatially averaged TV comparison is negligible as \(j\to\infty\) *after* \(N\to\infty\). On \(u(\phi)<\delta\), the two count-preserving laws coincide if \(n_I=0\), and \(\Pr(n_I>0)\le\mathbb E n_I=|I|u(\phi)+o_j(1)\) uniformly at fixed \(j\). Counts \(n_I>J\) cost at most \(|I|/J\) in the joint average by exact unit spatial intensity. On \(u\ge\delta,\ |v|\ge\epsilon\) use the bar (1); elsewhere apply the preceding bound with \(|v|\le\epsilon\). First \(j\to\infty\), then take \(J\) large and \(\epsilon,\delta\) small. Thus
\[
 \lim_{j\to\infty}\limsup_{N\to\infty}\mathbb E
    \int\|K^A_{N,I}-K^{\rm circ}_{N,I}\|_{\rm TV}\,\frac{d\phi}{2\pi}=0,     \tag{3}
\]
where TV is on the interior trial labels with the same frozen exteriors.
* For every fixed \(j,I,F\), the spatial average of \(F-K^A_{N,I}F\) tends to zero in \(L^2\) over random parent samples. Its value at angle \(\alpha\) is a bounded difference of a test and its true conditional expectation, orthogonal to functions of the count/exterior of \(I_\alpha\). For distinct fixed macro angles \(\alpha,\beta\) and large \(N\), their test supports and refresh windows are disjoint. \(F_\beta\) is exterior-measurable at \(\alpha\). In \(K^A_{N,I_\beta}F_\beta\) replace the labels of \(I_\alpha\) by the same number of dummy copies at its center: this changes neither its local test nor the count, makes the expression exterior-measurable at \(\alpha\), and changes its value by \(o(1)\) in mean. Indeed on both counts \(\le J\) each of the at most \(J^2\) affected external transformed log chords has bounded derivative at these macroscopically separated fixed positions and moves by \(O_I(1/N)\). Fixed-angle counts are tight at fixed \(j\). Thus the covariance of the two differences tends to zero for almost every pair; Fubini and dominated convergence prove the spatial \(L^2\) claim. No independent Gibbs blocks or conditional expectation under the unpushed deterministic arrays is assumed.

## 4. Deterministic diagonalization and exact scope

For a fixed nonnegative continuous compact probe the unit sine Laplace test of its spatial rescaling is a bounded continuous function of \(m\in[0,\infty)\), with value 1 at \(m=0\): use the sine kernel on each fixed window and the determinant expansion on compact \(m\)-ranges. Hence the profile mixtures in §3 converge to \(\mathcal P_\mu\). For each finite list of tests and rational intervals, §3 and (3) give small probabilities of deviations of the empirical bounded residuals and local means by first selecting \(j\) sufficiently large, then taking all \(N\) sufficiently large; for (3) use the triangle inequality and Markov after the spatial integral. Let the finite list from a countable dense family and desired accuracy increase sufficiently slowly. Select a deterministic realization in the nonempty intersection of the good events at each dimension. For arbitrary compact continuous nonnegative probes use uniform approximation on a common compact: the spatially averaged count of that compact for the original laws is its length, and after resampling it is bounded by the original count on the union of the test support and the refresh interval, also of fixed mean. The Laplace functional is Lipschitz in the test values with that count bound. This proves (C) for every stated interval and probe and weak convergence as required. All parent draws are simple almost surely.

Restriction to any prescribed unbounded dimension sequence, in particular \(41^n\), is immediate. If *macroscopic equidistribution* is also desired, choose a divisor subsequence on the tower with base \(m=41^{\lfloor n/2\rfloor}\) and repeat the same chosen base realization \(d=N/m\to\infty\) times on the \(N\)-circle. The uniform-origin microscopic laws agree exactly, (C) survives by cyclotomic combination of exterior chords and \(O_I(n_I^2/m^2)\) conditional sinc error as in the conductor sharpness proof §4, and all normalized Fourier coefficients at \(1,\ldots,d-1\) vanish exactly. Matching the actual nonzero scalar prefix by the simple rigid-cell proof for the explicit *gapped* conductor is a separate matter; general profile arrays do not have a guaranteed empty buffer and that particular matching argument is not asserted here. No actual BGS phase is identified. What is complete is the characterization of **all possible abstract deterministic circular-residual weak laws**, where before the Green inequality was a necessary condition only.
