# The true odd Heisenberg-clock trace has an extensive Wick phase at each real periodic saddle

Use exactly the original ordinary four-branch propagator, its third-order one-step parametrix, the canonically unfolded all-real-cover integrals \(I_{d,X,N}\), the root actions, the global odd phase \(C_{d,N}\) and the weights \(w_{d,X}=|\det(I-DF_X^d)|^{-1/2}\) in d8239f9c. The map is the literal fixed nonzero FM001, not a perturbation with \(N\tau\) bounded. For **every** fixed \(D>0\), uniformly in \(1\le d\le DN\) and **all** its rooted real orbits, there is a directly specified, level-independent pure imaginary number \(\Gamma_{d,X}\), with \(|\Gamma_{d,X}|\le Cd\), such that
\[
 \left|
 \frac{I_{d,X,N}}{C_{d,N}\,e(NS_{d,X})\,e^{\Gamma_{d,X}/N}w_{d,X}}-1
 \right|\le C_D\,\frac d{N^2},\qquad
 \left|\operatorname{Tr}U_N^d-\sum_X I_{d,X,N}\right|\le C_D d N^{-3/2}.     \tag{1}
\]
This includes **every** clock of the literal \(5N/4\le d\le7N/4\) window, not merely an unknown small fraction of \(N\). In particular all these actual saddle integrals have modulus \(w_{d,X}(1+O_D(N^{-1}))\), and their relative complex phases are given to \(O_D(N^{-1})\) by a real periodic action plus the displayed finite first Wick correction. Neither known formal saddle asymptotics at fixed period nor a relative-to-\(C^d\) absolute error would suffice for this conclusion.

These are uniform estimates on the actual **unfolded components** of a true physical parametrix, with its ordinary operator trace error separately bounded. At a Heisenberg clock summing the componentwise errors costs \(C_D dN^{-2}\sum_X w_{d,X}\), which in general can be exponentially larger than the quantum trace itself. Thus (1) does not bound the full signed trace there or settle the BGS eigenphase law. The phase below is computed directly from the ordinary path action and its parametrix; we do **not** assert without an additional argument that it equals a particular other convention's TRACE765 or W6 scalar on each orbit.

## 1. The directly evaluable first correction

