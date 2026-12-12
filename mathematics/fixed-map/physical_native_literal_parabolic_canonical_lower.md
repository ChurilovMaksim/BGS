# Angular transport and the canonical parabolic Poisson bound

**BGS-TRACE-642**. Independently reviewed analytic source.

12 December 2026. Independent extension of O = bgs_20261212_physical_native_finite_floquet_overlap_transport.md §§2,4 and its executable; use the canonical bump and directed quadrature estimates of C = bgs_20261212_physical_native_literal_canonical_pair_discrepancy.md. All notation \(N,R,t,v,H=Rt\sqrt v,\ c=Nt\sqrt v,\ \varepsilon=C_{\rm comm}t/(R\sqrt v),\ U',V\) agrees with O. In particular the result uses exactly O's eight finite input cases and its commutator bound. No assumption of disjoint spectral discs or long-time phase approximation is required.

**Improved strict bounds at the literal coupling:**
\[
 \Delta_{2,N}(b_*)>.038\quad(R=207),\qquad
 \Delta_{2,N}(b_*)>.621\quad(R=201,\ldots,206,\ 208).
\]
O's upper bounds are unchanged. The proof also yields a general sharp second-moment-to-density inequality; sharpness there refers to arbitrary real densities, not to the finite quantum spectra.

### 1. Rms angular transport with constant one

The Duhamel estimate in O (O2) is a bound on **unitary path length** in normalized Hilbert–Schmidt norm, not just endpoint distance. Indeed for self-adjoint X,Y the path
\[
 W(s)=e^{i(t-s)(X+Y)} e^{isX}e^{isY},\quad 0\le s\le t
\]
has speed \(\|e^{isX}Ye^{-isX}-Y\|_2\le s\|[X,Y]\|_2\). Integrating and using unitary invariance when adjoining the remaining factors, concatenate the two O2 paths to connect \(U'\) and V with length at most \(C_{\rm comm}t^2/R\).

For any piecewise smooth unitary path of normalized length L in fixed dimension N, its two endpoint spectra can be bijectively coupled with root-mean-square shortest angular distance at most L. Here is a direct proof including arbitrary multiplicity. On each step of a partition the squared absolute entries of a unitary eigenbasis overlap matrix form a bistochastic matrix. Its mean squared eigenvalue chord is the squared normalized Hilbert–Schmidt difference. Therefore some permutation has mean squared chord at most the squared step length, by decomposition into permutation matrices. For completeness, a bistochastic matrix has a positive transversal by Hall's condition (a set of k rows sends k units into at least k columns); subtract the least entry on that transversal times its permutation matrix and renormalize the remainder, iterating with strictly decreasing support until done. Each individual selected chord is at most \(\sqrt N\) times the step length. Taking arbitrarily fine partitions **for fixed N**, the individual angular distance is at most \(1+o(1)\) times the chord, uniformly. Concatenating permutations, triangle inequality on the circle followed by Minkowski on the labels gives rms endpoint angular distance at most \((1+o(1))L\). Minimize over the finite set of endpoint permutations and let the mesh tend to zero.

Choose the bare joint V-eigenbasis of M and Q as in O. This gives a replacement coupling of the true and comparison spectra with
\[
 (\mathbb E|\delta_\theta|^2)^{1/2}\le C_{\rm comm}t^2/R,\qquad
 Y=X+\delta_\theta/(t\sqrt v),\qquad
 (\mathbb E Y^2)^{1/2}\le 1+\varepsilon .
\]
The second inequality uses \(\mathbb E X^2=1\). Every true angle is its own anchor angle plus \(t\sqrt v\,Y\) modulo \(2\pi\). No assignment to a nearest anchor is asserted. In O §3 the original coupling remains valid; one can alternatively use this one with bad mass bounded by \(\varepsilon^2/h^2\).

### 2. Parabolic lower bound for the actual canonical weight

For any such coupling O §4's Poisson argument first discards different anchors by positivity, retains the common-label real lift individually, then applies Cauchy–Schwarz to the conditional characteristic functions. With \(\Phi_Y(s)=\mathbb E e^{isY}\) it gives
\[
 \Delta \ge \frac NR\int_0^2 w(x)|\Phi_Y(cx)|^2\,dx
              -w(0)/2-\mathrm{CUE}_N .
 \tag{P1}
\]
Here \(\phi(u)=e^{-1/(1-u^2)}1_{|u|<1}\), \(I=\int\phi,\ F=\phi*\phi\), and \(w(x)=F(x)^2/(4I^4)\). Use the angular Fourier transform \(\widehat\phi(z)=\int e^{-izu}\phi(u)\,du\). An independent real variable Z with density
\[
 \frac{c|\widehat\phi(cz)|^2}{2\pi F(0)}
\]
has mean zero, characteristic function \(F(s/c)/F(0)\) by autocorrelation and evenness, and variance \(\|\phi'\|_2^2/(c^2F(0))\) by Plancherel. The canonical Cauchy derivative bound gives \(\|\phi'\|_\infty\le32\), and the directed replay gives \(F(0)>.1\), hence \(\operatorname{Var}Z\le20480/c^2\). If f is the density of \(Y+Z\), Plancherel and the exact support of F give
\[
 \int_0^2 w(x)|\Phi_Y(cx)|^2\,dx
     =\frac{\pi w(0)}{c}\int_{\mathbb R} f(z)^2\,dz .
 \tag{P2}
\]
No truncation of the central characteristic function is used.

For any probability density of second moment at most \(\sigma^2\), test against \(g(z)=(1-z^2/(5\sigma^2))_+\). Since \(\int fg\ge4/5\) and \(\int g^2=16\sqrt5\sigma/15\), Cauchy–Schwarz gives \(\int f^2\ge3/(5\sqrt5\sigma)\); the normalized parabolic density proportional to g attains equality. Taking \(\sigma^2=(1+\varepsilon)^2+20480/c^2\) or any larger value in (P1)–(P2) proves
\[
 \boxed{\displaystyle \Delta\ge
       \frac{3\pi w(0)}{5\sqrt5\,H\,\sigma}-w(0)/2-\mathrm{CUE}_N.}
 \tag{P3}
\]
The result holds beyond the eight finite examples whenever the same transport and canonical normalizations are available.

### 3. Directed CUE cost and finite replay

By monotonicity of w,
\[
 \mathrm{CUE}_N=\frac1N\sum_{j\ge1}w(j/N)\min(j/N,1)
 \le \int_0^2 w(x)\min(x,1)\,dx + J_0/N .
\]
Indeed compare each term with the preceding mesh interval, allowing \(1/N\) for the Lipschitz factor. The first integral is at most the upper rectangle sum on the n-grid using w at each **left** endpoint and the increasing factor at the **right** endpoint. The following script uses C's \(e_I,e_F\) with \(n=1024\) and positive integer autocorrelations; no assumption about monotonicity of rounded samples is used in the integral estimate. It gives \(\mathrm{CUE}_N<.020688\) because \(N>10^{76}, J_0<1\). Insert O5, \(c>10^{60}\), \(\pi>3.14\), \(\sqrt5<2.236068\) into (P3). All comparisons in the guard are rational. The two strict lower bounds use the **common coarse** O5 bounds, not the printed decimal transport diagnostics.

The standalone rational replay is linked in the claim ledger.

Output:

```text
w(0), CUE upper: 0.11394567779922164 0.11394567780496381 0.02068772805067908
epsilon,H; strict lower: 0.045 0.794 0.038045608739659606
epsilon,H; strict lower: 0.01 0.136 0.6212683932533689
```
