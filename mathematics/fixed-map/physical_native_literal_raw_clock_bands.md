# Actual raw return bands at two very large dimensions, and a finite exact-prefix witness

**BGS-TRACE-631**. Independently reviewed analytic source.

Companion to raw_clock_gram_pressure_prefix. Fixed \(\tau=10^{-80}\), **actual pinned** \(U=e^{itA}M,\ t=N\tau\), with A the raw finite generator, M the bare cat, and \(\mathrm{tr}=\mathrm{Tr}/N\). No other average than the stated consecutive clocks. The two band computations below are **finite** statements, not an infinite sequence or an asymptotic BGS obstruction. The scalar and orbit computations in the companion guarded Python replay use exact integer or rational arithmetic; printed decimals serve only as diagnostics.

## 1. Literal two-sided bands

Set \(\beta=N^2\tau,\ E_R=R N^{-3}\sum_{m=N+1}^{2N}|\mathrm{Tr}\,U^m|^2\). Then

| R | odd N | certified strict bounds on \(E_R\) |
|---|---|---|
| 105 | 7769927470067109254612252866121474934193 | .9966616 to .9966698 |
| 108 | 19327204043555040941574116445308350591185 | .8813410 to .8927325 |

In fact at every clock \(N<m\le 2N\) **not** divisible by R the absolute normalized trace is \(<10^{-15}\); at every divisible clock it is \(>.997\) for the first dimension and \(>.893\) for the second. The bounds apply to these exact finite parameters, which have \(\beta\approx.604,3.735\), respectively. In particular a Weyl-tail estimate growing like \(\exp(C\beta)\) does not give a new asymptotic fixed-coupling bound as N tends to infinity.

### Exact bare inputs

Use the plus-shift convention in odd-sector (2.1)–(2.4),(10.1). On raw finite Weyl labels \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(S^j=\left(\begin{smallmatrix}a&2b\\b&a\end{smallmatrix}\right)\) with \(a^2-2b^2=1\). Let \(N\) be the largest odd divisor of \(\gcd(a_R-1,b_R)\). Then \(S^R=I\bmod N\), so \(M^R\) commutes with every Weyl matrix and is scalar. For \(0<j<R\), the Smith invariants of \(S^j-I\) are \(d_1=\gcd(a_j-1,b_j)\), \(d_2=(2a_j-2)/d_1\); set
\[
  \gamma=N^{-1}\max_{1\le j<R}\sqrt{\gcd(N,d_1)\gcd(N,d_2)} .
\]
For every Weyl label w, \(|\mathrm{tr}\,T(w)M^j|\le\gamma\). Indeed the squared **unnormalized** trace is the trace of the conjugation operator; this acts on Weyl matrices by the label permutation with unit-modulus phases, so only fixed labels contribute. For \(w=0\) the phases are one. This argument also shows that the bound is valid for composite N.

The 32 raw modular Fourier coefficients \(c_w\) of A satisfy \(\sum |c_w|\le L=593/500<2\), by summing absolute real and imaginary parts separately. The replay builds exactly \(4000c_{(l,k)}\) from the Fourier series of \(f-1/10\) in odd-sector (2.3); there is no plane half-phase correction in this convention. Introduce the Hermitian average
\[
 Q=R^{-1}\sum_{j=0}^{R-1}M^j A M^{-j}.
\]
It commutes with M, has Weyl \(\ell^1\) norm \(\le L\), \(\mathrm{tr}\,Q=0\), and
\[
 v=\mathrm{tr}\,Q^2=\frac{1650797}{4000000R}.
\]
For the last identity assemble all \(32R\) raw labels including collisions, then sum the squared absolute values of the combined coefficients, by exact Weyl orthogonality.

### Clock-by-clock estimate

