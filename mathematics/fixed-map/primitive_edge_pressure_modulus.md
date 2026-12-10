# Pressure bounds for the mean translation modulus of the fixed edge

Use the original real phase \(\Phi_\tau\), its normalized two-ended series,
and \(G=S\circ\Phi_g^{\tau/(2\pi)}\) in the
[fixed-strength Hölder proof](literal_primitive_edge_holder_exponent.md).
Write \(h_* = \log\lambda\), \(\phi=\log\|DG|_{E^u}\|\),
and \(P\) for topological pressure of \(G\).
For each fixed actual \(0<|\tau|\le 2\pi 10^{-12}\), the area translation
modulus of any of \(f=\Phi_\tau/\tau,e^{i\Phi_\tau},\cos\Phi_\tau\) satisfies
\[
 \begin{aligned}
 \|f(\cdot+h)-f\|_{L^1}&=O_\tau\bigl(|h|\log(2/|h|)\bigr),\\
 \|f(\cdot+h)-f\|_{L^p}&=O_{\tau,p}(|h|^{\gamma_p}),\qquad
 \gamma_p=\frac{p h_*}{P((p-1)\phi)}<1,\quad 1<p<\infty .
 \end{aligned}
\]
In particular \(f\in H^s\) for every \(s<\gamma_2\), and the hard
Euclidean Fourier cutoff has a quantitative area-mean-square tail:
\[
 \sum_{|k|>K}|\widehat f(k)|^2=O_\tau(K^{-2\gamma_2}),\qquad K\to\infty .
\]
These bounds are for the literal classical symbol at the fixed kick,
not for approximation of long quantum propagators. Neither necessity
nor endpoint Sobolev membership is claimed. These area-mean bounds do
not contradict the topological obstruction to uniform Hölder control.

## Proof

