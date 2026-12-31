# Four true low Weyl quadratures give a polynomial all-representation gap and global heat mixing

**Statement.** For the determinant-preserving centered Planck diffusion \(dU_t=iN^{-1/2}\sum_\alpha B_\alpha U_t\circ db_{\alpha,t}\) of 0dbb27fc, the spectral gap on the full fixed-determinant coset \(SU(N)U_0\) is at least \(cN^{-44}\), uniformly in every odd \(N\ge3\) (absolute constants). This bound holds simultaneously in **all nontrivial representations**, not just the adjoint, whose exact gap is of order \(N^{-2}\). From every deterministic starting point the actual law satisfies
\[
 d_{\mathrm{TV}}({\cal L}(U_t),\operatorname{Haar}_{SU(N)}U_0)
       \le \min(1,\exp(CN^3-c(t-1)N^{-44})),\qquad t\ge1.                  \tag{1}
\]
Thus at polynomially long auxiliary times \(t\gg N^{47}\) even the complete unitary randomizes in total variation on its genuine determinant coset; unmarked local correlations at a uniform origin have the Haar/Sine limit there. The powers are deliberately coarse. This is **not** polynomially fast relaxation of the deterministic Floquet powers \(U_0^m\) or mixing on bounded physical noise times: in fact low adjoint modes survive to time \(O(N^2)\). The proof uses only four extremely low quadratures to control the all-representation gap; the exponentially small elliptic floor is used **only once**, to obtain an initial density at unit time, not as the final mixing rate.

## 1. Quantitative selection of every adjacent edge using real low-frequency controls

On \(\mathbb C^N\) let \(S=\sum_j |j\rangle\langle j+1|\) be the cyclic shift, \(Z|j\rangle=e^{2\pi i j/N}|j\rangle\). Use the four traceless Hermitian controls
\(X=\Re S,\ Y=\Im S,\ D_c=\Re Z,\ D_s=\Im Z\), all of operator norm at most one; \(\Re A=(A+A^*)/2,\ \Im A=(A-A^*)/(2i)\).
The cost of a finite product of their one-parameter rotations is the sum of the unsigned durations. Inverses have the same cost.
Take \(D=\Re(e^{i\pi/(4N)}Z)\), a real combination of the two commuting diagonal controls with coefficient sum at most two. An exact pulse \(e^{itD}\) therefore costs at most \(2|t|\). Put \(h_j=\cos(2\pi(j+1/8)/N)\) and \(\Delta_j=h_j-h_{j+1}\) cyclically. The \(N\) edge frequencies are all distinct, quantitatively:
\[
 \min_{j\ne k}|\Delta_j-\Delta_k|\ge 8/N^3 .
\]
Indeed the difference in modulus is \(4\sin(\pi/N)|\sin(\pi(j-k)/N)|\cdot|\cos(\pi(j+k+5/4)/N)|\). The first two sines are at least \(2/N\); the last is at least \(\sin(\pi/(4N))\ge1/(2N)\) because the offset from a cosine zero is at least one quarter of a lattice unit. Their absolute difference is at most \(4<2\pi\), so \(|1-e^{i(\Delta_j-\Delta_k)}|\ge c|\Delta_j-\Delta_k|\).

Let \(M=\lceil C_1N^4\rceil\) with sufficiently large universal \(C_1\) and sample integers \(0\le l<M\). The characters \(v_j(l)=e^{il\Delta_j}\) have normalized Gram \(G_{jk}=M^{-1}\sum\bar v_j(l)v_k(l)\). Off-diagonal entries are bounded by \(CN^3/M\) from a geometric sum, hence \(\|G-I\|_{\ell^\infty\to\ell^\infty}\le1/2\) and \(\|G^{-1}\|_\infty\le2\). For each \(j\) there are complex coefficients \(a_{jl}=M^{-1}\sum_k (G^{-1})_{jk}\overline{v_k(l)}\) with \(\sum_l|a_{jl}|\le2\) and
\[
 |j\rangle\langle j+1|
      =\sum_{l=0}^{M-1}a_{jl}\,e^{ilD}S e^{-ilD}.
\]
Thus each of the two individual Hermitian edge quadratures (and twice either) is an exact real **linear** combination of conjugates of \(X,Y\), with total coefficient absolute sum bounded by an absolute constant. This is not yet a statement about one finite exact product of edge pulses.