Put \(V=e^{itQ}M\). The ordered product \(U^R M^{-R}\) has value I and derivative \(iRQ\) at zero, as does \(V^R M^{-R}\). Both real second derivatives have operator norm \(\le4R^2\) by the unitary product rule. Therefore
\[
 \|U^R-V^R\|\le4R^2t^2,\qquad
 \|U^m-V^m\|\le D:=8NRt^2+4Rt\quad(0\le m\le 2N),
\]
using full blocks and at most \(R-1\) extra factors with \(\|U-V\|\le4t\). No approximation of \(e^{imtQ}\) by its linear term is used. When \(R\nmid m\), expand \(e^{imtQ}\) in Weyl labels: products have unimodular cocycle, so its label \(\ell^1\) norm is \(\le e^{2\beta L}\). The twisted Weyl bound gives
\[
 |\mathrm{tr}\,U^m|\le D+\gamma e^{2\beta L}<10^{-15}.
\]
When \(R\mid m\), the squared normalized trace of V is exactly \(f(m/N)\), where \(f(x)=|\mathrm{tr}\,e^{i\beta xQ}|^2\). This function lies in \([0,1]\) and \(|f'|\le4\beta\). Replacing all squared normalized traces costs at most \(2D\) per date. Right-endpoint integration on the grid of step \(R/N\), with its two boundary fragments, yields
\[
 \left|E_R-\int_1^2f(x)\,dx\right|
 \le 2RD+R(\gamma e^{2\beta L})^2+(4\beta+2)R/N<10^{-20}.
\]
For instance the cumulative discrepancy of the grid weighted by \(R/N\) on \((1,x]\) is at most \(R/N\), so integration by parts gives this last grid error. The replay uses \(2\beta L<10\), \(e<3\).

### Nonperturbative lower and fourth-order upper

Set \(c=\beta\sqrt v\). The path \(e^{i\beta xQ}\) on the real unit sphere of normalized Hilbert-Schmidt space has speed c. Its geodesic distance from I is at most \(cx\), and \(2c<1\). Thus \(\Re\mathrm{tr}\,e^{i\beta xQ}\ge\cos(cx)\), proving the individual divisible-clock bounds via \(1-2c^2-D\). Using the alternating Taylor lower for \(\cos^2 z\) on \([0,1]\) gives
\[
 1-7c^2/3+31c^4/15-254c^6/315\le\int_1^2 f.
\]
For the upper, \(f(x)\) is the average of \(\cos(\beta x(q_a-q_b))\) over all ordered eigenvalues of Q with repetition. The global upper \(1-y^2/2+y^4/24\) for \(\cos y\) follows by integrating the nonnegative fourth derivative of the difference from 0. Since the trace mean of Q is zero,
\[
 \int_1^2 f\le 1-7c^2/3+(31/5)\beta^4(2\,\mathrm{tr}\,Q^4+6v^2)/24.
\]
To bound the fourth moment, group Q into 16 Hermitian summands \(Q_w\), one for each antipodal label pair \(\pm w\). Let \(e_w\) be the number of ordered additive quadruples \(v_1+v_2=v_3+v_4\pmod N\) from the list \((\pm S^j w)_{0\le j<R}\), counting indices with multiplicity. For each of the 16 lists count ordered pair sums by their exact modular values, and sum squares of counts; the maximum is \(12R^2-6R\), namely 131670 and 139320. Weyl orthogonality and the triangle inequality after multiplication imply
\[
 \mathrm{tr}\,Q_w^4=\|Q_w^2\|_{2,\mathrm{tr}}^2\le |c_w|^4e_w/R^4.
\]
By the Schatten triangle inequality, \(\mathrm{tr}\,Q^4\le L^4\max e_w/(16R^4)\). Equivalently expand \(Q^2\) and bound each \(\|Q_uQ_w\|_{2,\mathrm{tr}}\) by \((\mathrm{tr}\,Q_u^4\,\mathrm{tr}\,Q_w^4)^{1/4}\) using Cauchy-Schwarz for \(Q_u^2,Q_w^2\). This closes the advertised rational band enclosures.

## 2. Concrete exact-prefix separation

This part concerns the obstruction theorem in raw_clock_gram_pressure_prefix, not the preceding two N. Take the single actual dimension \(N=10^{60}+7\). The half-pressure bounds \((\log\lambda)/2-10^{-59}<P\le(\log\lambda)/2\), \(\lambda=3+2\sqrt2\), give \(q=\lfloor\log N/P\rfloor=156\), by \(\lambda^j+\lambda^{-j}=2a_j\) and \(e^{-s}\ge1-s\). Every \(1\le j<q\) has \(\gcd(N,2a_j-2)=1\), hence \(|\mathrm{Tr}\,M^j|=1\) exactly. Unitary telescoping gives \(|t_j|=|\mathrm{tr}\,U^j|\le1/N+2jN\tau<4\cdot10^{-18}\). With \(s=q(1/N+2qN\tau)\), \(W=qs\), the Gram proof of C5 gives \(|K-q|\le W/(1-s)\). The resulting C1 bound on normalized energy for H=N, all integer starts, is \(1/q+10^{-29}\) as a strict upper, using \((1+s)(W/(1-s))^2/q^3+11q/N\) for the error.

There are two simple comparison spectra of exactly this same dimension with the same determinant and the very same complex traces through \(q-1\). The first has normalized energy \(>.99999/q\) on every N-clock interval with \(|M|\le N^2\); the second has normalized energy \(<4/N\) on every N-clock interval with arbitrary start. Here normalized energy is \(N^{-3}\sum|\mathrm{Tr}\,V^m|^2\).

Indeed in the high example reserve \(n=N-q\lfloor(N-\lceil10^{-6}N\rceil)/q\rfloor\) points, and use \((N-n)/q\) regular q-gons with pairwise distinct rotations of size \(<N^{-4}\); these give zero low moments. In the low example simply take n=N. Use a rotated regular n-gon as reserve, choosing its rotation for the exact determinant. The normalized correction in the h coordinates of §4 of the companion proof has norm at most \(\delta=13(1+2N^2\tau)/n<3\cdot10^{-13}\) since \(\sqrt q<13\). The trig Gram has least eigenvalue \(1/2\). On the ball of radius \(4\delta\), the fixed-inverse contraction constant \(8q^{5/2}\delta<10^{-6}\) and the circle derivative perturbation \(4q^{3/2}\delta<10^{-8}\) suffice. Remove a possible reserve collision by an arbitrarily small regular-level change as in §5 of that proof. At multiples of q in the high band the normalized absolute trace exceeds \(1-2n/N-1/N\), and the number of such clocks is at least \(N/q-1\). In the low spectrum spacing exceeds \(6/N\) radians. A translated triangular Fejér window of order \(2N\) centered in the interval has weight at least \(3/4\) there. Its absolute kernel row sum is at most \(2N+2\sum_{j\ge1}\pi^2( N/(6j))^2/(2N)=(2+\pi^4/216)N\), by separation on each side. Multiplying by \(4/3\) and by N gives the asserted bound. Nothing here determines which regime the actual U follows at this last dimension.
