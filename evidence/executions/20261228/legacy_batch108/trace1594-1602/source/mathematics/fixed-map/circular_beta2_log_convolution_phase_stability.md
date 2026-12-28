# A one-dimensional phase criterion, sharp log-density stability, and local total variation

**Registry:** BGS-TRACE-1597.


**Scope.** These are exact conditional consequences and sharp nonnative realizations for the full abstract half-plane Green class of bounded finite-circle Gibbs residuals. Use `circular_beta2_complete_green_phase_realization.md` SHA256 `22df27e552407f5026d83138cc72c6499503419af4071d95f9cb2f9bcd093ec0` for correspondence with deterministic spectra. In particular these conclusions do not prove the missing residual or a vacuum mass estimate for the actual BGS operator. The logarithmic coordinate and classical strip Green/Poisson calculations below do not claim priority.

Let \(\mu\) be the material subprobability on positive densities \(m\), \(\lambda=(\log)_*\mu\) on \(\mathbb R\), \(v=1-\|\mu\|\) the vacuum probability, and \(\mathcal P_\mu=v\,\mathsf S_{2,0}+\int\mathsf S_{2,m}\mu(dm)\). Use \(\widehat f(\xi)=\int e^{i\xi t}f(t)dt\) also for finite measures. Define
\[
  p(x)=\frac{2}{\pi^2}\log\coth(|x|/2),\qquad
  h(\xi)=\frac{2\tanh(\pi\xi/2)}{\pi\xi},\quad h(0)=1 .
\]
Here \(p(0)=+\infty\) as a pointwise kernel; as a density its value there does not matter.

**Theorem.** The following conditions are equivalent:

* \(\int \log|(z+m)/(z-m)|\,\mu(dm)\le\log|(z+1)/(z-1)|\) for all \(\Re z>0,z\ne1\).
* \(p*\lambda\le p\) almost everywhere on the real line, equivalently at every \(x\ne0\).
* The function \(h(\xi)(1-\widehat\lambda(\xi))\) is positive definite.

