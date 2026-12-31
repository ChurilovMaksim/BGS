# Measurable tangent metrics are exactly the classical obstruction to Planck free propagation; a complete nonlinear twist classification

Let \(g\) be an invertible, area-preserving \(C^1\) diffeomorphism of the two-torus, with normalized area \(dx\) and its ordinary tangent coordinates. Assume \(\det Dg=1\). Keep the original centered real Gaussian Planck comb \(H_N\) and its actual one-date law \(\mu\), as in 0dbb27fc and 31159233. For any deterministic unitary quantizations \(U_N\) in the odd Weyl dimensions we explicitly state the dynamical interface:
\[
 \boxed{\quad \lim_{N\to\infty} S_N(U_N^k)
     = \int_{\mathbb T^2}\frac{2\,dx}{\sqrt{2+\|Dg^k(x)\|_F^2}},
                \qquad k\text{ fixed in }\mathbb Z .\quad}                \tag{T}
\]
Here \(S_N\) is the same positive two-ended \(\Phi_N\) aperture of 28a12f7a, and the Frobenius norm is in the given Euclidean tangent chart. This is a fixed-iterate limit, **not** a long uniform Egorov axiom. We do not assume all quantizations of arbitrary \(C^1\) maps satisfy (T). It holds for the actual fixed-coupling kicked map by the physical fixed-lag calculation ed030a9a, for the canonical toral metaplectics by aede675a, and by explicit calculation below for every fixed \(C^2\) real periodic nonlinear twist. Replacing the derivative by the inverse derivative at the inverse basepoint makes no difference to the integrated expression.

**Tangent criterion.** Under (T) the following are equivalent:

* The original \(U_N^m\) and one frozen \(H_N\) have jointly free-Haar/mark normalized mixed star moments in calendar mean absolute error on every deterministically translated interval whose length tends to infinity; equivalently the single positive return condition of 28a12f7a holds, with the full family of distinct affine-clock conjugates and the probability modes proved there.
* On **no invariant base subset of positive area** is there a measurable positive-definite finite \(2\times2\) matrix field \(G_x\) satisfying
\[
                Dg(x)^\top G_{g x}Dg(x)=G_x\qquad\text{a.e.}              \tag{1}
\]
There are no boundedness, smoothness or moment assumptions on \(G\). Equivalently the derivative cocycle is not measurably conjugate to an orthogonal cocycle on any such subset: positive square roots in (1) make \(G_{g x}^{1/2}Dg(x)G_x^{-1/2}\) orthogonal, and reversing this construction gives the metric. After determinant normalization the conjugacy can be taken volume preserving.