For a bounded duration edge pulse, the first-order unitary product formula using those conjugated terms and \(L\) identical rounds has operator error \(C/L\), independent of the number of terms: on one round the error is bounded by \(C(\sum|c_j|/L)^2\) by comparison of the ordinary product and exponential power series, and errors of \(L\) unitary factors telescope. Each conjugated small control is an exact low-mode word \(e^{ilD}e^{iuX}e^{-ilD}\) or its \(Y\) version. Even ignoring cancellation of consecutive diagonal conjugations, one round costs at most \(C M^2\). An edge pulse is consequently approximable to operator tolerance \(\epsilon\le1\) by a low-mode word costing \(C N^8/\epsilon\).

Successive adjacent two-row \(SU(2)\) triangularizations by columns, bottom to top, use \(O(N^2)\) Givens rotations to reduce any \(U\in SU(N)\) to diagonal. Adjacent diagonal phase differences recover its determinant-one diagonal with at most \(N-1\) further two-row rotations, choosing each phase modulo \(2\pi\). Every such \(SU(2)\) rotation has a bounded-length three-pulse Euler decomposition in the two edge quadratures (the two standard orthogonal Pauli axes). Set each pulse tolerance to \(\epsilon/(C N^2)\). By telescoping, **any target** in \(SU(N)\) is approximated to \(0<\epsilon\le1\) in operator norm by an explicit finite low-mode word of length
\[
                            C N^{12}/\epsilon.                              \tag{2}
\]
This alone would **not** control high representations; the next exact upgrade is essential.

## 2. From a polynomial approximate net to exact polynomial horizontal diameter

In the real \(d=N^2-1\) dimensional Hilbert space of traceless Hermitian matrices with unnormalized Hilbert--Schmidt norm write \(b=UDU^*\) for a Haar unitary on \(SU(N)\). Then
\[
 {\bf E}|b\rangle\langle b|=(\operatorname{Tr}D^2/d)I=(N/(2d))I .
\]
Indeed this self-adjoint operator commutes with every conjugation. Each of its real eigenspaces is invariant and thus, after multiplication by \(i\), an ideal of \(\mathfrak{su}(N)\); the latter is simple. Directly, an invariant real subspace containing a nonzero traceless Hermitian matrix contains a nonconstant diagonal by conjugation; commuting with individual Hermitian matrix units and permuting coordinates generates all off-diagonal quadratures and their diagonal differences. The claimed scalar follows from its trace, and \(\operatorname{Tr}D^2=N/2\) follows from the second roots-of-unity sum.

