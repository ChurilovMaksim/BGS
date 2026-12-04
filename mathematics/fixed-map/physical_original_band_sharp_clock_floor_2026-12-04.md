# Sharp interpolation floor for the original full-band BGS pair witness

4 December 2026. Exact analytic positive decomposition, certified for the specific smooth bump in the fixed-\(\tau\) BGS pair witness by reproducible interval checks below. It gives a sharp floor for the actual unchanged spectrum at every odd dimension and an exact positive breakdown of its departure from the floor. It does not compare the actual excess to the CUE excess. This is about the original whole support \((0,2)\), not the post-only weight supported strictly inside \((1,2)\).

## 1. The general interpolation identity

Normalize Fourier by \(f(x)=\int_{\mathbb R} w(t)e^{2\pi ixt}dt\). Let \(w\) be even, smooth, with support \([-2,2]\), and put \(g(u)=w(1+u)\) on \(0\le u\le1\). Define
\[
 C_2(x)=\int_0^1g''(u)\cos(2\pi xu)du,\qquad
 q(x)=2\left({\sin\pi x\over \pi x}\right)^2 C_2(x),\qquad H=f-q.
\]
The two certificate conditions are \(C_2(x)\ge0\) for real \(x\), and
\[
 G(t)=w(t)-w(2-t)+2w(1+t)+2w'(1)(1-t)\ge0,\qquad 0\le t\le1.
\]
They are not assumed for every nonnegative \(w\).

