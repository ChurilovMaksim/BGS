# The over-Planck porosity threshold: no mixed slow-block condition is needed on one sufficiently fine shore

In the setting of the final nonseparable anisotropic theorem e65e7037, suppose only the output set has first-direction porosity on scales \(h^\sigma\) to \(1\), now with fixed \(\sigma>1\). The smooth compactly supported phase has a uniformly invertible full mixed Hessian, but **no** hypothesis on the complementary block and no porosity hypothesis on the other shore is required. Then there is a uniform \(C h^\beta\) operator norm gain for some \(\beta>0\). The same holds for fine porosity on the input side by taking adjoints. This completes the qualitative threshold of the sharp linear pivot obstruction: in the sub-Planck resolution regime \(1/2<\sigma\le1\), a singular slow pivot can destroy all power gain (including the endpoint \(\sigma=1\)); at finer holes \(\sigma>1\) even one shore suffices. For \(1/2<\sigma\le1\) the positive nonseparable theorem is unchanged. This analytic observation does not supply such fine actual quantum support for any native stopped history.

## 1. Uniform fine-fibre density loss

The assumed anisotropic box hole implies ordinary one-dimensional porosity of each fixed slow-coordinate fibre, because the fast interval of its empty box lies on the queried line. For every interval of fast length \(h\) and every fixed slow coordinate \(x_s\), this gives
\[
 |X_h(x_s)\cap I|\le C h^{1+\gamma(\sigma-1)}
\tag{1}
\]
with some fixed \(\gamma>0\) depending only on porosity. Indeed choose a large fixed subdivision integer \(M\) so at least one of its \(M\) equal children lies in a porosity hole in the central subinterval of any parent, valid until the parent length approaches a fixed multiple of \(h^\sigma\). Recursing on retained children starting at length \(h\) gives a relative total length at most \((1-1/M)^J\), \(J\ge(\sigma-1)\log(1/h)/\log M-O(1)\). This yields (1) uniformly in all starting intervals and transverse fibres. No porosity under change of foliations is assumed.

## 2. A one-dimensional reproducing bound and actual high-frequency remainder

Let \(P_h\) be a smooth fast-variable frequency cutoff with Fourier support in \(|\xi_1|\le C_0/h\) and equal to one on a slightly smaller interval. For any fast-bandlimited function \(g=P_h f\) (in each slow fibre), insert a second cutoff equal to one on its Fourier support. Its reproducing kernel is \(h^{-1}k(t/h)\) for a fixed Schwartz function \(k\). Cauchy–Schwarz gives
\[
 |g(x_1,x_s)|^2
       \le C\int h^{-1}|k((x_1-t)/h)|\,|g(t,x_s)|^2\,dt .
\]
Integrate over the porous fast fibres and use (1) on intervals of length \(h\) measured from \(t\), summing the arbitrarily decaying kernel suprema. Fubini gives
\[
               \|\mathbf1_{X_h}g\|_2^2
                 \le C h^{\gamma(\sigma-1)}\|g\|_2^2.
\tag{2}
\]
Fixed-multiple support cutoffs in the transverse variables do not change this argument.

For the actual FIO \(T_h\) of e65e7037, the fast semiclassical output momentum is confined to a fixed bounded range up to arbitrary-power operator norm, since \(\partial_{x_1}\Phi\) is uniformly bounded on the compact support. Explicitly take the partial semiclassical Fourier transform in \(x_1\) of its kernel. For \(|\tau|>C_0/2\) beyond a sufficiently large phase derivative bound, the derivative of \(\Phi-\tau x_1\) in \(x_1\) has absolute value at least \(|\tau|/2\). Integrate by parts \(M_0\) times on the compact support. Including the semiclassical normalizations, the resulting kernel is bounded by
\(C_{M_0}h^{M_0-(d+1)/2}(1+|\tau|)^{-M_0}\).
This is an arbitrary-power Hilbert–Schmidt bound after integration in \(\tau,x_s,y\), hence \(\|(I-P_h)T_h\|=O(h^\infty)\) when the multiplier equals one on the bounded phase momentum range. It holds for arbitrary \(L^2\) input, not a phase-averaged one. The uniform \(L^2\) norm of \(T_h\) follows from the full mixed Hessian lower bound on finite small product patches, using the ordinary nonstationary \(TT^*\) estimate. Combining it with (2) for the bandlimited component proves the new gain, of order \(h^{\gamma(\sigma-1)/2}\) in operator norm.

## 3. Sharp endpoint distinction for constant bilinear phases

If \(A\) is invertible but its slow-slow principal block \(B\) is singular, then \((A^{-T})_{11}=0\). For any \(1/2<\sigma<1\), the thin-box counterexample in e65e7037 captured asymptotically all the transformed mass via fast output width \(h\ll h^\sigma\) and slow output width \(h^{1-\sigma}\ll1\). At the endpoint \(\sigma=1\), choose the same normalized product input with fast scale \(h\) and fixed slow scale. In the rescaled Fourier momentum variables \((\xi_1,\xi_s/h)\) its density is fixed with positive mass on every sufficiently small rectangle about zero (choose the fixed factors with nonzero Fourier transforms at zero). Since the fast output \(x_1=(A^{-T}\xi)_1\) depends only on \(\xi_s\), on a sufficiently small fixed rescaled rectangle the output fast coordinate lies in the prescribed thin width \(\gamma_0 h\), and all slow coordinates lie within the fixed bounded slow box. Such a rectangle has positive reference mass independent of \(h\), so no \(h^\beta\) bound with \(\beta>0\) is possible even at \(\sigma=1\). The allowed thin sets are porous at scales down to \(h\) with a small fixed porosity constant. The eigenvalue/phase map being smooth and nondegenerate alone does not remove this obstruction.

For \(\sigma>1\), by contrast, §1–2 gives a positive power from sub-Planck fast holes without matching. This threshold concerns the abstract operator class, not an assertion that the native adaptive packet construction can produce ordinary fast directional support localization at \(h^\sigma<h\). Indeed establishing sufficiently fine localization is a separate dynamical issue. This adds the endpoint classification and clarifies the exact scope of the nonseparable result without changing its frozen final claim.
