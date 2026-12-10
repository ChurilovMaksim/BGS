# The finite-band law of a physical phase compression

**BGS-TRACE-401 (scoped).**

For the unmodified odd-dimensional cat map at the literal coupling \(\tau=10^{-80}\), let \(H_N\) be the actual centered Hermitian edge, \(B_T=\sum_{j=0}^{T-1}U_N^{-j}H_NU_N^j\), and \(P=P_A\) the exact Floquet spectral projector onto an arc in **turns** of length \(w\). Use \(n_A=\operatorname{rank}P\) and normalized ambient trace \(\operatorname{tr}_N\). The classical observable \(h\) is real centered Hölder and has strictly positive Green–Kubo variance \(v\), as in [the global thermal theorem](physical_edge_operator_thermodynamics.md).

**Theorem.** Suppose
\[
  T=T_N\longrightarrow\infty,\qquad T=o(\log N),\qquad wT\longrightarrow\xi\in(0,\infty).
\]
In particular \(w\log N\to\infty\), \(n_A\sim Nw\). The empirical **signed eigenvalue law on \(\operatorname{ran}P\)** of the actual Hermitian compression \(P B_T P/\sqrt T\) converges weakly and in every fixed moment to a symmetric deterministic law \(\Gamma_{\xi,v}\), uniformly in the choice of phase center. The same model and no averaging over dimension, coupling or eigenphase examples is used. It is not the conditional sequential measurement law, which is Gaussian on these windows.

Here is an explicit probability formula for all moments. Let \(q(u)=(\sin\pi u/(\pi u))^2\), of integral one. For each pairing \(\pi\) of the cyclic slots \(\{1,\ldots,2p\}\), name its pairs \((a_i,b_i)\), \(a_i<b_i\), and take independent \(D_i\) with density \(q\). Put
\[
 c_j=\sum_{i:a_i<j\le b_i}D_i,\qquad
 \operatorname{span}(c)=\max_j c_j-\min_j c_j .
\]
Then the odd moments vanish and
\[
 m_{2p}(\xi,v)
   =v^p\sum_{\pi}\mathbb E\big[\, (1-\operatorname{span}(c)/\xi)_+\,\big],
 \qquad 0\le m_{2p}\le (2p-1)!!\,v^p.                                      \tag{1}
\]
These are the moments of a band compression of the stationary Gaussian moving-increment process \(\sqrt v[W(t+1)-W(t)]\), in the precise finite Fourier/Wick sense below. Equivalently they are the limiting expected normalized trace moments of a specified Gaussian Hermitian Toeplitz ensemble with sinc-modulated diagonals; existence and uniqueness do not rest on defining an unbounded infinite-volume random operator.

In particular \(m_2=v g(\xi)\), \(g(\xi)=\int (1-|u|/\xi)_+q(u)\,du\), in agreement with [the independent variance proof](physical_edge_phase_boundary.md). This family is provably **not Gaussian** at every \(0<\xi\le 3/10\), and also at all sufficiently large finite \(\xi\), even after adjustment to its own variance. The sign of its excess fourth moment changes; a Gaussian fourth moment alone cannot classify all intermediate \(\xi\).

### 1. Phase-window regularization without a hidden rate assumption

Write \(X=B_T/\sqrt T\). By [the mixed phase/thermal comparison and its subwindow extension](physical_edge_phase_localization.md), for each fixed integer \(k\ge1\) the positive phase measure
\[
 \sigma_{N,k}(I)=\operatorname{tr}_N(P_I |X|^k)
\quad\hbox{satisfies}\quad \sigma_{N,k}(I)\le C_k (|I|+1/L),
\quad L=\lfloor c_L\log N\rfloor.                                              \tag{2}
\]
Indeed \(|x|^k\le C_k(e^x+e^{-x})\); the bound for all arcs follows from the real positive majorant comparison and the uniform classical partitions at \(s=\pm1/\sqrt T\). Its proof uses only the *upper* short-time bound on \(T\).