The Fourier transform of \(q\) is
\[
 \widehat q(\xi)=\int_{-1}^1 (1-|\xi-u|)_+\,g''(|u|)\,du.
\]
For \(1\le \xi\le2\) the integral is \(\int_{\xi-1}^1(u-\xi+1)g''(u)du=g(\xi-1)=w(\xi)\), since \(g(1)=g'(1)=0\). For \(0\le\xi\le1\), split at \(0,\xi\), integrate each linear coefficient, and obtain \(\widehat q(\xi)=g(1-\xi)-2g(\xi)-2(1-\xi)g'(0)\). Thus \(\widehat H=G(|\xi|)\) on \(|\xi|\le1\) and zero outside, with \(G(1)=0\). At the diagonal \(q(0)=-2w'(1)\), and \(q(n)=0\) for every nonzero integer \(n\).

For an arbitrary \(N\)-point spectrum with unfolded phases \(x_i\) on the length-\(N\) circle and \(p_m=\sum_i e^{2\pi i m x_i/N}\), Fourier expansion of periodized \(f,H\) gives the finite exact identity
\[
\boxed{\displaystyle
{1\over N^2}\sum_{m\ge1} w(m/N)|p_m|^2-w(1)
 = {1\over N^2}\sum_{m=1}^{N-1}G(m/N)|p_m|^2
   +{1\over 2N}\sum_{i\ne j}\sum_{\ell\in\mathbb Z}q(x_i-x_j+\ell N).}
\]
Both kernels periodize absolutely: \(f\) is Schwartz and \(q=O((1+|x|)^{-4})\) by two integrations by parts in \(C_2\). Their periodic Fourier series are finite. The constant is \( [G(0)+q(0)-w(0)]/2=w(1)\), and no periodic diagonal translates survive except the zero translate. No simplicity or probabilistic hypothesis enters.

Under both certificate conditions the two sums are nonnegative, so the floor is \(w(1)\). The rotated \(N\)-clock attains it exactly because \(w(2)=0\). If \(C_2>0\) on the real line, then equality forces every pair difference to be a nonzero integer mod \(N\); all \(N\) labels occupy different sites of one rotated clock. These statements apply to the actual physical \(U_N\) at the literal pin. For example its no-exact-scalar-power theorem implies strictness for odd \(N\ge3\) with \(N\ne7\) (the one-point spectrum at \(N=1\) is a clock), and the known nonzero \(p_1\) gives the actual explicit lower \(G(1/N)|p_1|^2/N^2\) on its excess. This is NOT an order-one gap to the CUE answer. The exact structure isolates both a pre-Heisenberg nonnegative trace cost and a local mismatch-to-integer nonnegative pair cost for this particular witness.

As another geometric consequence, if this one weighted statistic approaches the floor along any sequence, the mean absolute difference of nearest-neighbor unfolded spacings from 1 tends to zero with \(O(\sqrt{\mathrm{excess}})\) modulus. In fact \(q(d)\gtrsim(1-d)^2\) on \(0\le d\le1\) by continuity, \(C_2>0\), and the quadratic vanishing at 1. The sum over level-centered nearest gaps is included in the ordered pair penalty (use the periodic lifted cyclic neighbor; for \(N=2\) the two terms remain distinct ordered pairs). The average \((1-d)_+\) is thus bounded by Cauchy–Schwarz, and equals the average \((d-1)_+\) because the spacings sum to \(N\). No uniform estimate of the actual excess is used. By contrast the finite Haar CUE expectation has a limit strictly above \(w(1)\): the first nonnegative term in the exact decomposition has expectation tending to \(\int_0^1 tG(t)dt>0\).

## 2. Certifying the specific BGS bump

The [stated BGS pair witness](../../record/remaining_breakthrough_task_20261021.md) is \(w(t)=(\phi*\phi)(t)^2/(4I^4)\), \(I=\int_{-1}^1\phi\), \(\phi(x)=\exp(-1/(1-x^2))\) on \(|x|<1\) and zero otherwise. The checks use the *raw* \(\widetilde w=(\phi*\phi)^2\); all signs survive the positive normalization. Approximate normalized values, not used for proof, are \(w(1)\simeq0.00737914\) and the CUE reference \(\int_0^2w(t)\min(t,1)dt\simeq0.0206291\).

Write \(b=2-t\) and \(c\) for \(\phi*\phi\). Changing variables gives the exact integral for \(0<b\le2\),
\[
 c(2-b)=b\int_0^1\exp\left[-{x^{-1}+(1-x)^{-1}\over 2b}
   -{1\over 2(2-bx)}-{1\over2(2-b(1-x))}\right]dx.
\]
This also proves controlled differentiability near the right endpoint. The formula is holomorphic in a disk \(|z-b|\le\alpha b\) if \(0<\alpha<1\), \(b(1+\alpha)<2\). There \(\Re(1/z)\ge1/(b(1+\alpha))\), the two other reciprocals have positive real parts, and \(x^{-1}+(1-x)^{-1}\ge4\). Cauchy's estimate with \(\widetilde w=c^2\) implies
\[
 \left|\widetilde w^{(j)}(2-b)\right|\le {j!(1+\alpha)^2\over\alpha^j}\,
 b^{\,2-j}\exp\left(-{4\over(1+\alpha)b}\right).
\]
With \(\alpha=.85\) on \(0<b\le1\), maximize \(b^{2-j}e^{-\gamma/b}\) at an endpoint or at \(\gamma/(j-2)\) if it lies inside. For \(j=2,3,4,5,6\), safe bounds are \(1.1,4,19,124,1500\). Also for \(b<.055\) each derivative through order five is less than \(10^{-10}\). With \(\alpha=.6\) and \(b\in[.83,1.17]\) the fifth derivative is less than 341. Globally on the real line, \(|\widetilde w'|\le8/e^4\): use \(\|\phi*\phi\|_\infty\le2/e^2\), \(\|\phi'*\phi\|_\infty\le(2/e)(1/e)\), and the product rule. Also \(\|\phi'\|_\infty\le8/e^2\) (maximize \(r^2e^{-r}\) for \(r\ge1\)), so \(\|c''\|_\infty\le\|\phi'\|_1\|\phi'\|_\infty\le16/e^3\). It follows that \(\|\widetilde w''\|_\infty\le8/e^4+64/e^5<.58\), and consequently \(\|G''\|_\infty<2.32\).

The finite interval checks below verify these inequalities with room:
- \(-\widetilde w'''(1)>.0603\);
- composite midpoint sum of \(|\widetilde w^{(5)}(1+u)|\) for 500 cells is \(<.611\); the analogous midpoint sum of \(u|\widetilde w''(1+u)|\) is \(<.001148\);
- composite Simpson sum (200 cells) for \(\widetilde C_2(x)\) is \(>.000098\) at every grid \(x=j/40\), \(0\le j\le160\);
- \(\widetilde w'''(t)<-.0137\) at the \(.01\)-mesh on [.83,1.17];
- raw \(G(t)>.000096\) at the \(.01\)-mesh on [0,.83].

Extend these checks without further numerical assumptions. For a Lipschitz integrand of constant \(M\), midpoint integral error on \(n\) cells is at most \(M/(4n)\). Thus \(\|\widetilde w^{(5)}\|_{L^1([1,2])}<.611+1500/2000<1.361\), and \(|\widetilde C_2''|<(2\pi)^2(.001148+5.1/2000)<.147\). For \(k=2\pi x\), three integrations by parts give
\[
 \widetilde C_2(x)={-\widetilde w'''(1)+k^{-1}\int_0^1\widetilde w^{(5)}(1+u)\sin(ku)\,du\over k^2}.
\]
The numerator is positive at every \(x\ge4\) by the first two checks. For \(0\le x\le4\), the fourth \(u\)-derivative of the Simpson integrand has absolute value \(<900000\) by the derivative bounds (use \(|k|<26\) in the binomial derivative formula). Composite Simpson error is \(<900000/(180\cdot 200^4)<3.2\cdot10^{-6}\), and linear interpolation between \(x\)-nodes costs \(<.147/(8\cdot40^2)<.0000115\). This establishes \(C_2>0\) everywhere. For the raw \(G\) on [0,.83], linear interpolation costs \(<2.32/(8\cdot100^2)=.000029\). On [.83,1], put \(h=1-t\); the Taylor integral formula gives
\[
 \widetilde w(1-h)-\widetilde w(1+h)+2 h\,\widetilde w'(1)
 =-\tfrac12\int_0^h(h-u)^2\big(\widetilde w'''(1-u)+\widetilde w'''(1+u)\big)\,du .
\]
Linear interpolation of the third derivative with the fifth-derivative bound keeps it strictly negative since \(341/(8\cdot100^2)<.00427<.0137\). Thus \(G(t)>0\) for \(t<1\) and \(G(1)=0\).

## 3. Validation details for the replay

The code below uses IEEE-754 binary64 with interval padding \(2^{-50}\operatorname{abs}(\mathrm{endpoint})+10^{-300}\) at every binary operation and scalar rational conversion, which exceeds binary64 endpoint rounding under round-to-nearest; exact rational bisection in BigInt certifies the tabulated 12-point Legendre nodes and weights first. The exponential and cosine are certified scaled Taylor series, not assumed from library trigonometric accuracy. For the exponential the initial absolute Taylor remainder on \(|S/128|\le71/128\) after degree 18 is \(<10^{-21}\), then square seven times. For \(S\ge70\) the upper \(5\,10^{-31}\) suffices. For the cosine the degree-36 remainder at \(|\theta|\le\pi\) is \(<10^{-23}\). The rational angular grid reduces modulo one by integer remainder before conversion.

The quadrature for \(c\) uses symmetry, the interval \(x\in[.005,.5]\), geometric panels with left endpoint \(A\) and length \(h\le A/8\), and the 12-point Gaussian rule on each. The transformed integrand has modulus at most 1 on each complex \(x\)-disk of radius \(A/2\) about the true panel center, with all real \(b\in[.055,2]\) for the \(j=0\) check, and on the joint complex \(b\)-disk \(|z-b|\le.15b\) for derivative checks \(b\le1.17\). Indeed \(\Re(zx),\Re(z(1-x))>0\) by the disk ratio, and both real parts are \(<2\); in the real \(b\le2\) case the same follows directly from \(0<\Re x<1\). Consequently each reciprocal of \(zx(2-zx)\) and the reflected counterpart has positive real part using the partial fractions in the integral. Taylor expansion at the panel center and exactness through degree 23 bound the panel error by \(2h(1/8)^{24}/(1-1/8)\); the bounded multipliers \(2z\) and total length keep it \(<10^{-20}\). The omitted endpoint pieces are exponentially smaller: on real x≤.005 the first exponent supplies at least \(1/(2\,b(1+\alpha)x)\) in real decay, with \(b(1+\alpha)\le2\). Use error \(10^{-19}\) for \(c\) uniformly, and Cauchy bounds \(10^{-19}/(.149b)^j\) for its Taylor coefficients. The arithmetic recurrence in the replay handles the remaining finite errors. The global analytic tail above handles \(b<.055\).

The 12-point Gaussian rule used here is the classical Legendre rule: the distinct roots in \((-1,1)\) have positive weights \(2/[(1-x_j^2)P_{12}'(x_j)^2]\) and integrate all degree ≤23. For example this follows by integrating the cardinal polynomials at the roots, applying Legendre orthogonality after dividing arbitrary degree-≤23 polynomials by \(P_{12}\), and computing the cardinal integral by the Legendre recurrence / Christoffel–Darboux identity. The first replay certifies the displayed node and weight enclosures without needing floating-point root finding.

Run the [self-contained replay](../../computations/verification/physical_original_band_sharp_clock_floor_replay_2026-12-04.js) with Node.js (no packages). The same checks passed in V8; example second output: midpoint fifth-derivative upper 0.610322503443187, weighted second-derivative upper 0.00114703078508053, cosine-grid lower 0.00009819941173457, third-derivative-grid upper -0.01375751196732045, Fourier residual-grid lower 0.00009610644249747.

```sh
node computations/verification/physical_original_band_sharp_clock_floor_replay_2026-12-04.js
```
