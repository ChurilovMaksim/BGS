# A complete rational moment/sum-of-squares test for the circular spectral phases

**Registry:** BGS-TRACE-1598.


The full phase logarithmic convolution characterization in `circular_beta2_log_convolution_phase_stability.md` SHA256 `8cf3fb69e8f9680335d64d0b9d536f47eea293621e01ad508079e8e40199463c` admits a hierarchy consisting only of real Hankel positivity tests with **rational reference coefficients**; it is not only a collection of moment consequences. This is a characterization of the abstract admissible material-density laws, not an unconditional moment bound for the actual BGS spectrum.

Use the rescaled logarithmic density \(t=(2/\pi)\log m\), and push the material subprobability \(\mu\) forward to \(\lambda\) by this map. Let \(a_j=\int t^j\lambda(dt)\), \(a_0=1-v\), where \(v\) is the vacuum probability. The scaled reference probability \(p(dt)\) of the real convolution criterion is even, has exponential moments for \(|s|<\pi/2\), and has moment generating function \(\tan s/s\) on this interval: its Fourier transform is \(\tanh\xi/\xi\) from the parent theorem, continued to the strip allowed by its exponential tail. Write \(c_j=\int t^j p(dt)\). All \(c_{2n+1}=0\), and \(c_{2n}=(2n)!b_n\) are positive rational numbers, determined by
\[
 b_0=1,\qquad (2n+1)b_n=\sum_{k=0}^{n-1}b_k b_{n-1-k}\quad(n\ge1).
\]
Indeed \(T(s)=s\sum b_n s^{2n}=\tan s\) satisfies \(T'=1+T^2\). In particular \(c_0=1,c_2=2/3,c_4=16/5,c_6=272/7\).

**Theorem.** A positive material subprobability is Green-admissible if and only if all its absolute polynomial moments exist and the real numbers
\[
 d_j=c_j-\sum_{k=0}^j {j\choose k}a_k c_{j-k}
\]
have \((d_{i+j})_{0\le i,j\le n}\succeq0\) for every finite \(n\ge0\). Equivalently all quadratic forms with **rational** coefficients are nonnegative (after the variable scaling no irrational coefficients enter the tests). Every failing phase with all polynomial moments has a finite rational quadratic witness. This does not claim that finite samples can *decide* admissibility in general, or that unbounded moments of finite BGS spectra converge to these limiting spatial-density moments.

**Necessity.** The nonnegative defect measure \(w=p-p*\lambda\) has mass \(v\). Since \(p*\lambda\le p\) and \(p\) has exponential moments around zero, integrating \(e^{\pm st}\) and dividing by the finite positive reference moment gives \(\int e^{\pm st}\lambda(dt)\le1\) for \(0<s<\pi/2\). All absolute moments then exist. The convolution binomial expansion gives \(d_j=\int t^j w(dt)\); integrating the square of a real polynomial gives the Hankel positivity. Checking rational vectors suffices by density in any fixed finite real dimension.

**Sufficiency.** Assume the moments exist and all the stated matrices are positive. Their diagonal entries give \(d_{2k}\ge0\). In particular every even convolution moment \(\int t^{2k}(p*\lambda)(dt)\le c_{2k}\). For any \(0<s<\pi/2\), monotone convergence with the nonnegative Taylor coefficients of \(\cosh(st)\) yields
\[
  \int\cosh(st)(p*\lambda)(dt)\le\int\cosh(st)p(dt)<\infty .
\]
Thus the finite signed measure \(w=p-p*\lambda\) has an absolute exponential moment: \(\int e^{s|t|}|w|(dt)<\infty\). Polynomials are dense in \(L^2(|w|)\). To see this, if \(f\) in that space annihilates every monomial, the Fourier–Laplace transform of \(f|w|\) is analytic on \(|\Im z|<s/2\) by Cauchy–Schwarz and dominated differentiation on smaller strips. All derivatives at zero vanish, so the transform is zero on the whole real axis by the identity theorem, and Fourier uniqueness gives \(f=0\) almost everywhere. The real-polynomial density follows by taking real parts. The quadratic positivity assumptions exactly say \(\int P(t)^2w(dt)\ge0\) for every real polynomial. Approximate a Borel indicator \(1_B\) by such polynomials in \(L^2(|w|)\): their squares converge to \(1_B\) in \(L^1(|w|)\) by Cauchy–Schwarz. Therefore \(w(B)\ge0\) for every Borel set. This is the exact real criterion \(p*\lambda\le p\), hence the full phase criterion. No moment determinacy hypothesis is tacitly imposed on the input measure; it was forced by the diagonal tests.

**First nontrivial certificate.** At degree one the condition reads
\[
 \begin{pmatrix}v&-a_1\\-a_1&(2/3)v-a_2\end{pmatrix}\succeq0 .
\]
On the original unscaled logarithm, let \(A_j=\int(\log m)^j\mu(dm)\). Then
\[
    A_1^2\le v\big((\pi^2/6)v-A_2\big).
\]
This strengthens the variance-only bound by a drift penalty \(A_1^2/v\) when \(v>0\). Adding indices 2,3,… gives genuinely joint higher-order polynomial positivity tests, not merely separate bounds on moments. The companion Lean module verifies the continuous positive-defect-measure two-moment implication, all-order Hankel positivity for arbitrary continuous or atomic positive defect measures with the required moments, the low exact rational reference moments, and the explicit quartic failing control below. The analytic passage from all moments to phase admissibility above is not thereby formalized.

**Rational finite countercheck.** Give the scaled logarithm \(t=+1,-1\) equal mass \(39/200\) each (vacuum \(61/100\)). Its first five even defect entries, directly from the recurrence and the binomial convolution, are
\[
  d_0=61/100,\quad d_2=1/60,\quad d_4=1/500,\quad d_6=97/140,\quad d_8=16681/900 .
\]
Odd entries vanish. Every degree-three-and-below Hankel quadratic is nonnegative, since reordering by even/odd indices at degree three gives two positive definite two-by-two blocks (both diagonals and determinants are strictly positive). Yet the degree-four integer-coefficient witness \(P(t)=t^4-20t^2\) gives \(d_8-40d_6+400d_4=-52793/6300<0\). Thus the first few exact moment tests need not settle the actual class; the higher-order witness here does so without quadrature or a hidden constant.
