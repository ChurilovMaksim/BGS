# The true W6 quantum information kernel at fixed physical coupling, and its chronological coherent white noise limit

Let \(N=41^n,\ 5N/4\le m\le7N/4\) and take the genuine, noiseless winding output on the *whole* \(G=\operatorname{Fix}(L^m)\), with the original phase conventions. A time-independent physical parameter \(\bar\tau\) satisfies \(|\bar\tau|\le10^{-16}\); in particular it can be the literal \(10^{-80}\) at **every** level. At date \(j\) the usual kick is \(\exp(i(N\bar\tau+x_j)A)\), followed in operator multiplication on its right by the bare metaplectic. Write \(\beta_x\) for this full W6 winding vector, \(b_x=\beta_x/\|\beta_x\|\), and take the scalar product linear on the left. Nothing is independently averaged over dates or maps. Only the unknown perturbation is local; \(N\bar\tau\) need not be small or bounded.

**Theorem.** There is an explicit real, positive circulant \(m\times m\) matrix \(G_m\), depending on the genuine quantum dynamics at \(N,\bar\tau\), for which, uniformly over all real arrays \(\|h\|_\infty,\|k\|_\infty\le B\),
\[
 \langle b_{h/\sqrt m},b_{k/\sqrt m}\rangle
       =\exp[-(h-k)^\top G_m(h-k)/(2m)]+O_B(m^{-1/2}).                         \tag{1}
\]
This is a physical complex amplitude with **no** adjustable phases. All eigenvalues of \(G_m\) lie between .410 and .416. In the actual coordinates of the physical kicks \(\tau_j\), the entire pure-state quantum Fisher matrix at \(\tau_j=\bar\tau\), divided by \(4N^2\), equals \(G_m+O_{\rm op}(me^{-cm})\). The imaginary part of the corresponding normalized quantum geometric tensor has norm \(O(me^{-cm})\). These are uniform growing-dimension operator bounds, not directional estimates with the direction fixed in advance.

For constant arrays, write \(v(\bar\tau)\) for the integral-correlation variance of the actual classical kicked map in §4. On each compact interval of unknown \(h\), the **fixed physical base** winding experiment at \(\bar\tau+h/(N\sqrt m)\) and the one-dimensional pure coherent Gaussian experiment of displacement \(\sqrt{v(\bar\tau)}h\) simulate each other by parameter-independent quantum channels with uniformly vanishing trace distance. In particular \(|v(10^{-80})-.41269925|\le2\cdot10^{-67}\). More generally any compact family of continuous real periodic signals \(h(j/m)\) gives the coherent Gaussian white noise experiment with Gram kernel \(\exp[-v(\bar\tau)\int_0^1(h-k)^2/2]\). For arbitrary bounded discrete arrays the *colored* covariance \(G_m\) in (1), not its zero-frequency value, is required. The output here is the authentic full winding datum; no single fixed-twist trace, unmarked eigenangle limit or BGS universality is deduced.

## 1. Mixed return identity and the nonperturbative physical base

Use the integer twisted Weyl algebra with \(E_0=1\), \(E_d^*=E_{-d}\), product phase \(\exp(\pm i\pi\omega(d,e)/N)\) in the true convention, trace functional \(\mathrm t(E_d)=\mathbf1_{d=0}\), \(A=\sum a_p E_p=A^*\) the actual centered Hamiltonian on the 32 native labels, and \(\mathcal T E_x=E_{Tx}\), \(T=((3,2),(4,3))\). Let \(Q=\operatorname{Ad}(\exp(iN\bar\tau A))\mathcal T\). On the ordinary coefficient Hilbert space after weighting columns by
\[
 h(x)=e^{(|d|-|u|)/16},\quad u=x_1+x_2/\sqrt2,\quad d=x_1-x_2/\sqrt2,
 \quad r(x)=\max(|u|,|d|)=|x_1|+|x_2|/\sqrt2,
\]
denote the resulting matrices with hats. This is a coefficient construction, not a bounded similarity assertion on the entire unweighted Hilbert space. Use the actual **ordinary plane** coefficients throughout this paper: if \(a^{\rm raw}_{k,l}\) are the modular-Weyl numbers in TRACE980, then \(a_{k,l}=(-1)^{kl}a^{\rm raw}_{k,l}\). This is the exact odd-\(N\) conversion of *fixed_model_symmetry_theorem.md* §0, producing the required half-period shift in the hopping symbol. In the alternate raw basis one must transform the multiplication cocycle too. The bare flight is exactly covariant in either convention since \(T\equiv I\bmod2\). The rising bounds use absolute weights and the bare lag products only pair labels in the same \(T\)-orbit, so this conversion leaves (3) and the numerators in (7) unchanged; it must not be omitted in a nonzero-kick propagation or classical limit. With \(L,R\) respectively left and right multiplication, set
\[
 F_j(x_j,y_j)=\widehat L_{\exp(ix_jA)}\widehat R_{\exp(-iy_j A)}\widehat Q,\qquad
 K(x,y)=\sum_{X\in G}\beta_x(X)\overline{\beta_y(X)}
             =\operatorname{Tr}(F_{m-1}\cdots F_0).                           \tag{2}
\]
First establish (2) for *two independent* plane word polynomials, with scalar coefficients conjugated on the right, and real increments. Each affine word ends in one plane displacement and the bare \(M^m\). The mixed winding sum over the SAME \(X\) is, by exact B4--B6 character rebasing (TRACE690, 358497db §1, bf7af117 §1), precisely the sum of the closed-integer diagonals of its mixed \(L R \mathcal T\) word. Equivalently, the finite root character sum of the net displacement difference is zero unless that difference is in \((I-T^m)\mathbb Z^2\); in that case there is one closed integer site and its Weyl phase is the relative phase of the two affine winding words by this rebasing. This is a **bilinear word identity**: it does not use independence, equality of left/right coefficients, time homogeneity, or the choice of a particular anchor word. Sum it with their actual weights and ordering. The weight ratios on a closed path telescope to one. For each fixed finite \(N,m\), all involved exponential series converge absolutely, even for the common large strength, by bounded weighted \(L_A,R_A\) and trace-class last flight; the finite winding-vector side converges by its same affine word expansion. Thus (2) holds without an \(N\)-uniform exponential-polynomial truncation; next we obtain the indispensable **uniform** bound for the combined physical operator. Complex \(x,y\) below mean holomorphic continuation of the two real arrays in (2), not conjugating a complex variable.

