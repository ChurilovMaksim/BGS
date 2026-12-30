# Macroscopic disintegration of microscopic secular drift, including a lossless nonergodic obstruction

**Scope.** Any deterministic circular spectra (including the actual native spectrum), one uniform common origin; not a claim that the native microscopic limit is Sine2 or that its pair moments converge. This is a joint macroscopic/microscopic extension of the companion stationary secular-field theorem. Exact normalization is in turns, not radians.

Let \(N\) eigenangles \(\theta_{j,N}\bmod 1\) have empirical probability \(\mu_N=N^{-1}\sum_j\delta_{\theta_{j,N}}\) converging weakly to a deterministic probability \(\mu\) on the circle. Choose \(A_N\sim U[0,1)\). Set \(X_N=\sum_{j=1}^N\sum_{k\in\mathbb Z}\delta_{N(\theta_{j,N}-A_N+k)}\), common-origin local point measure, and
\[
H_N(w)=i\pi\int_{\mathbb T}\frac{\zeta+w}{\zeta-w}\,d\mu_N(\zeta),\qquad |w|<1.
\]
Write \(h(a)+i\pi f(a)=H(e^{2\pi ia})\) for the radial boundary value of the analogous \(H\) of \(\mu\), where \(f=d\mu_{\rm ac}/da\), almost everywhere. These finite boundary values and the identification of their imaginary part are the standard Herglotz boundary theorem (Aizenman–Warzel arXiv:1312.7769v2, Proposition 2.1 for existence, with the disk obtained by a conformal change of coordinates; the imaginary part is the Poisson extension of the measure, so the density assertion follows from Lebesgue differentiation). No regularity of \(\mu\) is imposed.

Along any subsequence with a joint limit \((A,X,F)\) of the macroscopic origin, local point measure and microscopic Herglotz field
\[
F_N(z)=H_N(e^{2\pi i(A_N+z/N)}),
\]
the following statements hold. Here field convergence can equivalently be obtained by the canonical cotangent-difference tightness of the companion theorem. The limit \(F\) is a stationary lift with spectral measure \(X\) and vanishing Herglotz linear coefficient. Let \(R\ge0\) be the almost sure spatial intensity of \(X\) on its ergodic component, and \(D\in\mathbb R\) the invariant center of the boundary Cauchy law of \(F\) on the joint ergodic component. The centered field \(F-D\) is uniquely determined by the local point measure \(X\) as in the companion theorem. Then for almost all \(a\), for all \(t\ge0\),
\[
 \boxed{\mathbb E[e^{itD-\pi t R}\mid A=a]= e^{it h(a)-\pi t f(a)}.}
\]
In addition, \(\mathbb E[R\mid A=a]\le f(a)\) almost everywhere. In particular:
1. If \(R=f(A)\) almost surely (componentwise saturation, not merely equality of the average intensities), then \(D=h(A)\) almost surely. When \(\mu\) is uniform, this makes \(D=0\) without needing ergodicity of \(X\).
2. If \(R=\rho(A)\) almost surely for a measurable \(\rho\), then necessarily \(\rho(a)\le f(a)\) almost everywhere and conditionally on \(A=a\), \(D\) is exactly Cauchy with center \(h(a)\) and scale \(\pi(f(a)-\rho(a))\), interpreted as a point mass for zero scale. If \(X\) is ergodic conditional on \(A=a\), then \(D\) and \(X\) are independent under that conditional law.
3. Equality of the mean microscopic intensity to the macroscopic intensity is not enough for drift to vanish, even with no mass loss: the example below has macroscopic uniform measure, \(\mathbb E R=1\), yet a nondegenerate drift.

## Proof of macroscopic conditional characteristic identity

For \(t\ge0\), \(B_{N,t}(w)=\exp(it H_N(w))\) is bounded analytic on the disk, of modulus at most one. Since \(\mu_N\Rightarrow\mu\), the Cauchy kernels on compact disk subsets give local uniform convergence \(H_N\to H\), hence \(B_{N,t}\to B_t=\exp(itH)\). All their Taylor coefficients converge by Cauchy's formula. For each integer \(k\), the corresponding Fourier coefficient of the bounded radial boundary function \(B_{N,t}^*\) is either the Taylor coefficient (nonnegative modes) or zero (negative modes), by radial approximation and dominated convergence. Thus for every trigonometric polynomial \(p\),
\[
 \mathbb E[p(A_N)e^{itF_N(0)}]\to \int_0^1p(a)e^{it h(a)-\pi t f(a)}\,da .
\]
There are only finitely many atomic origins for each \(N\), so the real value \(F_N(0)\) is well defined almost surely and the displayed identity with the boundary function holds exactly before the limit. Uniform modulus bounds extend the statement to every fixed \(p\in L^1(da)\).

To pass to the particular subsequential limit jointly with \(A\), it suffices to take continuous \(p\). Boundary score convergence follows in the joint field construction from the exact cotangent difference representation using the tight real score \(F_N(0)\) as the anchoring coordinate (the probability of a point exactly at the origin is zero under the stationary finite-intensity limit). Equivalently include this coordinate explicitly in the tight field construction. We obtain the conditional characteristic function of \(F(0)\) given \(A=a\) as the displayed boundary value for \(t\ge0\). A countable dense set of \(t\), continuity and regular conditional probabilities give simultaneous identities.