Choose \(M_0=\lceil C_2N^4\rceil\) independent samples. The expected **squared** Hilbert--Schmidt error of their frame average around its mean is at most \((N/2)^2/M_0\), since \(\||b\rangle\langle b|\|_{\rm HS}^2=(N/2)^2\) and cross centered terms have zero expectation. There is a deterministic sample with operator error \(\le1/(8N)\) if \(C_2\) is large enough. This probabilistic existence does not sample the actual evolving physical unitary. By (2) approximate each corresponding conjugator within \(c_1 N^{-3}\) in operator norm by a true word \(V_l\) costing at most \(CN^{15}\). Put \(B_l'=V_l D V_l^*\). Each conjugate changes by at most \(2\sqrt{N/2}\,c_1N^{-3}\) in Hilbert--Schmidt norm, so its real rank-one frame operator changes by at most \(CN\,c_1N^{-3}\). For small fixed \(c_1>0\) the exact programmed frame
\(F=M_0^{-1}\sum_l |B_l'\rangle\langle B_l'|\) satisfies \(F\ge cI/N\).

For every traceless Hermitian \(T\) use the real, linear coefficients
\[
 a_l(T)=M_0^{-1}\langle B_l',F^{-1}T\rangle,\qquad
 \sum_l a_l(T)B_l'=T,\qquad
 \ell(T):=\sum_l|a_l(T)|\le C\sqrt N\,\|T\|_{\rm HS}.
\]
The last estimate is Cauchy and \(M_0^{-1}\sum|\langle B_l',F^{-1}T\rangle|^2=\langle T,F^{-1}T\rangle\).
Set \(E(T)=\prod_l e^{i a_l(T) B_l'}\) in that fixed order. This **is** an exact finite word because each exponential is a conjugate using the already programmed \(V_l\). The total cost for \(\ell(T)\le1\) is bounded by \(CM_0N^{15}\le CN^{19}\).

We justify a uniform inverse radius independent of group representation. For \(\ell(T)\le1/8\), \(\|E(T)-I\|_{\rm op}\le e^{\ell(T)}-1<1/4\). Define the Hermitian \(L(T)=-i\log E(T)\) by the principal power series. It is traceless by continuity from zero on this star-shaped ball and \(\det E(T)=1\). Its linear part is \(T\). If \(\|T\|_{\rm HS},\|T'\|_{\rm HS}\le r\), \(C\sqrt N r\le1/8\), the nonlinear remainder obeys
\[
 \|(L(T)-T)-(L(T')-T')\|_{\rm HS}
              \le C N^{3/2}r\,\|T-T'\|_{\rm HS}.                           \tag{3}
\]
For explicit estimates write \(T_s=T'+s(T-T')\). In the derivative of the product-exponential power series, the homogeneous terms of degree at least two have operator norm bounded by \((e^{\ell(T_s)}-1)\ell(T-T')\): sum the terms in the expansion using the coefficient absolute sums, inserting one differentiated coefficient. The norm of \(E'(T_s)\) along this path is at most \(e^{\ell(T_s)}\ell(T-T')\). Differentiating the powers of \(E-I\) of order at least two in the logarithm series bounds their operator norm by \(C\|E-I\|\,\|E'\|\). Multiply by \(\sqrt N\) to pass to Hilbert--Schmidt and integrate to get (3).

Fix \(r=c_2N^{-3/2}\) with \(c_2\) small. For \(\|Y\|_{\rm HS}\le r/2\), the map \(T\mapsto Y-(L(T)-T)\) maps the closed radius-\(r\) ball into itself and is a contraction by (3). Its fixed point gives *exactly* \(e^{iY}=E(T)\). Finally every determinant-one unitary admits a traceless Hermitian logarithm with Hilbert--Schmidt norm at most \(3\pi\sqrt N\): take principal angle lifts, whose sum is \(2\pi k\), and shift \(|k|\) distinct angles by \(\mp2\pi\). Split this logarithm into \(O(N^2)\) pieces of length at most \(r/2\). We have proved the **exact, all-target** diameter bound
\[
 \sup_{U\in SU(N)}\inf\{\hbox{four-control word length representing }U
       \text{ exactly}\}\le C N^{21}.                                      \tag{4}
\]
It does not extrapolate an operator-norm approximation to an arbitrarily high representation.

## 3. Poincaré comparison and the one-time smoothing bill

For any strongly continuous unitary representation \(\pi\) of \(SU(N)\) and any vector differentiable along the four controls \(A_j\), telescoping an exact word gives
\[
 \|\pi(U)v-v\|\le C N^{21}
       \Big(\sum_{j=1}^4\|d\pi(iA_j)v\|^2\Big)^{1/2}.
\]
Importantly the derivative acts on the **original** \(v\) in each term: all earlier word factors are unitary and can be dropped from the norm. Haar integration of the square yields twice the squared distance to invariant vectors on the left. On the physical process, each of the four normalized Hermitian axes \(\sqrt{2/N}\,A_j\) is exactly a covariance eigenvector of the true \(H\), of eigenvalue \(q_{(1,0)}\) or \(q_{(0,1)}\) bounded below by an absolute positive constant by the actual Gaussian symbol. The four axes are orthonormal for odd \(N\ge3\). Including the \(1/(2N)\) in the diffusion generator gives Dirichlet form at least \(cN^{-2}\sum_j\|d\pi(iA_j)v\|^2\). Thus the gap is at least \(cN^{-44}\). In the regular representation this applies to all mean-zero functions by the smooth core and closure of the form. It yields \(L^2\) contraction \(e^{-cN^{-44}t}\) on mean-zero densities by integration by parts for the symmetric invariant sum of squares.

From a point mass we still need an initial density. At time one, §4 of 0dbb27fc adds a scalar Brownian phase; the full \(U(N)\) law is a convolution with normalized isotropic heat at time \(s=q_{\min}\ge c e^{-\pi N}\). Thus its projection to \(PU(N)\) has density bounded by the supremum of that isotropic kernel. For completeness, with \(\ell=\max|\lambda_i|\) in the full unitary character expansion of that source, the Weyl dimension is at most \((1+2\ell)^{N(N-1)/2}\), the number at that \(\ell\) at most \((1+2\ell)^N\), and the Casimir is at least \(\ell^2/(2N)\). Hence
\[
 \sup |p_s|\le\sum_{\ell\ge0}(1+2\ell)^{N^2+N}
                     e^{-s\ell^2/(2N)}\le \exp(CN^3).
\]
For the last inequality bound the polynomial times half the Gaussian by its scalar maximum (log at most \(C N^2\log(CN^3/s)\)), and sum the remaining Gaussian at cost \(C(1+\sqrt{N/s})\). The independent scalar phase changes **nothing** after projection. The original process itself is on \(SU(N)U_0\); translate by \(U_0^{-1}\). Since \(SU(N)\longrightarrow PU(N)\) has precisely \(N\) central elements in each fibre, domination upstairs costs at most a factor \(N\): the Haar measure of the projection of a set \(E\) equals the Haar measure upstairs of the union of its \(N\) central translates, hence is at most \(N\,\mathrm{Haar}_{SU(N)}(E)\). This gives an \(L^\infty\), hence \(L^2\), density bound \(\exp(CN^3)\) at time one on the **whole SU coset**. The slow central Brownian on \(U(N)\) is not used to mix that scalar direction and no determinant randomization is claimed. Apply the full-SU gap for the remaining time and use \(L^1\le L^2\), obtaining (1).

At a uniform independent angular origin, \(SU(N)U_0\) Haar has the same unmarked differences as \(U(N)\) Haar (adding an independent uniform phase produces exactly Haar on \(U(N)\)). The unfolded kernel of the latter is \(N^{-1}\sum_{l=0}^{N-1}e^{2\pi il(x-y)/N}\); up to a diagonal gauge it converges to the sine kernel on compact sets by the Riemann sum. The usual finite correlation determinant follows directly from the squared Weyl Vandermonde and Fourier orthogonality. Fixed compact \(k\)-point integrals of the actual finite configurations are bounded by \(C_{k,f}N^k\); the exponentially small right-hand side of (1) at \(t\gg N^{47}\) beats this factor. No comparison from such long auxiliary times to a bounded time or the unperturbed spectrum has been established.

**Prior scope.** Four-control qualitative controllability by resolving transition frequencies has classical relatives, for example Schirmer, Fu and Solomon, [Phys. Rev. A 63, 063410 (2001)](https://doi.org/10.1103/PhysRevA.63.063410); no result from that paper is imported. The quantitative separation, exact polynomial diameter repair, simultaneous all-representation bound and complete native diffusion convergence are derived here. Direct previous input: 0dbb27fc for the true physical covariance and its finite isotropic regularity calculation (and hence its prior TRACE556/TRACE2460 inputs). No new external scientific contract.