For \(\Lambda=3+2\sqrt2\), the bare flight column ratio is
\(e^{-((1-\Lambda^{-1})|d|+(\Lambda-1)|u|)/16}\le e^{-r(x)/20}\).
On nonzero integer sites \(|ud|\ge1/2\) entails a sharper uniform gap \(\|\widehat{\mathcal T}-P_0\|\le e^{-2\sqrt2/16}<.839\), \(P_0=|0\rangle\langle0|\). The trace norm is below 7441 (88a31de5, or sum the previous decaying bound). The native centered polynomial has \(r(p)\le9\), \(\sum |a_p|<1.151\); a weighted step \(p\) costs at most \(e^{18/16}\). Hence \(\|\widehat L_A\|,\|\widehat R_A\|<3.6\). Crucially, a common-physical infinitesimal step \(iN[A,E_y]\) has a sine, NOT the sum of absolute left and right kick coefficients: its coefficient for \(p\) is bounded by \(2N |a_p||\sin(\pi\omega(p,y)/N)|\le2\pi |a_p||\omega(p,y)|\). Since \(|\omega(p,y)|\le\sqrt2 r(p)r(y)\), the weighted column absolute sum is \(\le400 r(y)\). Along a flight from \(x\), \(r(Tx)\le6r(x)\), and after \(k\) further individual letters this is \(\le6r(x)+9k\). Sum the commutator series with its actual factorials: for \(z=3600|\bar\tau|<1\)
\[
 \| (\widehat Q-\widehat{\mathcal T})e_x\|_1
   \le e^{-r(x)/20}\sum_{k\ge1}(2r(x)/3)^{\overline k} z^k/k!
   =e^{-r(x)/20}[(1-z)^{-2r(x)/3}-1]
   \le4800|\bar\tau|r(x)e^{-r(x)/25}.                                      \tag{3}
\]
Here the norm of the column is the coefficient \(\ell^1\) norm, bounding its Hilbert norm. For the last bound use \(-\log(1-z)\le2z\) and \(4z/3<1/100\). Summing the rank-one columns gives a *nuclear* norm bound \(\le10^{10}|\bar\tau|\): on \(|x_1|+|x_2|=k\) there are \(4k\) sites and \(k/\sqrt2\le r\le k\), hence use \(4\sum k^2 e^{-k/(25\sqrt2)}\). Both the scalar row and column of \(Q\) are exactly those of the bare flight by unitality and tracial invariance on the integer algebra. Thus \(\widehat Q=P_0+D\) is an actual block decomposition, \(\|D\|<.842,\ \|\widehat Q\|_1<7442\), and no normality of \(D\) is used.

## 2. A periodic holomorphic graph for every chronology