The limiting action of local translation \(u\) is \((A,X,F)\mapsto(A,X-u,F(\cdot+u))\): the exact finite shift moves \(A_N\) by \(u/N\bmod1\), which vanishes for fixed \(u\). Stationarity hence holds jointly with the invariant macro origin. Disintegrate over the invariant sigma-field of the joint action. The component law of \(F(0)\) is Cauchy with center \(D\) and width \(\pi R\), by Aizenman–Warzel Theorem 5.5 (if \(R=0\), the spectral measure is empty a.s. on the component and the field is a real constant). Taking conditional expectations down to \(A\) proves the box. If \(R=\rho(A)\), divide the nonzero deterministic factor \(e^{-\pi t\rho(a)}\); the resulting characteristic function must have modulus at most one, giving \(\rho\le f\), and identifies the claimed conditional Cauchy distribution using conjugacy at negative \(t\). If the conditional point process is ergodic, the invariant \(D\) is independent of it: conditioned on any invariant event of \(D\), the conditional law of \(X\) is stationary and is a component of the original ergodic law, hence unchanged. The same argument for all Borel events establishes conditional independence. The conditional mean intensity bound also follows directly, independently of the characteristic identity. For any nonnegative continuous macro test \(p\) and nonnegative compactly supported continuous local test \(\varphi\), exact averaging over the origin gives
\[
 \mathbb E[p(A_N)X_N(\varphi)]=N^{-1}\sum_j\int_{\mathbb R}\varphi(x)p(\theta_{j,N}-x/N\bmod1)dx
 \longrightarrow \left(\int\varphi\right)\left(\int p\,d\mu\right).
\]
Fatou's inequality in a distributional limit (truncate the nonnegative continuous product) gives the corresponding bound for \(\mathbb E[p(A)X(\varphi)]\). Joint stationarity and ergodic decomposition identify this expectation with \((\int\varphi)\,\mathbb E[p(A)R]\). Hence the absolutely continuous measure \(\mathbb E[R\mid A=a]da\) is dominated by \(\mu\), implying the conditional inequality almost everywhere. Statement 1 follows with \(\rho=f\) without any conditional ergodicity requirement.

## Explicit nonergodic lossless example

Fix \(0<b<1\). Base density \(g(a)=1+b\cos(2\pi a)\) and strictly increasing primitive \(G(a)=\int_0^a g(s)ds\) on \([0,1]\). For integers \(K,L\to\infty\), take \(N=KL\) and the \(K\)-fold lift of the \(L\) quantile roots \(q_{j,L}=G^{-1}((j+1/2)/L)\): all angles \((k+q_{j,L})/K\), \(0\le k<K,0\le j<L\). This has macroscopic empirical probability converging weakly to Lebesgue, by comparing the \(K\) equal tiles with Riemann sums.

Let \(B_N=K A_N\bmod1\), exactly uniform. The exact cotangent identity
\[
 \sum_{k=0}^{K-1}\cot\big(\pi((k+q)/K-a)\big)=K\cot(\pi(q-Ka))
\]
gives the identical microscopic field of the \(L\)-root base arrays, with \(B_N\) as macro origin and microscopic scale \(L\) (substitute \(a=A_N+z/N\)). At any base origin \(s\) and each fixed bounded rescaled window, the local geometry is \(L(q_{j,L}-s)=(j+1/2-LG(s))/g(s)+O_b(L^{-1})\) uniformly for the nearby indices, by Taylor's theorem and \(g\ge1-b\). For windows crossing the circular cut use periodic lifts, extending \(G(s+1)=G(s)+1\). The pair \((B_N,\{LG(B_N)\})\) tends jointly to two independent uniforms: for the nonzero Fourier mode in the second coordinate, change variable \(u=G(s)\) and use Riemann–Lebesgue for the \(L^1\) integrable test density. Thus the local limit is a random translated lattice of intensity \(g(B)\) conditional on the uniform base origin \(B\). It is conditionally ergodic since the translate is uniform modulo its spacing. The intensity is measurable from the limiting lattice and has mean exactly one. For the base arrays \(H(w)=i\pi(1+b w)\) by the elementary Fourier integral. Componentwise saturation at the base macro origin applies, so their limiting invariant drift is
\[
 D=-\pi b\sin(2\pi B).
\]
It is nonzero almost surely and has variance \(\pi^2 b^2/2\). The identical lifted local field proves the same drift for the \(N\)-root arrays despite their uniform macroscopic empirical law. This explicit example rules out replacing componentwise saturation or local ergodicity by mere absence of mean intensity loss.

**Dependencies and boundaries.** Companion stationary-field tightness, unique centered field and component-Cauchy statement; elementary bounded analytic Fourier coefficient continuity; Aizenman–Warzel arXiv:1312.7769v2 Prop. 2.1 and Thm 5.5. The proof makes no inference about the actual local law of any native fixed map. Finite controls check cotangent folding, quantile geometry, and the analytic characteristic identity, not convergence of the pinned quantum spectrum.