For complex functions \(F_i\) of phase (viewed as commuting normal operators, not as commuting with \(X\)), normalized Schatten Hölder gives
\[
 \left|\operatorname{tr}_N(F_1 X\cdots F_k X)\right|
 \le \prod_{i=1}^{k}
 [\|F_i\|_\infty^{k-1}\operatorname{tr}_N(|F_i||X|^k)]^{1/k}.                 \tag{3}
\]
To see this, split \(X\) into half-powers of \(|X|\) and its sign contraction, then use Schatten Hölder on the \(k\) sandwiched factors. For each factor set \(Y=|F_i|^{1/2}|X|^{1/2}\); \(\||X|^{1/2}F_i|X|^{1/2}\|_k\le\|Y\|_{2k}^2\) by polar decomposition and Hölder. In any eigenvector \(e\) of \(YY^*\) its eigenvalue is \(\langle z,|X|z\rangle\) with \(z=|F_i|^{1/2}e\). Scalar spectral Jensen gives its \(k\)-th power at most \(\|F_i\|_\infty^{k-1}\langle z,|X|^kz\rangle\) (trivial when \(z=0\)); sum over \(e\). No operator convexity in exponent \(k\) was assumed.

Now let \(F_D\) be the positive Fejér kernel of mass one and coefficients \((1-|n|/D)_+\), \(D=\lfloor MT\rfloor\) for **fixed** \(M\ge1\), and set \(p={\bf1}_A*F_D\), \(0\le p\le1\). Pointwise \(|p-{\bf1}_A|\le\int F_D(t){\bf1}_{A\triangle(A+t)}dt\), also for a fixed choice of endpoints. That difference is at most two arcs of total length at most \(2\min(w,\|t\|)\). Applying (2),
\[
 \int |p-{\bf1}_A|\,d\sigma_{N,k}
 \ll_k \frac{1+\log(1+Dw)}{D}+\frac1L.                                       \tag{4}
\]
Here \(F_D(t)\ll \min(D,1/(D\|t\|^2))\); split at \(1/D,w\), or use the trivial bound when \(Dw<1\). Also \(\int p\,d\sigma_{N,k}\ll w+1/L\) directly by translating the arc and averaging. By telescoping one factor at a time in (3), the difference between the \(w^{-1}\)-normalized traces of \((P X)^k\) and \((p(U)X)^k\) is at most a constant times
\[
 \left(\frac{1+\log(1+Dw)}{Dw}+\frac1{wL}\right)^{1/k}
       (1+1/(wL))^{(k-1)/k}.                                                    \tag{5}
\]
It tends to zero **first** in \(\limsup_N\), **then** \(M\to\infty\). Hard moment normalization is \(N/n_A=(1+o(1))/w\) because sharp counts and (2) at \(k=0\) come from the same phase theorem; the moment is \(O_k(1)\) after normalization by (3). This order of limits avoids any requirement that \((\log N)/T\) outgrow a power of \(T\).

### 2. Balanced multi-time words and the actual classical invariance principle

For fixed \(M,k\) and \(|n_i|<D\), put \(n=\sum_i n_i\). Cyclically collecting \(U^n\) on the left yields precisely, for some \(\epsilon_k>0\),
\[
 \operatorname{tr}_N(U^{n_1}X\cdots U^{n_k}X)
 ={\bf1}_{n=0}\int\prod_{j=1}^k
            \frac{b_T(F^{t_j}x)}{\sqrt T}\,dx +O_{k,M}(N^{-\epsilon_k}),        \tag{6}
\]
where the times \(t_j\) on balance are the partial sums \(n_1+\cdots+n_j\), up to a common reversal/shift harmless for the Gaussian limit. To justify the uniform power: replace every \(X\) by the real smooth ordinary Weyl cutoff of \(b_{R,T}/\sqrt T\), \(R=c_{R,k}\log N\) as in [the global time-window estimates (6)](physical_edge_operator_thermodynamics.md), with
\(\|B_T-\mathrm{Op}(b_{R,T})\|\ll T(\lambda^{-R}+N^{-1}e^{C(R+T)})\).
The \(k\) replacement errors in norm cost only a fixed power of \(T\) besides this error. Egorov at the conjugation times (at most \(kD\)) and \(k-1\) ordinary Weyl products give norm defect \(O_k(N^{-1}e^{C_k(R+T+kD)})\), after increasing \(C_k\). The surviving finite symbol has \(C^4\) norm at most \(C_k e^{C_k(R+T+kD)}\). At \(n=0\) take the integral with a negligible Weyl trace alias error and replace all truncated scalar sums by \(b_T\), costing \(O_k(T^{C_k}\lambda^{-R})\). At \(n\ne0\) use the all-odd smooth-inserted FM-007 estimate (6) of [the phase note](physical_edge_phase_localization.md). Because \(kD=O_{k,M}(T)=o(\log N)\), choosing \(c_{R,k}>0\) small leaves an \(N\)-power margin for every fixed \(M,k\). There is no growing-order Egorov assertion. The cutoff here is an analysis tool, not a change to the actual edge.