On the entire closed polydisk \(|x_j|,|y_j|\le10^{-3}\), (3) gives \(\|F_j-\widehat Q\|\le e^{.0072}-1<.0073\), \(\|F_j\|_1<7500\). Write its blocks relative to the scalar and complement as \(\left(\begin{smallmatrix}a_j&e_j\\ f_j&H_j\end{smallmatrix}\right)\). The maps
\[
              w\longmapsto(f_j+H_jw)/(a_j+e_jw)
\]
send the ball of radius .1 to itself, with Lipschitz constant below .87: \(\|H_j\|<.8493\), \(|a_j+e_jw|>1-.0073(1+.1)\), and the difference quotient has numerator bounded by \(\|H_j\|+.1\|e_j\|\). On periodic arrays take the unique fixed point of the map with cyclic shift, using the sup norm on all dates. Iterations from zero converge uniformly on the polydisk, hence give holomorphic \(w_j\) with \(F_j(1,w_j)=\lambda_j(1,w_{j+1}),\ \lambda_j=a_j+e_j w_j\). In the triangular coordinates \((z,v)\mapsto (z,w_j z+v)\), the quotient block is \(H_j-w_{j+1}e_j\), norm below .851 and trace norm below 7501. The trace of the full *cyclic* product is therefore \(\prod_j\lambda_j\) plus an error of absolute value \(\le7501(.851)^{m-1}\), by putting one quotient factor in trace norm. This argument controls the trace of the nonnormal complement without a dimension count. Since \(|\lambda_j-1|<.0081\), for all sufficiently large \(m\) the analytic logarithm exists with
\[
            \log K(x,y)=L(x,y)+R_m(x,y),\quad L=\sum_j\log\lambda_j,
                    \qquad \sup|R_m|\le C e^{-cm}.                           \tag{4}
\]
We always use the local logs real at the common origin of the increments (for \(K(0,0)>0\)). If \(x=y\), even as formal complex arrays, the total step is common conjugation: the two vacuum legs are untouched, \(w_j=0,\ \lambda_j=1\). For every coordinate first or second derivative (including pure repeated derivatives) of the remainder at zero Cauchy's formula on, for instance, half-size disks costs a FIXED constant independent of the number of coordinates. The operator norm of the matrix of any such second derivatives is \(O(me^{-cm})\) by row and column sums. For arbitrary direction arrays with sup norm \(\le B\), the one-complex-variable disk has radius \(10^{-3}/(1+B)\) and \(\sup|L|\le .009m\); all terms of degree at least three, evaluated at \(1/\sqrt m\), total \(O_B(m^{-1/2})\). This argument does not multiply the error by \(m^3\).

## 3. Exact Hessian of the dominant holomorphic factor

Let \(a=\widehat A\) be the column of its weighted raw coefficients, and \(\ell_A v=\mathrm t(Ah^{-1}v)\) the bounded row on weighted coefficients. Their norms are below 3.6 by the corresponding left multiplication bounds. For a common complex direction \((x,y)=z(h,k)\), set \(\delta_j=h_j-k_j\). The vacuum scalar at a single date is \(\mathrm t(e^{iz\delta_j A})=1-z^2\delta_j^2 c_0/2+O(z^3)\), with \(c_0=\mathrm t(A^2)\). The first column/row derivatives off the vacuum are \(i\delta_j a\) and \(i\delta_j\ell_A D\), using tracial cyclicity, not an operator commutation of unrelated marks. It follows that
\[
 w_j'(0)=i\sum_{\ell\ge1}D^{\ell-1}a\,\delta_{j-\ell},\qquad
 [z^2]L(z h,z k)=-\frac12\sum_j c_0\delta_j^2
             -\sum_j\sum_{\ell\ge1}c_\ell\delta_j\delta_{j-\ell},\quad
 c_\ell=\ell_A D^\ell a=\mathrm t(AQ^\ell A).                              \tag{5}
\]
Indices are periodic even for \(\ell\ge m\). Each coefficient is real: \(A,Q^\ell A\) are Hermitian, and \(\mathrm t\) is tracial; the equalities hold by absolute series on the integer algebra and (3). The weighted row just cancels the coefficient weight. Thus
\[
       (G_m)_{ij}=\sum_{\ell\in\mathbb Z:\ \ell\equiv i-j\;(m)} c_{|\ell|};
 \qquad g_{N,\bar\tau}(\theta)=c_0+2\sum_{\ell\ge1}c_\ell\cos(\ell\theta)       \tag{6}
\]
gives exactly the quadratic \(-\delta^\top G_m\delta/2\) and the eigenvalues \(g_{N,\bar\tau}(2\pi j/m)\). For the bare flight the direct native coefficient census (TRACE980, 358497db §2) gives \(c_0=6603300/4000^2,\ c_1=-56/4000^2,\ c_{\ell\ge2}=0\). For the fixed physical kick use (3), the telescoping of powers and the gap of both complements:
\[
       \sup_\theta|g_{N,\bar\tau}(\theta)-g_{N,0}(\theta)|
       \le 2(3.6)^2\,10^{10}|\bar\tau|/(1-.842)^2
       <2\cdot10^{13}|\bar\tau|.                                            \tag{7}
\]
This gives all stated ellipticity and literal bounds. Equations (4)--(6), the centered first derivative, the uniform directional Taylor bound and \(K(x,x)=1+O(e^{-cm})\) prove (1).