At the unique real saddle of each genuine Poisson/lift class write \(B=-\Phi''(0)\), \(T=\Phi'''(0)\), \(V_4=\Phi^{(4)}(0)\) in the translated \(d\) cyclic position coordinates. Define \(q(z)=B^{-1}T[\cdot,z,z]/6\). Let \(g=\sum_j\log a_{0,j}\) in these same coordinates, summing the logarithms of the positive leading one-edge half-densities, and set \(u_0=\sum_j (a_{1,j}/a_{0,j})(0)\) for the *actual* coefficient of \(N^{-1}\) in the one-edge complex amplitudes. Define the following polynomials, with all derivatives of \(g\) at zero:
\[
 \begin{split}
 b_1(z)&=Dg[z]+\operatorname{Tr} q'(z),\\
 b_2(z)&=Dg[q(z)]+\tfrac12D^2g[z,z]-\tfrac12\operatorname{Tr}(q'(z)^2),\\
 \phi_4(z)&=-\tfrac12q(z)^TBq(z)+\tfrac12 T[z,z,q(z)]
                           +\tfrac1{24} V_4[z,z,z,z].
 \end{split}
\]
Let \(G\) be the real centered Gaussian vector with covariance \((4\pi B)^{-1}\), \(Z=(1-i)G\); expectations of its complex polynomials use bilinear Wick pairing, not the Hermitian covariance. Then
\[
 \boxed{\quad\Gamma_{d,X}
 =u_0+\mathbb E b_2(Z)+2\pi i\,\mathbb E\phi_4(Z)
                          +\tfrac12\mathbb E\,b_1(Z)^2.\quad}                 \tag{2}
\]
All these quantities are fixed by the genuine orbit, the symbol, and the original ordinary branch choice. This local polynomial recipe has finite contractions at any period, including the repeated-coordinate periods 1 and 2. A change of global phase convention for the original operator requires its same change in \(C_{d,N}\).

The reality property uses actual one-edge transport, not just the real ordinary action. In four_branch_parametrix §1 the signed formal grid step \(h\) has exact symbol action \(A_h f(x)=\sum c_{kl} e(k(x+h l/2))f(x+h l)\), \(c_{-k,-l}=\overline{c_{kl}}\). Thus \(\overline{A_h f}=A_{-h}\bar f\), and complex conjugation of the real-time flow with generator \(i A_h/h\) sends its transport recurrence to the one at \(-h\). The real HJ phase is unchanged, and the factored branch starts with the real leading half-density and zero higher coefficients. Uniqueness of each finite linear transport coefficient gives \(\bar a_j=(-1)^j a_j\). This only uses a formal signed variable for the one-edge transport, never an actual negative dimension. Hence \(u_0\) is imaginary. The other coefficients of \(b_1,b_2,\phi_4\) are real. Since \((1-i)^2=-2i\), \((1-i)^4=-4\), the remaining three terms in (2) are imaginary as well.

## 2. Replacing the exponential-in-d far-contour cost by a cost per bad vertex

Use the strictly diagonally dominant real cyclic Hessian, odd class unrolling, regulator and piecewise smooth homotopies from d8239f9c and 054ee9fe. Fix a sufficiently small \(\rho>0\), independently of \(N,d\). In 054ee9fe the additional graph \(u\mapsto u+\chi q(u)\) is full on \(\|y\|_\infty\le\rho\), interpolates for \(\rho\le\|y\|_\infty\le2\rho\), and is off afterwards. The original component clip \(u_i=y_i-i f(y_i)\) equals \((1-i)y_i\) for \(|y_i|\le2\rho\), and has bounded derivative and imaginary displacement everywhere. We prove that the *entire* complement of the full quadratic core has contribution \(O_D(e^{-cN})w_{d,X}\), for each fixed \(D\) and all \(d\le DN\).

First on the transition, where every coordinate is small, Taylor expansion at the real saddle gives quadratic phase with error at most \(C\sum |y_i|^3\), uniformly even when \(\chi\) varies. Indeed \(\|q(u)\|_p\le C\|u\|_{2p}^2\), so the remaining quadratic cross terms are bounded by that same third-power sum by Hölder; all higher terms have the same or a smaller bound on this fixed cube. For the Jacobian without the cutoff derivative, \(\|q'(u)\|_{S_1}\le C\sum |u_i|\), since before the uniformly \(\ell^2\)-bounded \(B^{-1}\) it is a bounded finite sum of shifts of diagonal matrices with local coefficients linear in \(u\). The determinant is at most \(\exp(C\sum |u_i|)\). The cutoff derivative contributes one more scalar of uniformly bounded modulus by the rank-one formula in 054ee9fe. On the small cube the ratio of the individual amplitude product to the true \(A_*=\prod a_{0,j}(0)\) is at most \(\exp(C[d/N+\sum |y_i|])\). After extracting the exact real quadratic Gaussian and its true determinant, Cauchy–Schwarz bounds the remaining integral on \(\|Y\|_\infty\ge\rho\) by \(C\sqrt d e^{-cN}\exp(Cd/\sqrt N)\), for \(\operatorname{Cov}Y=(4\pi NB)^{-1}\). In this bound we used (4) of 054ee9fe for the product of truncated local functions \(\exp(C[|Y_i|+N|Y_i|^3]{\bf1}_{|Y_i|\le2\rho})\). The one-site \(p\)-th moment is \(1+O(N^{-1/2})\): shrink \(\rho\) so the cubic is bounded by a small multiple of \(NY_i^2\), then use \(e^v-1\le v e^v\) and Gaussian integration. The fixed Gaussian condition number keeps \(p\) independent of \(d\). This only uses small-cube clipping in the indicated integral; the Gaussian tail bound itself concerns the exact unrestricted correlated Gaussian.

Outside the transition the additional graph is off. Partition by the nonempty bad set \(K=\{i:|y_i|>\rho\}\), writing \(J=K^c\). On edges with two good endpoints the exact contour is linear; subtract each edge's constant and real linear Taylor term, whose linear sum over the actual closed orbit is zero. Such a good-good edge retains its *own real quadratic form* in the imaginary part, up to \(C(|y_i|^3+|y_j|^3)\). On every edge touching \(K\), after subtracting the very same linear Taylor term, its imaginary part alone is bounded below by
\[
 c\big(\min(|y_i|^2,\rho |y_i|)+\min(|y_j|^2,\rho |y_j|)\big).
\]
Indeed use the one-edge real Hessian integrated from the center, not the whole cyclic sum: each negative two-vertex Hessian has its own positive absolute diagonal margin, so the monotone-clipping inequality of d8239f9c applies separately to it; the analytic remainder in the imaginary direction is at most \(C\sum |f(y_i)|^3\) and can be absorbed as there. This is the reason strong positivity only of the *global* Hessian, without edge control, would not automatically give this refinement.

The real Gaussian quadratic on \(J\) thus retains every good-good edge of \(B\) and adds a bounded strictly positive diagonal per incidence with \(K\); call it \(B^{(K)}\). Its upper bound and absolute diagonal margins are uniform. It differs from \(B_{JJ}\) only on at most \(2|K|\) boundary diagonals. Therefore
\[
   \frac{\det B}{\det B^{(K)}}\le C^{|K|}.
\]
In fact the ratio of the two \(J\)-determinants is the determinant of a positive definite relative matrix with all but \(2|K|\) eigenvalues one and uniformly bounded eigenvalues/inverses. The other ratio \(\det B/\det B_{JJ}\) is the determinant of the Schur complement on \(K\), with uniform eigenvalue bounds. The empty good set has determinant one. Repeated edges at periods 1,2 satisfy the same statement with multiplicities. A bad coordinate contributes at most \(C N^{-1/2}e^{-cN}\) to its one-site damped integral. The original Jacobian is exactly \((1-i)^{|J|}\) on good coordinates and bounded by \(C^{|K|}\) on bad ones. Bounding the at most \(2|K|\) incident nonlocal-in-size edge amplitudes by a fixed constant each, the total amplitude gains only \(C^{|K|}\exp(C[d/N+\sum_{i\in J}|y_i|])\) relative to \(A_*\). Integrate the remaining good field with its exact \(B^{(K)}\)-Gaussian. The same product estimate for the good cubic absolute errors costs \(\exp(Cd/\sqrt N)\), without independence. The overall normalized cost relative to \(w=A_*/\sqrt{\det B}\) is consequently at most
\[
  \exp(Cd/\sqrt N) \sum_{\varnothing\ne K\subset\{1,\ldots,d\}}
                   (C e^{-cN})^{|K|}=O_D(e^{-c' N}).
\]
Enlarging the domain of each resulting positive integral to the whole corresponding good/bad product set is legitimate for this upper bound. This proves the claimed all-\(D\) exterior improvement. It does not assert a positive lower bound for any signed sum.

## 3. Uniform control of the first connected coefficient

Write \(\epsilon=N^{-1/2}\) and on the core set \(u=\epsilon Z\) with the Gaussian just before (2). After the known leading complex saddle coefficient is divided out, the integrand in expectation becomes
\[
 {\bf1}_{\rm core}\exp\{\epsilon L(Z)+\epsilon^2 P(Z)+\epsilon^3 V(Z)
                                  +\mathcal E(Z)\},
\]
where \(L=b_1\) is linear, \(P=u_0+b_2+2\pi i\phi_4\) has only even degrees \(0,2,4\), and \(V\) has only odd degrees \(1,3,5\). On the core,
\[
 |\mathcal E|\le C\epsilon^4
 \left(d+\sum_i [|Z_i|^2+|Z_i|^4+|Z_i|^6]\right).                      \tag{4}
\]
To verify this without a spatial dimension loss: the exact cancellation of the cubic under \(u+q(u)\) was proved in 054ee9fe. Expanding one more order gives precisely the displayed \(\phi_4\), then a homogeneous quintic. The phase remainder after these costs \(C\sum|u_i|^6\): every term is a bounded adjacent contraction of six or more units of \(u\)-degree with \(q=O(u^2)\); e.g. generalized Hölder and \(\|q\|_p\le C\|u\|_{2p}^2\) dispose of all mixed terms at total degree six, and further degrees use the small fixed supremum norm. The same integral Taylor bound holds for the analytic remainder of the local edge phases after substitution. Expand the log Jacobian through \(\operatorname{Tr}(q'(u)^3)/3\); the remaining absolute sum is \(O(\|q'(u)\|_{S_4}^4)=O(\sum |u_i|^4)\). The equality here in order-of-size follows from the same finite sum of shifts of diagonals before \(B^{-1}\) used in §2, now in \(S_4\). The log amplitude gives the same order-four bound after its cubic term; the \(N^{-1}(a_1/a_0)\) term adds its constant to \(P\), its linear part to \(V\), and \(O(N^{-1}\sum |u_i|^2+dN^{-2})\) thereafter. These estimates prove (4). In particular \(\|{\bf1}_{\rm core}\mathcal E\|_2=O(d\epsilon^4)\).

We record precise finite-dimensional uniformity for the Gaussian contractions. The coefficient tensors of all the above homogeneous polynomial parts of positive fixed degree have *one-index absolute sum* bounded independently of \(X,d\): fixing any one argument index and summing the absolute coefficients over the others gives at most a fixed constant. Local derivative tensors of sums of one-edge functions have this property. The symmetric \(B^{-1}\) has both its row and column sums of absolute values bounded; composing tensors by a shared index retains the property. Products encountered in a single derivative contraction or in a trace of powers of \(q'\) are connected networks, not products of two already extensive sums. More explicitly take absolute values, fix one index, and order the factors by growing a spanning tree of the incidence network from that index. Sum leaves first using the one-fixed-index bound for each factor; redundant identifications in a cycle can only decrease this positive upper bound if they are dropped. Equivalently, sequentially split any non-tree shared indices into independent copies before the leaf sums. This bounds the positive coefficient network by a product of finitely many uniform constants. A scalar network with no external index costs at most an additional factor \(d\). The bare Hessian itself has uniformly bounded row sums. This argument applies also to the terms from \(Dg[q]\), the quintic phase and the trace of the cubic Jacobian. Unsymmetrized tensors may be symmetrized with no larger fixed-order ceiling. In particular \(|\mathbb EP|\le Cd\), and \(|\mathbb E L^2|\le Cd\) by the uniform covariance operator bound. This also proves the stated \(|\Gamma|\le Cd\).

For each of \(A=P-\mathbb EP\) and \(A=V\) we have
\[
 \mathbb EA=0,\qquad \|A\|_2+\|A\|_4\le C\sqrt d .                       \tag{5}
\]
Indeed for a polynomial with the preceding one-index bound each gradient component has every fixed Gaussian moment bounded uniformly: use the triangle inequality and bounded one-site moments/Hölder on each remaining monomial. Therefore \(\mathbb E\|\nabla A\|^2\le Cd\), \(\mathbb E\|\nabla A\|^4\le Cd^2\). The Gaussian Poincaré inequality gives \(\mathbb E|A|^2\le Cd\); for clarity it follows by diagonalizing the covariance and using the orthogonal Hermite polynomial basis of independent standard normals, for which differentiation multiplies the squared positive-degree coefficient by its total degree. Apply the same inequality to the square of a centered real part:
\[
 \mathbb E A_{\rm re}^4\le (\mathbb E A_{\rm re}^2)^2+
 C(\mathbb E A_{\rm re}^4)^{1/2}(\mathbb E\|\nabla A_{\rm re}\|^4)^{1/2}.
\]
Solving this scalar quadratic gives the fourth-moment bound. Treat imaginary parts identically. Oddness centers \(V\). In this reasoning the polynomials of \(Z=(1-i)G\) are polynomials of the underlying within-orbit real correlated Gaussian \(G\).

It remains to justify replacing the fluctuating exponent by its mean without a \(d^2/N^2\) loss. Put \(D_1=\epsilon^2(P-\mathbb EP)+\epsilon^3 V\). On the core, the squared absolute exponentials needed for Taylor remainders, with or without \(\mathcal E\), have expectation bounded by \(C_D\). For the exact exponent use (3) and (4) of 054ee9fe with \(d/N\le D\). For the polynomial truncation use \(|\epsilon^2(P-\mathbb EP)|+|\epsilon^3 V|\le C[d/N+\sum |y_i|^2+N\sum |y_i|^4]+\!C N^{-1}\sum|y_i|\) on this same fixed core, \(y=G/\sqrt N\), absorbing the last term into \(d/N+\sum y_i^2\). The one-index sum bound and arithmetic-geometric mean give the corresponding \(\sum |y_i|^k\) bound for each positive homogeneous degree; the quintic is absorbed by the quartic since \(|y_i|\le\rho\). The product OU estimate gives the identical \(e^{O(d/N)}\) cost. The linear exponent has bounded Gaussian moments at every required fixed power by \(\operatorname{Var}(\epsilon\Re L)\le CD\). All constants in this argument allow a single sufficiently small \(\rho\), **before** the Gaussian cutoff is removed. Thus deleting \(\mathcal E\) costs \(O_D(d\epsilon^4)\) by (4) and \(|e^{z+w}-e^z|\le |w|\max(e^{\Re z},e^{\Re(z+w)})\). Retaining only \(1+D_1\) in \(e^{D_1}\) costs \(O_D(\|D_1\|_4^2)=O_D(d\epsilon^4)\), using (5), Cauchy–Schwarz and the exponential Taylor integral remainder.

Now, and **only** for the linear Gaussian exponential times the remaining polynomial, extend from the core to the whole Gaussian at exponentially small cost by the one-site fixed-radius tail and Hölder. The exact Wick shift identity gives
\[
 \mathbb E[e^{\epsilon L(Z)}W(Z)]
 =\exp(\epsilon^2\mathbb E L^2/2)\,\mathbb E W(Z+m),\qquad
 m_i=\epsilon\,\mathbb E[Z_iL(Z)] .
\]
This is obtained by differentiating the finite Gaussian generating function for each monomial of \(W\). The shift may be complex but is **never applied to the physical clipped integral**. The bounded coefficients of \(L\) and the absolute row sums of \(B^{-1}\) imply \(\|m\|_\infty\le C\epsilon\). In the difference \(\mathbb EP(Z+m)-\mathbb EP(Z)\) every term with only one shifted factor vanishes by parity, giving \(O(d\epsilon^2)\). Likewise \(\mathbb EV(Z+m)=O(d\epsilon)\), as its zero-shift terms are odd. These bounds follow by expansion in the fixed polynomial degree and the one-index coefficient sums just proved, not by using \(\|m\|_2\) independently at every vertex. Therefore \(\mathbb E[e^{\epsilon L}D_1]=O_D(d\epsilon^4)\), and the complete normalized core expectation is
\[
 \exp\{\epsilon^2(\mathbb EP+\tfrac12\mathbb E L^2)\}
                         +O_D(d\epsilon^4).
\]
With §2, purity of \(\Gamma\), and (2), this proves (1).

## 4. An unmarked spectral consequence within the actual cancellation-safe window

Let \(Z^{[1]}_{d,N}=\sum_X e(NS_{d,X})e^{\Gamma_{d,X}/N}w_{d,X}\), with the ordinary orientation. The unchanged odd determinant bound \(\sum_X w_{d,X}\le C e^{a d}\), \(a=(H+10^{-5})/2\), and the *pure* phase in (2) give an absolute approximation to the actual trace modulus through nearly \(4L_N\), and to its square through nearly \(2L_N\). Explicitly for fixed \(\alpha>0,\sigma\ge0\), the \(e^{\sigma d}\)-weighted sum over \(d\le\alpha L_N\) of the absolute modulus errors is \(O(N^{-\delta})\) whenever \(\alpha(a+\sigma)<2H\) and \(\alpha\sigma<3H/2\). For the squared-modulus errors it is \(O(N^{-\delta})\) whenever \(\alpha(2a+\sigma)<2H\) and \(\alpha(a+\sigma)<3H/2\). The positive \(\delta\) is chosen inside the strict margins. Indeed use both additive terms in (1), then the elementary difference-of-squares bound and the triangular stability bound, before the logarithmic summation. These statements compare the original spectrum to the explicit first-corrected orbit sum, not to an uncorrected calendar observable beyond its demonstrated range. The phase (2) being pure imaginary is essential to the uniform per-saddle modulus statement even at actual long physical clocks. The long-clock inter-orbit destructive interference remains the separate unsolved issue.
