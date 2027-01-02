# Infinitely many rigorously selected regular-polygon phases in the doubly critical circular gas

Take the diagonal-replaced log-circle variational functional \(F_c\) of ac1a6b4d, with finite diagonal value \(c=C_s\). For each integer \(k\ge2\) there is an explicit nonempty open interval
\[
 c_k^-< 1-\log k<c_k^+                                                        \tag{1}
\]
on which the **unique maximizing measure modulo rotation** is the uniform law on the full regular \(k\)-gon. Its maximum is \((\log k+c)/k\). In the actual tilted circular beta ensembles of that source at these fields, the empirical measure approaches this orbit, the unmodified normalized pair band tends in probability to \(1/k\), and the \(k\) equal positive-mass clusters have the semicircular inner profile proved there. There is a genuine phase interval for *each* integer \(k\), not just an interpolation of the cases one and two. The indicated intervals are sufficient; no full diagram for the gaps between them is assumed.

With \(A(t)=e^{-t}/(1-e^{-t})^2\), the endpoints may be taken to be
\[
 c_k^+=1-\log k+\sum_{j=1}^\infty\frac{\zeta(2j+1)}{k^{2j}},
 \qquad c_k^-=1-\log k-\int_0^\infty A(t)[t-2k\tanh(t/(2k))]dt .       \tag{2}
\]
As \(k\to\infty\) the upper and lower margins about the displayed center are respectively \((\zeta(3)+o(1))/k^2\) and \((\zeta(3)/2+o(1))/k^2\). The phase statements first fix \(k\) and then let particle number tend to infinity; they do not supply a uniform growing-\(k_N\) Gibbs LDP.

## An explicit negative-Fourier majorant with exact off-diagonal contacts

Use radians \(\vartheta=2\pi(\theta-\phi)\) and \(u=\cos\vartheta\). Off the diagonal the interaction is \(f(u)=\tfrac12\log(2(1-u))\). Set
\[
 \Omega_k(u)=\frac{1-T_k(u)}{1-u}
   =\left|\sum_{j=0}^{k-1}e^{ij\vartheta}\right|^2
   =\sum_{|m|<k}(k-|m|)e^{im\vartheta},
\]
with value \(k^2\) at 1. Its zero set on the circle comprises exactly the nontrivial \(k\)-th roots. For \(0<r<1\) put \(a=(r+r^{-1})/2\),
\[
 P_r(u)=\frac{1-r^2}{1-2ru+r^2},\qquad
 B_r(u)=P_r(u)[1-\Omega_k(u)/\Omega_k(a)] .
\]
Since the bracket vanishes at \(u=a\), \(B_r\) is a polynomial of degree at most \(k-2\). All its nonnegative-index Fourier coefficients are nonnegative: for \(j\ge0\),
\[
 \widehat B_r(j)=r^j-\Omega_k(a)^{-1}
                  \sum_{|m|<k}(k-|m|)r^{|j-m|}\ge0 .
\]
Indeed \(\Omega_k(a)=\sum_{|m|<k}(k-|m|)r^{-m}\), and \(r^{|j-m|}\le r^{j-m}\); for \(j\ge k-1\) equality holds termwise. Define
\[
 H_0(u)=-\tfrac12\int_0^1(B_r(u)-1)\,dr/r,\qquad
 I_k(u)=\tfrac12\int_0^1 P_r(u)\,dr/[r\Omega_k(a)]\quad (u<1).
\]
The former is again a polynomial of degree at most \(k-2\), with nonpositive nonzero Fourier coefficients. For fixed \(k\), near zero the integrand in its numerator is \(O_k(r)\) uniformly; near one the coefficients of \(B_r\) are bounded by one and vanish beyond \(k-2\). The latter integral is finite and strictly increasing in \(u<1\); integrability at zero uses \(\Omega_k(a)\asymp r^{1-k}\). The Poisson Fourier integral \(f(u)=-\frac12\int_0^1(P_r(u)-1)dr/r\) holds for \(u<1\), by first ending at radius \(R<1\) then letting \(R\uparrow1\). Hence
\[
                         H_0(u)-f(u)=\Omega_k(u)I_k(u).
\]
For \(-I_k(-1)<b<0\), use the majorant \(H=H_0+b\Omega_k\) and take \(c=H(1)\). On all off-diagonal points \(H-f\ge[I_k(-1)+b]\Omega_k\), leaving equality only at the stated grid differences. At the diagonal the prescribed value is exactly \(c\). Every one of \(\widehat H(j)\), \(1\le j\le k-1\), is strictly negative. Therefore for a circle probability \(\mu\),
\[
 F_c(\mu)\le\iint H(\cos(2\pi(\theta-\phi)))d\mu^2
         =\widehat H(0)+2\sum_{j=1}^{k-1}\widehat H(j)|\widehat\mu(j)|^2
         \le\widehat H(0).                                                \tag{3}
\]
The uniform regular \(k\)-gon meets every equality. Conversely equality in the majorant forces all distinct pair differences into those finitely many roots, almost surely for \(\mu\otimes\mu\). By Fubini, \(\mu\) is concentrated upon one shifted \(k\)-grid. Its vanished Fourier coefficients at \(1,\ldots,k-1\) force equal weights at all its sites by the finite Fourier inversion. The value in the statement follows from \(\prod_{j=1}^{k-1}|1-e^{2\pi i j/k}|=k\).