At a regular point of a differentiable family of nonzero vectors the mixed derivative of \(\log K(x,y)\) equals
\(\langle \partial_i\beta,\partial_j\beta\rangle/\|\beta\|^2-
\langle \partial_i\beta,\beta\rangle\langle\beta,\partial_j\beta\rangle/\|\beta\|^4\)
on the diagonal. This is precisely the projected normalized derivative scalar product; its real part times four is pure-state quantum Fisher information. Separate normalization terms depend on only one shore and do not enter. Equation (5) gives real mixed Hessian \(G_m\); (4) supplies the derivative error, including for \(i=j\) on the opposite shores. Multiplication by \(N^2\) converts two strength derivatives to physical derivatives.

## 4. Genuine classical limit and coherent experiments

Consider the same weighted integer construction with the Weyl commutator coefficient \(2N\sin(\pm\pi\omega/N)\) replaced by its limit \(\pm2\pi\omega\). This is the Fourier derivation of the ordinary Hamiltonian pullback for the true symbol and the stipulated torus convention (differentiate the Fourier characters); its exponential followed by the bare pullback is the original classical kick/flight operator \(Q_\infty\) in the corresponding observable orientation. For clarity, on each Fourier mode the Taylor series in the physical time is the Hamiltonian evolution: its derivatives at zero are the iterated Fourier derivations, which converge on the stated interval by the same rising-factorial bound without the flight, for fixed input. Uniqueness follows along the smooth Hamiltonian characteristics. The quantum common step converges in trace norm after the flight: for each \(x,k\) the finitely many paths in its degree-\(k\) commutator term converge coefficientwise; their absolute sums are dominated by the convergent series (3). Dominated convergence first in degree then in input columns is allowed by its summable bound (the bare permutation is independent of \(N\)). Consequently for fixed \(\bar\tau\), \(g_{N,\bar\tau}\) converges uniformly to the same Fourier series with real \(c_\ell^\infty=\int A(z)(Q_\infty^\ell A)(z)\,dz\), by fixed-power convergence and the uniform geometric tail. Its zero-frequency value is \(v(\bar\tau)\), with (7). No decorrelation of an arbitrary quantum-eigenstate trace is postulated here.

On a compact set of continuous periodic profiles in the sup norm, boundedness and uniform equicontinuity give uniformly for each fixed lag \(m^{-1}\sum_j\delta_j\delta_{j-\ell}\to\int_0^1\delta(t)^2\,dt\). Equation (5)'s uniform geometric tail allows the limit under its lag sum. The coherent Gaussian limit with the resulting Gram kernel exists, e.g. the exponential vectors \(e^{-\|f\|^2/2}\bigoplus_{r\ge0}(if)^{\otimes r}/\sqrt{r!}\) in the symmetric tensor space over the complexification of real \(L^2[0,1]\), \(f=\sqrt{v(\bar\tau)}h\). On a fixed compact class, uniform complex Gram convergence also gives both parameter-independent comparison channels. For any finite net with vectors as columns, polar decomposition identifies each family's span with vectors given by columns of the positive square roots of its finite Gram matrix (transpose if using the opposite scalar-product convention). In a sufficiently large common Hilbert space these identifications extend to isometries of the original spaces by orthogonal extra summands. The paired net vectors then differ in norm by \(o(1)\) by finite-dimensional continuity of the positive square root, even for dependent net vectors. Every point lies near a net vector in norm on BOTH sides from the uniform Gram bound and continuity of the limiting kernel. Widen the net by a diagonal sequence as \(N\to\infty\); the isometries and net do not depend on the unknown profile. Embed, compress onto the other range, invert its isometry and replace any discarded trace by a fixed density, giving trace-preserving positive completely positive maps in both directions. Pure-state trace distance is no larger than Hilbert distance and decreases under these compression/erasure channels. For constant profiles just the one-mode span suffices. This operational argument uses compactness; (1) itself has no such restriction but does not assert universal channels on growing noncompact parameter cubes.

**Direct sources.** TRACE690 exact compatible root-fibre character rebasing; 358497db §1 and bf7af117 §1 exact two-plane word conventions; c55e864c affine phase and true full root vectors; TRACE980 exact native raw polynomial, aliased integer orbits; 88a31de5 fixed escape weight, bare-flight trace ideal. The fixed-physical commutator trace ideal, calendar information matrix, colored Gaussian kernel and the physical white noise experiment are proved above. No new external scientific contract.