**Unconditional nonlinear twists.** For *every* fixed real \(C^2\), one-periodic \(V:\mathbb R\to\mathbb R\), consider the actual closed deterministic diagonal propagator
\[
             U_N e_j=e^{2\pi i N V(j/N)}e_j .
\]
Then the full conclusion above holds **if and only if** the Lebesgue measure of \(\{x:V''(x)=0\}\) is zero. More exactly the mass of the limiting return spectral measure at angular zero is exactly \(|\{V''=0\}|\), even if this set contains no open interval. The corresponding fixed classical twist \((x,p)\mapsto(x,p\pm V'(x))\) is integrable; no positive Lyapunov exponent is needed. A concrete analytic example \(V(x)=\cos(2\pi x)\) has the complete affine and propagator free law with this mark, while its unheated eigenangle point process cannot converge to Sine: all pairs of labels \(j,-j\) have equal phases, leaving at most one extra unpaired label in odd dimension. The stronger explicit arithmetic law for a different fixed parabolic shear is aede675a. These distinctions concern the particular marked statistic, not all possible tests for quantum chaos.

## 1. Identification of the return's central atom by the tangent flow

On the (infinite measure) tangent bundle, set
\[
  \Gamma(x,u)=(g x,Dg(x)u),\qquad \phi(x,u)=e^{-\pi|u|^2/2}
        \in L^2(dx\,du).
\]
The transformation preserves \(dx\,du\) and is invertible almost everywhere, so pullback \(\mathcal K\) is unitary. By the elementary Gaussian integral and determinant one,
\[
 \langle\phi,\mathcal K^k\phi\rangle
   = \int_{\mathbb T^2}\frac{2\,dx}{\sqrt{\det(I+Dg^k(x)^\top Dg^k(x))}}
   = \int_{\mathbb T^2}\frac{2\,dx}{\sqrt{2+\|Dg^k(x)\|_F^2}} .
\]
The fixed-iterate convergence (T) therefore identifies the weak limit of the true normalized quantum return measures: all their Fourier coefficients converge to those of the spectral measure \(\sigma_\phi\) of this Koopman unitary. The quantum measures are positive of bounded total mass, and trigonometric polynomials uniformly approximate continuous angular tests. In particular this is a probability measure, since \(\|\phi\|_2^2=1\). Its atom at zero is \(\|\Pi\phi\|_2^2\), with \(\Pi\) projection onto the invariant \(L^2\) functions, by the spectral theorem. Equivalently it is the Cesàro mean of the real nonnegative displayed correlations.

As in d326133e's origin-only criterion, the Hilbert-space return coefficients are nonnegative in finite size. For clarity, if the limiting measure gives no mass to zero, bound the Fourier sum over **any** shifted length \(L\) interval by one in a fixed arc \(|\theta|\le\delta\) and \(C/(L\delta)\) outside. Portmanteau on the fixed closed arc and then \(\delta\downarrow0\) give uniform vanishing. Conversely if all such positive calendar means vanish, diagonal extraction first at fixed prefix length \(M\), then \(M\to\infty\), forces the limiting positive prefix Cesàro means to vanish; these equal the atom in the limit by dominated convergence of the normalized ordinary exponential sum. Apply the 28a12f7a equivalence, including its true unitary/mark and all affine conclusions. No estimates of a single displaced physical clock are used.

## 2. Finite invariant tangent mass iff a measurable invariant metric exists

We give the full argument because an unbounded fiber may have no finite second moment. There is a nonzero invariant \(L^2(dx\,du)\) function iff there is a \(\Gamma\)-invariant measurable set \(E\) of finite positive volume: take a positive level set of its absolute value, or conversely use the indicator. If there is such an \(E\), \(\phi>0\) everywhere gives \(\langle\phi,1_E\rangle>0\), hence \(\Pi\phi\ne0\). If \(\Pi\phi\ne0\) it is itself a nonzero invariant \(L^2\) function. Thus the central atom does not overlook an invariant component orthogonal to the Gaussian.

Fiberize \(E\). On the positive-area base set \(B=\{x:0<|E_x|<\infty\}\), invariant modulo null sets by volume preservation and Fubini, let \(\rho_x(u)=1_{E_x}(u)/|E_x|\). Then \(\rho_x du\) is a measurable family of absolutely continuous probabilities, and \(\rho_{g x}du=(Dg(x))_*(\rho_x du)\). Define a set in the *dual* tangent plane and a tensor there by
\[
 C_x=\{\xi:|\widehat{\rho_x}(\xi)|\ge1/2\},\qquad
                   G_x=\int_{C_x}\xi\xi^\top\,d\xi .
\]
For each good \(x\), continuity at zero, \(\widehat{\rho_x}(0)=1\) and vanishing at infinity imply \(C_x\) is compact and contains a ball about zero. The vanishing follows for every \(L^1\) density by approximating by smooth compact functions and integrating the approximants by parts. Hence \(G_x\) is finite and positive definite, even if \(\int |u|^2\rho_x\,du=\infty\). The functions involved are jointly measurable by integration of measurable functions; no measurable choice of an optimizing body is needed. The Fourier change of variables yields \(C_{g x}=Dg(x)^{-\top}C_x\). Its Lebesgue Jacobian is one; integrating \(\xi\xi^\top\) shows \(G_{g x}=Dg(x)^{-\top}G_xDg(x)^{-1}\), exactly (1).

Conversely, from (1) on an invariant positive-area subset replace \(G_x\) with \(G_x/\sqrt{\det G_x}\), which preserves (1) since the determinant is orbit invariant. The unit ellipsoid fibers \(E_x=\{u:u^\top G_xu\le1\}\) there, empty elsewhere, are invariant under the tangent map and all have volume \(\pi\) on the base component. Hence \(0<|E|<\infty\). This handles genuinely nonuniform metrics whose eccentricity may vary arbitrarily with \(x\). Together the directions prove the criterion. It is not a classification by Lyapunov exponents alone: both compact rotations and noncompact parabolic shears have zero exponents.

## 3. Direct fixed-iterate quantum proof for every periodic twice-differentiable twist

Use \(e(t)=e^{2\pi i t}\), \(\varphi_N(a)=\sum_z e^{-\pi(a+Nz)^2/(2N)}\), \(\Phi_N(a,b)=\varphi_N(a)\varphi_N(b)\). Conjugating \(W_{a,b}\) by \(U_N^m\), in the ordinary shift convention, multiplies it by the diagonal unit-modulus sequence
\[
   \lambda_a(j)=e\!\left(mN[V(j/N)-V((j+a)/N)]\right).
\]
The opposite convention changes harmless signs. With normalized discrete Fourier coefficients \(\widehat\lambda(\ell)=N^{-1}\sum_j\lambda(j)e(-j\ell/N)\), the Weyl transition has the *same* position index \(a\); an output frequency \(b+\ell\) has squared amplitude \(|\widehat\lambda_a(\ell)|^2\). Thus by exact finite Fourier summation in \(b,\ell\),
\[
 \begin{split}
 S_{m,N}
 &=N^{-1}\sum_{a,b,\ell}\varphi_N(a)^2\varphi_N(b)\varphi_N(b+\ell)
                 |\widehat\lambda_a(\ell)|^2\\
 &=\sum_{a,h}\varphi_N(a)^2|\widehat\varphi_N(h)|^2\,
       N^{-1}\sum_j \lambda_a(j+h)\overline{\lambda_a(j)}.                       \tag{2}
 \end{split}
\]
Indeed the \(b\)-autocorrelation has Fourier expansion \(N\sum_h|\widehat\varphi_N(h)|^2e(h\ell/N)\), and \(|\widehat\lambda|^2\) has exactly the displayed inverse transform. In (2) the phase is a **mixed second difference**, not the much larger first difference. For centered \(|a|,|h|\le D\sqrt N\), fixed \(m,D\),
\[
 mN[V((j+h)/N)-V((j+a+h)/N)-V(j/N)+V((j+a)/N)]
 =-m(ah/N)V''(j/N)+o_{m,D}(1)
\]
uniformly in \(j\), by the integral rectangle formula and uniform continuity of \(V''\) including the periodic seam. This uses no long-time Taylor approximation. Finite Poisson gives exactly
\(\widehat\varphi_N(h)=\sqrt{2/N}\sum_z e^{-2\pi(h+Nz)^2/N}\). Since the other factors are unit magnitude or bounded, the omitted normalized joint Gaussian tail is uniformly \(o_D(1)\). Riemann summation on the torus in \(j/N\) and the two independent \(N^{-1/2}\)-meshes in \((a,h)\), then \(D\to\infty\), gives
\[
 \begin{split}
 s_m
  &=\int_0^1\!dx\int_{\mathbb R^2}2e^{-\pi A^2-4\pi B^2}
                      e(-m A B V''(x))\,dA\,dB\\
  &=\int_0^1(1+m^2 V''(x)^2/4)^{-1/2}\,dx .                                      \tag{3}
 \end{split}
\]
In particular (3) establishes (T) directly with no assumed nonlinear Egorov theorem. Dominated convergence gives \(s_m\to|\{V''=0\}|\) as \(|m|\to\infty\); its Cesàro mean and thus the central atom equal that same number. This proves the iff for every such twist. If \(V\) is even then finite spectral measures at a uniform root are twice an integer point measure plus the single \(j=0\) atom modulo its period. In unfolded fixed windows that lone atom occurs with probability \(O(1/N)\). The class of twice-integer point measures is closed under vague convergence (divide by two and use closure of locally finite counting measures under locally bounded vague convergence). Therefore any local weak limit of the example above is supported on even stacks, not the simple nonempty Sine process. No assertion identifies its full unheated law for arbitrary nonlinear \(V\).

**Direct sources.** 28a12f7a (single positive aperture iff full marked free-Haar law), d326133e (origin-only spectral criterion, reproduced at the interface), ed030a9a for the actual kicked fixed-iterate input, aede675a for the metaplectic comparison, 0dbb27fc/31159233 through the first source for the physical field. No new external scientific theorem beyond explicitly explained Hilbert-space/Fourier facts is used. Neither a universal Egorov theorem for arbitrary quantizations nor unweighted BGS universality follows.