For bounded real \(s_j\), on integer lattice sequences \(t_j/T\to s_j\), the joint product integral in (6) converges to \(\mathbb E\prod_j Y(s_j)\), with
\[
  Y(s)=\sqrt v\,[W(s+1)-W(s)],\qquad
  \mathbb EY(s)Y(t)=v(1-|s-t|)_+ .
\]
Indeed the physical mixing Anosov map has area as equilibrium for its Hölder geometric potential, and the centered literal \(h\) is Hölder. The [Melbourne–Nicol Axiom A invariance principle, Theorem 1.3](https://arxiv.org/pdf/math/0606535#page=2) applies with error exponent strictly below \(1/2\); the variance is the Green–Kubo value. Translate all times by a common \(O(T)\) integer to make them nonnegative, using invariance of area. Hence the increments converge jointly even when some endpoints coalesce. The argument can equivalently use the functional CLT on compact time intervals; orientation reversal does not change this limiting stationary Gaussian process. The area partitions at tilts \(\pm u/\sqrt T\) are bounded for every fixed \(u\) by the real pressure estimate. Stationarity and Hölder's inequality give uniform integrability of the products, so the convergence is of moments. Sequential compactness of the rescaled time arrays and continuity of the Gaussian moment make this convergence uniform on every fixed compact array of rescaled offsets.

### 3. From centered Fejér sums to the positive pairing law

With \(a\) the arc center, the coefficient of \(p\) at \(n\) is \(w e^{-2\pi i n a}\operatorname{sinc}(\pi nw)(1-|n|/D)_+\), \(\operatorname{sinc}(t)=\sin(t)/t\). The center phase cancels on \(n_1+\cdots+n_k=0\). Summing the power error of (6) after division by \(w\) costs at most \(N^{-\epsilon_k}w^{-1}(2Dw+O(w))^k=o(1)\). On balance put \(y_i=n_i/T\), \(y_k=-\sum_{j<k}y_j\), \(s_i=y_1+\cdots+y_i\). Riemann summation with the preceding uniform convergence gives
\[
 \frac1\xi\int_{\mathbb R^{k-1}}\prod_{i=1}^k
  \left[\widehat{\mathbf1}_{[-\xi/2,\xi/2]}(y_i)
               (1-|y_i|/M)_+\right]\mathbb E\prod_{i=1}^k Y(s_i)\,
      dy_1\cdots dy_{k-1}.                                                     \tag{7}
\]
Here the Jacobian means that \(k-1\) coordinates are free, not Euclidean surface area in the balanced hyperplane. Gaussian moments on all time arrays are uniformly bounded. For \(k\ge2\), the unrestricted product of absolute Fourier factors is integrable on this hyperplane by generalized Young: \(\widehat{\mathbf1}_{[-\xi/2,\xi/2]}\in L^{k/(k-1)}\), and the convolution of \(k\) such absolute functions at zero is bounded by the product of those norms (equivalently apply Young then Hölder in the last variable). For \(k=1\) the balanced term is simply the centered mean. Dominated convergence now removes the cutoff \(M\to\infty\) in (7), in agreement with (5). In particular all odd limiting moments vanish.

For \(k=2p\), Wick's formula expands the Gaussian moment in (7) into pairings. The Fourier spectral density of \(v(1-|s|)_+\) is \(v q(u)\). In each pair insert its Fourier integral. Fubini is valid by the preceding absolute convolution bound and \(q\in L^1\). The product phase contains the partial-sum differences \(s_{a_i}-s_{b_i}=-\sum_{a_i<j\le b_i}y_j\). After changing the sign of the independent symmetric \(D_i\), the balanced Fourier integral becomes
\[
  \int_{\mathbb R}\prod_{j=1}^{2p}{\bf1}_{[-\xi/2,\xi/2]}(x+c_j)\,dx
       =(\xi-\operatorname{span}(c))_+ .
\]
For a direct justification mollify the interval by a Gaussian first, apply the Fourier product/convolution formula to Schwartz functions, then pass to the limit using the same balanced absolute Fourier bound and ordinary \(L^1\) convergence of the bounded physical factors (telescoping products). Division by \(\xi\) proves (1). The upper bound in (1) gives Carleman determinacy, and the finite compression laws are tight and uniformly integrable in every fixed power by (2),(3); hence the moment limits determine genuine weak convergence of probability measures. Since all bounds and balanced centers are uniform this applies to any moving phase centers.

### 4. Explicit fourth moment and opposite non-Gaussian regimes

Let \(D_1,D_2\) be independent with density \(q\), \(A_1=|D_1|,\ A_2=|D_2|\), and \(p(t)=(1-t)_+\) for \(t\ge0\). Two noncrossing pairings have the span of \(\{0,D_1,D_2\}\) in distribution; the crossing has the span of \(\{0,D_1,D_2,D_1+D_2\}\), exactly \(A_1+A_2\). Averaging the independent signs gives
\[
 m_4/v^2=\mathbb E\left[
 p(\max(A_1,A_2)/\xi)+2p((A_1+A_2)/\xi)\right],
 \qquad m_2/v=\mathbb E p(A_1/\xi).                                            \tag{8}
\]
Equivalently, with \(s(u)=v q(u)\) and \(I=[0,\xi]\), the two noncrossing terms total \(2\xi^{-1}\int_I(\int_I s(x-y)\,dy)^2dx\). The crossing is
\(\xi^{-1}\int_{I^3}{\bf1}_I(x_1+x_3-x_2)s(x_1-x_2)s(x_2-x_3)dx_1dx_2dx_3\).

For each pairing set \(D_i=\xi u_i\) in its integral. The surviving path has \(|u_i|\le1\), since a slot change across each endpoint of a pair is precisely \(\pm u_i\) (including the cyclic closing step). The two unweighted noncrossing integrals are 1 each, by integrating the common starting position in \([0,1]\) then two unconstrained positions there. The crossing contributes \(\int (1-|x|-|y|)_+ dxdy=2/3\). Since \(q\le1\), \(m_4\le(8/3)v^2\xi^2\); since \(q\) is the transform of the triangle, \(\cos t\ge1-t^2/2\) gives \(q(u)\ge1-\pi^2u^2/3\) and \(m_2\ge v\xi(1-\pi^2\xi^2/18)\). Thus \(m_4<3m_2^2\) throughout \(0<\xi\le3/10\) (use \(\pi^2<10\), \(3(19/20)^2>8/3\)) and \(m_4/m_2^2\to8/3\) as \(\xi\downarrow0\).

For the other sign, set \(a=\min(A_1,A_2)/\xi,\ b=\max(A_1,A_2)/\xi\). The bracket \(p(b)+2p(a+b)-3p(a)p(b)\) vanishes if \(b\ge1\). For \(b<1,\ a+b\le1\) it equals \(a(1-3b)\); for \(b<1,\ a+b>1\) it equals \((1-b)(-2+3a)\), with \(1-b<a\). Thus its absolute value is at most \(2a\). Multiplying by \(\xi\) it converges pointwise to \(\min(A_1,A_2)\); this is integrable since \(\Pr(A_1>x)=O(1/x)\) and the two copies are independent. Dominated convergence gives the strict positive constant
\[
 \lim_{\xi\to\infty}\frac{\xi}{v^2}(m_4-3m_2^2)
      =\mathbb E\min(A_1,A_2)>0 .                                              \tag{9}
\]
The constant is exactly \(2/\pi^2\). Indeed
\[
 \min(|x|,|y|)=|x|+|y|-\tfrac12(|x+y|+|x-y|)
 =\pi^{-2}\int_0^\infty(1-\cos 2\pi t x)(1-\cos 2\pi t y)\,\frac{dt}{t^2}.
\]
This follows from the elementary cosine integral for each fixed absolute value; its combined integrand is nonnegative, so no difference of infinite expectations is used. Tonelli and \(\widehat q(t)=(1-|t|)_+\) give \(\pi^{-2}(\int_0^1 1\,dt+\int_1^\infty t^{-2}dt)=2/\pi^2\). The moment formula is continuous for every finite positive \(\xi\). Thus at least one finite window has fourth moment exactly \(3m_2^2\); this alone neither proves nor refutes a Gaussian law there.

### 5. A concrete Gaussian Toeplitz representation and its two endpoints

For a separate random comparison, put \(\Delta=\xi/d\) and define the \(d\times d\) Hermitian Toeplitz matrix
\[
 K_{ij}=\sqrt{v\Delta}\operatorname{sinc}(\pi\Delta(i-j)) Z_{i-j},\quad
 0\le i,j<d .
\]
Here \(Z_0\) is standard real normal, \(Z_n\) for \(n>0\) are independent proper complex normals of variance one, and \(Z_{-n}=\overline{Z_n}\). Its entry covariance is determined by \(\mathbb EZ_n Z_m={\bf1}_{n=-m}\). In the expected normalized trace of \(K^{2p}\), Wick therefore forces the two signed jumps in each pair to be opposite. Given the \(p\) free integer jumps there are \((d-\operatorname{span}(c))_+\) permissible initial indices. Thus its expected moment is exactly the mesh-\(\Delta\) Riemann sum for (1), converging as \(d\to\infty\), since all contributing jumps have magnitude \(<d\). Odd expected moments vanish. For example, without sinc modulation and with \(d^{-1/2}\) normalization per diagonal, the finite expected fourth moment is exactly \(2+\operatorname{cross}(d)/d^3=8/3+1/(3d^2)\): the crossing count is the sum of squares of ordered pair counts with fixed sum, \(d^2+2\sum_{j=1}^{d-1}j^2\). No randomness is inserted into \(U_N\), and an eigenvalue-by-eigenvalue coupling with this random ensemble is not claimed.

As \(\xi\to\infty\), (1) tends termwise to \((2p-1)!!v^p\); the limiting family approaches \(\mathcal N(0,v)\). After division of the outcome by \(\sqrt{v\xi}\), as \(\xi\downarrow0\) its even moments converge instead to \(\sum_\pi\int_{[-1,1]^p}(1-\operatorname{span}(c(u)))_+\,d\mathbf u\), by the rescaling above. These are precisely the centered unit-variance unweighted Hermitian Gaussian Toeplitz limit moments (the same counting, without the sinc factors); they also coincide with the established real symmetric Toeplitz moments. Indeed in a real Gaussian Wick trace the additional same-sign identifications impose a nontrivial closing linear relation on the otherwise \(p\) free jumps whenever at least one pair is not opposite, losing one power of \(d\); zero jumps do not affect the limit. See [Bryc–Dembo–Jiang on random Toeplitz spectra](https://arxiv.org/abs/math/0307330). The small-\(\xi\) limit determines a probability law: the integral per pairing is at most 1 by integrating its starting position and then each free jump where it is first opened (each new position has available length at most 1); a weaker \(2^p\) bound also suffices for Carleman. The \(\xi\)-endpoint statements in this section are **iterated family limits**, not assertions about arbitrary simultaneous sequences \(wT\to0\) or \(wT\to\infty\) under a changed normalization. The independently proved wide-window compressed CLT is in the boundary note.

**Scope and existing results.** Short-time Egorov, the classical invariance principle, Wick calculus and unweighted random Toeplitz limits are prior tools. A [previous physical single-time kick theorem](mesoscopic_kick_toeplitz_hankel_20261208.md) has Toeplitz and Hankel laws at angularly resonant/nonresonant windows; it does not supply the finite-\(\xi\) distribution of this time-averaged literal edge. The new comparison is for eigenvalues of an actual Birkhoff-operator compression at a specified angular/time scale, not a random-matrix law of the deterministic Floquet eigenphases themselves, not Gaussian Floquet diagonals, and not a Heisenberg-time/Sine₂ theorem.