Quantitatively there is \(b_{k,c}>0\) such that
\[
 M_c-F_c(\mu)\ge b_{k,c}
    \left[\sum_{j=1}^{k-1}|\widehat\mu(j)|^2+1-|\widehat\mu(k)|^2\right].
                                                                            \tag{4}
\]
Indeed \(1-\cos(k\vartheta)=(1-u)\Omega_k(u)\le2\Omega_k(u)\), zero on the diagonal, so the off-diagonal slack and (3) pay the whole right side. Hence the distance in turn-Wasserstein \(W_1\) to the orbit of uniform regular \(k\)-gons is bounded by \(C_{k,c}\sqrt{M_c-F_c(\mu)}\). For nonzero \(\widehat\mu(k)\) take the rotation determined by its phase (use \(\widehat\mu(j)=\int e^{2\pi i j\theta}d\mu\)). The average squared distance to the nearest grid site is at most \(C k^{-2}(1-|\widehat\mu(k)|)\) by the circular cosine gap. Project to those sites. The Fourier coefficients of the projected weights for \(j<k\) change by at most \(2\pi j\) times the average movement; finite Fourier inversion then bounds total variation to the equal grid weights by \(C_{k,c}\sqrt{M_c-F_c(\mu)}\). If the kth coefficient vanishes, the claim follows from (4) and bounded circular diameter. In particular the tilted ensemble's LDP penalizes a fixed macroscopic distance from this orbit exponentially in \(N^2\).

## Endpoints and their exact centers

Here \(c_k^+=H_0(1)\), \(c_k^-=H_0(1)-k^2 I_k(-1)\). The discrete regular grid averages any polynomial of trigonometric degree \(<k\) exactly. Since \(H_0\) coincides with \(f\) on all nontrivial grid differences, we have \(H_0(1)=k\widehat H_0(0)-\log k\). To compute the constant coefficient, use
\[
 \Omega_k(a)=r^{1-k}(1-r^k)^2/(1-r)^2,\qquad
 A_r=k+2\sum_{j=1}^{k-1}(k-j)r^j .
\]
Then \(k\widehat H_0(0)=(k/2)\int_0^1 A_r\,dr/[r\Omega_k(a)]\). Substituting \(r=e^{-t/k}\) and summing the finite geometric series gives
\[
 k\widehat H_0(0)=\int_0^\infty A(t)[k\sinh(t/k)-(1-e^{-t})]dt .
\]
The integral with \(k\sinh(t/k)\) replaced by \(t\) equals one: its integrand is the derivative of \(-t/(e^t-1)\), with the two endpoint limits. Expanding the remaining positive terms and integrating by Tonelli gives (2)'s upper formula, since \(A(t)=\sum_{m\ge1}m e^{-mt}\) and \(\int_0^\infty A(t)t^{2j+1}dt=(2j+1)!\zeta(2j+1)\) for \(j\ge1\). For the lower endpoint the same substitution with \(P_r(-1)=(1-r)/(1+r)\) gives
\[
 k^2 I_k(-1)=\int_0^\infty A(t)[k\sinh(t/k)-2k\tanh(t/(2k))]dt .
\]
Subtracting yields (2). Both margins are strictly positive. For the lower margin, \(0\le x-\tanh x\le x^3/3\) for \(x\ge0\) (integrate \(\tanh^2 x\le x^2\)); dominated convergence with \(A(t)t^3\) gives \(k^2(1-\log k-c_k^-)\to\frac1{12}\int A(t)t^3dt=\zeta(3)/2\). The upper asymptotic follows immediately from its convergent series.

The harmonic linear-programming method and regular polygon quadrature are classical; no historical priority claim is made for those tools. Here the diagonal value is variable, the number and weights of macro atoms are *not* prescribed, and the intervals apply to the genuine doubly critical tilted gas through the preceding finite-temperature variational theorem. This does not yield regular polygon phases of the original deterministic BGS spectrum.