Moreover, in every such phase
\[
  \left|\int\log m\,\mu(dm)\right|\le v,\qquad
  \int(\log m)^2\,\mu(dm)\le \frac{\pi^2}{6}\,v .                      \tag{1}
\]
The constant \(\pi^2/6\) cannot be lowered, **even among full intensity phases** satisfying both \(\int m\mu(dm)=1\) and \(\int m^{-1}\mu(dm)=1\). For any observation interval \(I\) of fixed length \(L>0\), writing \(V(L)=\mathsf S_{2,1}(\xi(I)=0)\), there are constants depending only on \(L\) such that
\[
  0<c_L v\ \le\ \mathcal P_\mu(\xi(I)=0)-V(L)
        \ \le\ \operatorname{TV}(\mathcal P_\mu|_I,\mathsf S_{2,1}|_I)
        \ \le\ C_L v                                                     \tag{2}
\]
whenever \(v>0\), with equalities at zero when \(v=0\); one can take \(c_L=1-V(L)+L V'(L)>0\). Here TV is the supremum of probability differences over events. In particular one fixed void probability controls all bounded fixed-window statistical discrepancies up to constants, on the full phase class, without uniform second moments.

## 1. Restricting the two-dimensional inequality to real log density is exact

Put \(H=\pi/2\), \(z=e^{s+ir},m=e^t\), \(|r|<H\). The Green kernel takes the form
\[
 K_r(s-t)=\tfrac12\log\frac{\cosh(s-t)+\cos r}{\cosh(s-t)-\cos r}.
\]
At \(r=0\) this is \(K_0(x)=\log\coth(|x|/2)\), integrable with a logarithmic singularity and exponential tails. Green domination implies \(K_0*\lambda\le K_0\) at every \(s\ne0\). Conversely an almost-everywhere bound yields it everywhere away from zero because \(K_0*\lambda\) is lower semicontinuous by Fatou and \(K_0\) continuous there.

For \(0<r<H\), \(K_r\) is harmonic in the strip \((s,r)\), dominated by \(K_0(s)\), and zero at \(r=H\). Its bottom derivative satisfies
\[
 -\partial_r K_r(s)=\frac{\sin r\cosh s}{\sinh^2s+\sin^2r}\,.
\]
These nonnegative densities have total mass \(\pi\) (substitute \(a=\sinh s\)) and converge weakly to \(\pi\delta_0\) as \(r\downarrow0\). In Fourier space harmonicity gives \(\partial_r^2\widehat K_r=\xi^2\widehat K_r\), justified on interior compact \(r\)-intervals by decay and two integrations by parts in \(s\). The lower boundary derivative is \(-\pi\) and the upper boundary value is zero. Consequently
\[
  \widehat K_0(\xi)=\pi\tanh(H|\xi|)/|\xi|,\qquad
  \widehat K_r(\xi)=\widehat K_0(\xi)
                 \frac{\sinh((H-r)|\xi|)}{\sinh(H|\xi|)}
\]
with continuous values at zero. In particular \(p=K_0/(\pi H)\) is an even probability density with transform \(h\) and variance \(\pi^2/6\) by the Taylor series at zero (its exponential tails give all polynomial moments).

For extra precision the multiplier in the second identity is the transform of the **positive** strip Poisson density
\[
 P_r(s)=\frac1\pi\frac{\sin(2r)}{\cosh(2s)-\cos(2r)} .
\]
This can be seen with the same strip Fourier ODE: the formula is \(-\Im\coth(s+ir)/\pi\), hence harmonic inside, vanishes at the top, and converges as a measure to \(\delta_0\) at the bottom. For the latter, its mass is \(1-r/H\) (substitution \(t=\tanh s\), giving the arctangent integral) and the integral outside any neighborhood of zero tends to zero. Therefore \(K_r=P_r*K_0\) by Fourier uniqueness, pointwise since both are continuous and finite for \(0<r<H\). Fubini with nonnegative kernels now extends \(K_0*\lambda\le K_0\) from the central line to every such \(r\), and negative \(r\) follows by evenness. This proves the equivalence with the real condition.

The signed finite measure \(p(x)dx-(p*\lambda)(x)dx\) has transform \(h(1-\widehat\lambda)\). Thus positivity implies positive definiteness; conversely Bochner's theorem and uniqueness of finite-measure Fourier transforms imply positivity from positive definiteness. Equivalently, all finite matrices on rational frequencies built from this continuous function are positive semidefinite (rational frequencies approximate real ones). The class is convex and closed under multiplicative convolution of material densities with vacuum absorbing: in log coordinates positivity gives \(p*\lambda*\kappa\le p*\kappa\le p\).

## 2. Density and observable stability

Since \(p*\lambda\le p\), its second moment is at most that of \(p\). By Tonelli and symmetry, the inner integral \(\int(x+t)^2p(x)dx=\pi^2/6+t^2\), giving the second bound of (1). For \(0<a<1\), integrate \(e^{\pm ax}\) against the same domination: these integrals for \(p\) are finite and positive by the exact exponential tails; the factors divide out to give \(\int e^{\pm at}\lambda(dt)\le1\). Fatou as \(a\uparrow1\) yields \(\int e^{\pm t}\lambda(dt)\le1\); then \(1\pm t\le e^{\pm t}\) yields the first bound of (1).

For the upper bound in (2), put \(Q_s=\mathsf S_{2,e^s}|_I\), a probability measure on configurations in the fixed interval. It is twice differentiable in variation norm near \(s=0\). To see this, the sine kernel \(K_m(x,y)=\sin(\pi m(x-y))/(\pi(x-y))\), with value \(m\) on the diagonal, is entire in complex \(m\) and uniformly bounded in absolute value by some \(B\) on \(I^2\) and each compact complex \(m\)-set. The Janossy (exactly-\(n\)-labels) density on unordered positions with reference \(dx^n/n!\) is
\[
 j_n(m;\mathbf x)=\sum_{k\ge0}\frac{(-1)^k}{k!}
      \int_{I^k}\det K_m[\mathbf x,\mathbf y]\,d\mathbf y .
\]
At positive real \(m\) this is the usual determinant inclusion–exclusion: the sine process has finite exponential count moments on bounded \(I\) by its Hadamard correlation bound. Defining the displayed series at complex \(m\), the sum of absolute masses over \(n,k\) is bounded by
\(\sum_{d\ge0}(2LB)^d d^{d/2}/d!<\infty\) (use \(d=n+k\) and Hadamard). Thus it is a locally uniformly convergent series of entire finite complex measures in variation norm (each term's coordinate integral and derivatives are justified by the same compact complex bounds or Cauchy's formula). Compose with \(m=e^s\); at \(s=0\) there is a finite signed derivative \(Q'_0\) and
\[
 \|Q_s-Q_0-sQ'_0\|_{\rm var}\le C_L s^2\qquad(s\in\mathbb R).
\]
This follows from the uniform second derivative for \(|s|\le1\), and from variation bounded by 2 for the difference of real probability measures plus \(|s|\|Q'_0\|_{\rm var}\) when \(|s|\ge1\). Integrate this inequality with \(\lambda\), take out the mean linear term using (1), and add \(v(\delta_{\varnothing}-Q_0)\). This proves the asserted upper bound.

For the lower bound recall the elementary strict convexity of the unit-sine interval void \(V\) (see also `circular_beta2_one_void_neighbor_harnack_selection.md`, SHA256 `de59d1d10989ae24a5d7c756ffa3e12aaafd37b728fc8c52b54de8fc52633969`, §1). For a stationary point process the decrease \(V(t)-V(t+d)\) is nonincreasing in \(t\): it is the probability a fixed interval of length \(d\) contains a point and its adjacent interval of length \(t\) is empty. Hence \(V\) is convex. Here it is real analytic by the same Fredholm series and sine scaling, not affine since \(V(0)=1\), \(V'(0)=-1\) by the bounded two-point intensity and unit intensity, and \(V\ge0\) for all lengths. A convex analytic nonaffine function has no affine open subinterval, so is strictly convex, with \(c_L=1-V(L)+LV'(L)>0\). Its tangent at \(m=1\) gives \(V(mL)\ge V(L)+LV'(L)(m-1)\). For \(m=0\) the remainder is exactly \(c_L\). Integrate over the probability completing \(\mu\) by vacuum; the tangent contribution \(LV'(L)(\int m\,d\mu-1)\) is nonnegative, since \(V'\le0\) and \(\int m\,d\mu\le1\). This proves the void lower bound, which in turn is bounded by total variation. In particular no \(o(v)\) uniform upper bound is possible once full-mean examples with \(v\downarrow0\) are supplied.

## 3. Explicit admissible semigroup saturating the logarithmic variance constant

Define \(r(\xi)=h(\xi)^{-1}=(\pi\xi/2)\coth(\pi\xi/2)\), \(r(0)=1\). One has
\[
      r(\xi)=1+2\sum_{n\ge1}\frac{\xi^2}{4n^2+\xi^2}.
\]
For instance, take the Fourier series on \([-\pi,\pi]\) of \(\cosh(a(\pi-|x|))\): the coefficient of \(e^{inx}\) is \(a\sinh(\pi a)/(\pi(a^2+n^2))\) by direct integration. Evaluate at zero and set \(a=|\xi|/2\). Absolute convergence justifies the substitution. For \(t>0\) form independent compound Poisson variables, one for each \(n\ge1\), with mean number of jumps \(2t\) and symmetric Laplace jump density \(n e^{-2n|x|}\) (variance \(1/(2n^2)\)). Their centered partial sums converge in \(L^2\) to \(X_t\) because the variances sum to \(t\pi^2/6\). The characteristic function of its subprobability law \(\lambda_t=e^{-t}\operatorname{Law}(X_t)\) is
\[
   \widehat\lambda_t(\xi)=e^{-t r(\xi)}.
\]
These are a convolution semigroup; no pathwise common coupling in \(t\) is needed. The transform
\(h(\xi)(1-e^{-tr(\xi)})=\int_0^t e^{-a r(\xi)}da\) is positive definite, being the integral of characteristic functions of positive subprobabilities, so every \(\lambda_t\) is Green-admissible by §1.

For every \(|q|<2\),
\[
     \int e^{q x}\lambda_t(dx)
       =\exp[-t (\pi q/2)\cot(\pi q/2)]
\]
with continuous interpretation at zero. Indeed each Laplace jump has moment \(4n^2/(4n^2-q^2)\), and multiplying the compound Poisson moments gives the series in the exponent by the same meromorphic identity at imaginary argument. Passing to the \(L^2\) sum is legitimate: any slightly larger \(|q|<q'<2\) bounds a power greater than one of all the partial-sum exponentials in expectation, so uniform integrability holds. For \(|q|\ge2\) the first compound Poisson already has infinite such moment when \(t>0\). Thus each \(\mu_t=(\exp)_*\lambda_t\) has full limiting intensity and full inverse material moment, all positive subquadratic material moments finite, and vacuum \(1-e^{-t}\). These moment assertions are for the limiting density, not uniform finite-array unbounded counts. Finally
\[
 \frac{\int(\log m)^2\mu_t(dm)}{1-e^{-t}}
   =\frac{t e^{-t}}{1-e^{-t}}\frac{\pi^2}{6}
     \longrightarrow\frac{\pi^2}{6}\qquad(t\downarrow0).
\]
This proves the sharp constant and, via the full phase theorem, supplies deterministic bounded-residual approximants. Matching the genuine short traces for these approximants can be done by the separate universal guard theorem, not by attributing these laws to the genuine dynamics.