The uniform two-dimensional transverse hyperbolic splitting implies
\(\|DG^n(x)\|\asymp_\tau e^{S_n\phi(x)}\) for all \(n\ge0\), after
absorbing bounded angle and stable-contraction factors.
The [FM-006 cylinder comparison](nonlinear_bracket_pressure.md#2-weighted-endpoint-lemma-and-bracket-norm)
for the area equilibrium of \(-\phi\) applies with comparison
potential \((p-1)\phi\). Indeed on each length-\(n\) cylinder,
the area weight is comparable to \(e^{-S_n\phi}\);
multiplication by \(e^{p S_n\phi}\) gives the weight of the
other Gibbs state times \(e^{nP((p-1)\phi)}\).
Bounded distortion and summation give
\[
 \int\|DG^n(x)\|^p\,dx \le C_{\tau,p}e^{nP((p-1)\phi)} .
\]
This uses the fixed-\(p\) Hölder potential, not any uniform-in-\(p\)
estimate. For \(G^{-n}\) the same integral bound holds, because for
a determinant-one real \(2\times2\) matrix the Euclidean operator norm
of the inverse equals that of the matrix, and area is invariant.

Take either direction \(T=G^{\pm1}\), let \(Q\) be the smooth
forcing in the relevant end of the edge series, and set
\(a_p=P((p-1)\phi)/p\). Translation invariance of area, the line
integral of the derivative along a segment, and Minkowski for
\(p\ge1\) yield
\[
 \|(Q\circ T^n)(\cdot+h)-Q\circ T^n\|_p
 \le \min(2\|Q\|_\infty, C_{\tau,p,Q}|h| e^{na_p}).
\]
The fixed shift of one iterate on the late end only changes a constant.
For \(p=1\), \(a_1=h_*\) since \(P(0)=h_*\); summing the
discounted bounds until \(n=\lfloor\log(1/|h|)/h_*\rfloor\) costs
\(O(|h|\log(2/|h|))\) and the remaining geometric tail costs \(O(|h|)\).
For \(p>1\), FM-006 proves strict convexity of
\(u\mapsto P(u\phi)\) and \(P(-\phi)=0\).
Its secant slope from 0 to \(p-1\) strictly exceeds the slope from
\(-1\) to zero. Hence \(a_p>h_*\). Split the discounted sum at
\(\lfloor\log(1/|h|)/a_p\rfloor\). The growing geometric sum
before the split and decaying tail after the split each cost
\(O(|h|^{h_*/a_p})\). This proves the claimed exponents.
Exponentiation and cosine are Lipschitz as functions of the real
phase and preserve these estimates.

For the Fourier estimate, integrate the squared \(p=2\) translation
bound over a square of side \(2/K\) centered at zero and divide by
its area. The Parseval multiplier on a frequency \(k\) is
\(2(1-\mathrm{sinc}(2\pi k_1/K)\mathrm{sinc}(2\pi k_2/K))\),
where \(\mathrm{sinc}(v)=\sin(v)/v\) with value 1 at zero.
For \(|k|>K\), at least one of the arguments has modulus above
\(2\pi/\sqrt2\), so the multiplier is bounded below by
\(2(1-\sqrt2/(2\pi))>0\). This proves the tail; summing over
dyadic shells gives the subcritical Sobolev conclusion.

Finally, the FM-006 small-coupling expansion says
\(P(\phi)=2h_*+\kappa^2\mathcal V+O(\kappa^3)\) for
\(\kappa=\tau/(2\pi)\). Thus the guaranteed second-moment
regularity index loses only a quadratic amount from 1 as the
coupling tends to zero, unlike the linear deficit in the exact
pointwise exponent near the expanding fixed point. No effective
remainder for this last pressure expansion at argument
\(\phi\) is used here, and it does not certify a decimal
value of \(\gamma_2\) at the pin.

## Sharp gradient budgets for the individual cutoff increments

Let \(\Psi_{[j]}\) be the sum of the first \(j\) terms at each end of the
normalized real phase \(\Psi=\Phi_\tau/\tau\), and let \(e^u(x)\) be
a locally chosen unit vector on the unstable line. Only absolute values
of directions matter. For every fixed finite \(p\ge1\),
\[
 \big\|D(\Psi_{[j+1]}-\Psi_{[j]})(e^u)\big\|_{L^p}
 \asymp_{\tau,p}
 \exp\!\left(j[ P((p-1)\phi)/p-h_*]\right).
\]
In particular the canonical differentiated cutoffs are not Cauchy in
\(L^1\), and their increments have exponentially increasing
\(L^p\) norms for every \(p>1\). This does **not** preclude a weak
derivative of their uniform limit in \(L^1\); derivatives of adjacent
scales can cancel.

For the forward increment the absolute directional derivative is
exactly \(e^{-jh_*+S_j\phi(x)}\) times
\(|DQ_u(e^u)(G^j x)|\). The terminal factor is bounded and is bounded
away from zero on some open set: at the chosen fixed point its
nonzero derivative along the unstable direction follows from the
[sign and Hessian estimate](literal_primitive_edge_holder_exponent.md#a-sign-coherent-unstable-segment).
Restrict to a cylinder in this open set at the terminal end. The
weighted Gibbs comparison used above and mixing of the equilibrium
for \((p-1)\phi\) bound the restricted integral below by a constant
times \(e^{jP((p-1)\phi)}\); this is the same terminal-window
argument as [FM-006, equation (7)](nonlinear_bracket_pressure.md#2-weighted-endpoint-lemma-and-bracket-norm),
with that potential. The full integral gives the upper bound. The
opposite endpoint derivative along \(e^u\) is exponentially small,
since \(G^{-j-1}\) contracts on the unstable line of \(G\).
The reverse triangle inequality for \(p\ge1\) completes the proof.

One can locate the non-vanishing \(L^1\) mass. The pressure derivative at
zero (the mean of \(\phi\) under the measure of maximal entropy) is
strictly greater than \(h_*\), by strict convexity between \(-1\)
and 0. Choose \(0<\delta<P'(0)-h_*\) and put
\(A_j=\{S_j\phi\ge j(h_*+\delta)\}\), with \(P'(0)\) here the
derivative of \(t\mapsto P(t\phi)\) at zero. The same Gibbs bound
at \(p=1\) and Markov's inequality give
\(m(A_j)=O_\tau(e^{-j\delta})\). For small fixed \(q>0\), outside
\(A_j\) we have
\[
 e^{-jh_*}\int_{A_j^c} e^{S_j\phi}\,dm
 \le C_{\tau,q} e^{j[P(-q\phi)-h_*+q(h_*+\delta)]}=O(e^{-c j}).
\]
The strict sign of the exponent follows by differentiating in \(q\)
at zero. The forward terminal factor is bounded, and the backward end
remains negligible on all of the area. Thus an asymptotically
nonzero absolute first moment of each combined directional gradient
increment lies on a set of exponentially small area. This gives
a specific obstruction to summing absolute derivative estimates or
using almost-everywhere differentiability alone in a growing-frequency
quantum approximation. No signed trace statement follows.
