# Positive bandlimited tests with rational Fourier samples, arbitrarily close to the canonical test

**BGS-TRACE-618.** 12 December 2026. This is a fixed-test construction, not a dimension-dependent choice of Fourier weights. It supplies test functions for the exposed-frequency theorem without asserting that any Fourier sample of the original undeformed \(b_*\) is algebraic.

Let \(\phi_0(x)=\exp[-1/(1-x^2)]\) on \((-1,1)\), zero outside. For any even entire \(P\) real on the real axis put
\[
 f=\phi_0 e^P,\qquad I_f=\int f,\qquad
 b_f(x)=|\mathcal F^{-1}f(x)|^2/(2I_f^2).
\]
Then \(b_f\) is nonnegative Schwartz with \(\sup b_f=b_f(0)=1/2\), and
\[
 \widehat b_f(s)=\frac{C_s(f)}{2I_f^2},
 \qquad C_s(f)=\int f(u)f(u+s)\,du.
\]
The Fourier transform is even, smooth, strictly positive on \((-2,2)\), and zero outside that open interval, including the endpoints. Every Schwartz neighborhood of the canonical \(b_*=b_{\phi_0}\) contains such a \(b_f\) with \(\widehat b_f(s)\in\mathbb Q\) for **all** rational \(s\). The same holds near any of these \(b_f\), with simultaneous interpolation into prescribed dense subsets of the real line at any countable list of distinct nonnegative interior abscissae.

**Finite submersion.** Fix distinct \(s_j\in[0,2)\). The derivative of \(\widehat b_f(s)\) under \(P\mapsto P+\varepsilon p\), where \(p\) is a real even polynomial, is
\[
 (2I_f^2)^{-1}\int_{-1}^1 f(u)p(u)
 \big[f(u+s)+f(u-s)-2 C_s(f)/I_f\big]\,du .
\tag{1}
\]
The bracketed rows are even and continuous. They are linearly independent on \((-1,1)\). For a positive \(s\) consider the interior point \(u_0=1-s\). The term \(f(u+s)\) is flat at \(u_0\), positive just to the left, zero just to the right. The only other possible nonanalytic term at this point is \(f(u-(2-s))\) from the complementary shift \(2-s\), flat at \(u_0\) and positive only on its right locally. At \(s=1\) these two terms belong to the same row. All other terms, including the constant normalizations, are analytic in a neighborhood of \(u_0\). In a zero linear combination their analytic sum must have all derivatives zero at \(u_0\), hence vanish on both sides locally. The one-sided terms then force the corresponding coefficients to vanish. Repeat for all positive shifts. At \(s=0\) the remaining row \(2f(u)-2 C_0(f)/I_f\) is nonconstant. This proves independence, including coincidences of opposite knots that would be missed by a simple distinct-endpoints argument.

Even polynomials are dense in the even continuous functions on \([-1,1]\). If a linear combination of (1) vanished on every such polynomial, testing by approximation of that even combination would give its squared norm zero in the positive interior measure \(f(u)\,du\). So the derivative onto these finitely many coordinates has full row rank. Choose finitely many polynomial directions giving an invertible square derivative. The ordinary finite-dimensional inverse function theorem then permits an arbitrarily small change in the last coordinate while keeping all earlier coordinates fixed exactly.

**Countable interpolation.** Enumerate \([0,2)\cap\mathbb Q\) without repetition. Start with \(P_0=0\). At step \(j\), use the submersion on the first \(j\) points to assign the \(j\)-th value to a sufficiently close positive rational, preserving the previous \(j-1\) values. The finite polynomial change can be made so small that
\[
 \sup_{|z|\le j+2}|P_j(z)-P_{j-1}(z)|<\epsilon 2^{-j}.
\]
Thus \(P_j\) converges locally uniformly to a real-even entire function \(P\), and in all derivatives on the real support by Cauchy's estimates. Every assigned value passes to the limit by continuity of the integrals and \(I_f>0\). The function \(b_f\) can be kept in the prescribed Schwartz neighborhood by taking \(\epsilon\) small: on the fixed support the maps from \(P\) to \(f\), and from \(f\) to its autocorrelation and inverse Fourier transform, are continuous in the respective smooth and Schwartz topologies. Starting at another such \(P_0\) or choosing another countable set of abscissae and dense target sets changes nothing.

For each of these fixed rational-sample tests, all the weights \(|\widehat b_f(m/N)|^2\) are rational and positive for \(1\le m<2N\). By the exposed-edge theorem, the **entire** scalar difference of the four-color pair tests at literal coupling is transcendental for every odd \(N\ge3\). The same is true for the restriction \(N<m<2N\). Exact arithmetic independence is not closed under perturbation of real coefficients; this does not transfer transcendence to \(b_*\) by taking a limit. It likewise supplies no nonvanishing asymptotic lower bound.
