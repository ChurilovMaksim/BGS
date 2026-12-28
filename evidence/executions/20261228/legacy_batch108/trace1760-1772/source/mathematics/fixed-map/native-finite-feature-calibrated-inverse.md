# Finite scalar-feature calibrated one-step inverse at the literal physical coupling

**Companion to BGS-TRACE-1770.** Explicit dimension-independent moment contractions; weaker precision than full-adjoint data.

**New compressed-data corollary.** For a fixed finite native score support, it is not necessary to know the full \(N^2\)-dimensional operator-valued compatible moments in order to recover a calibrated score at fixed small physical \(\tau\). A dimension-independent set of scalar contractions of their first four degrees suffices. This statement concerns actual compatible **one-step** return data; we do not infer those contractions from conditional Heisenberg-time Haar or other averaged laws.

Keep the conditions of native-fixed-physical-coupling-calibrated-inverse.md: a fixed support \(S\subset\mathbb Z^2\setminus\{0\}\) of size s and maximal \(\ell^1\)-radius \(L\ge1\), no alias modulo odd \(N\ge2L\), centered Hermitian scores with coefficient \(\ell^1\) mass at most \(M\ge1\), common bare \(M_N\), actual \(B(y)=e^{iN\tau A(y)}M_N\), and \(0<|\tau|\), \(4(s+1)(7L^2)^2 M|\tau|\le1\). These hold for the literal fixed \(10^{-80}\) and the bounded native support class. The four physical h=0, m=1 compatible points are \(H=(\frac12\mathbb Z/\mathbb Z)^2\).

Let \(P_j\) be the orthogonal projection in normalized Hilbert--Schmidt space onto \(\operatorname{span}\{W_{v+e_j}:v\in S\}\), for \(j=1,2\). Put \(Q_j=M_N^* W_{e_j}M_N\). Define a real vector feature \(Y(A,y)\in\mathbb R^{D_0}\), \(D_0=4s\), by the real and imaginary parts of the \(2s\) complex numbers
\[
  \frac1{\sqrt2}\langle W_{v+e_j},\operatorname{Ad}(B(y))Q_j\rangle_{2,N}
   =\frac1{\sqrt2}\langle W_{v+e_j},
             \operatorname{Ad}(e^{iN\tau A(y)})W_{e_j}\rangle_{2,N},
         \quad v\in S,\ j=1,2 .
\tag{1}
\]
Every feature vector has Euclidean norm at most one by orthogonal projection, unitary conjugation and the normalizing factor \(\sqrt2\).

For each \(r=1,2,3,4\), use the real feature moment tensor \(\Gamma_r(A)=\frac14\sum_{y\in H}Y(A,y)^{\otimes r}\), with its Euclidean tensor norm. These are finitely many scalar measurements, at most \(\sum_{r=1}^4(4s)^r\) real entries, independent of \(N\). Suppose
\[
          \max_{1\le r\le4}\|\Gamma_r(A')-\Gamma_r(A)\|_{\ell^2}
                   \le\varepsilon.
\tag{2}
\]
Then there exists \(y_0\in H\) with
\[
                \|g'-g\,e(\,\cdot\,\cdot y_0)\|_{\ell^2(S)}
                   \le \frac{32(147\varepsilon)^{1/4}}{\sqrt2|\tau|}.
\tag{3}
\]
If the two fixed complex calibration coefficients specified in native-one-step-calibrated-inverse.md have independent parity and a lower bound in magnitude, and are exactly matched (or accurate within the corresponding strict triangle-inequality margin), then sufficiently small \(\varepsilon\) selects \(y_0=0\). At the literal fixed \(\tau\), any sequence \(\varepsilon_N\to0\) eventually satisfies the exact-calibration threshold.

For a calibrated finite-feature comparator, the original high-band square-root energy difference is \(O_w(N^{5/2}\varepsilon^{1/4})\): precision \(o(N^{-10})\) suffices for transfer of a bounded canonical limit; \(o(N^{-12})\) suffices for unconditional additive energy transfer. These are worse than the direct full-adjoint moment precision \(o(N^{-6})\) and \(o(N^{-8})\), respectively. The **finite projections do not themselves give full physical adjoint norm proximity**, and it is essential not to use the latter improved bounds for these compressed data.

## Proof

**Uniform metric of feature vectors.** By the exact scaled Weyl proof of Theorem A in native-fixed-physical-coupling-calibrated-inverse.md, the leading generator difference on \(W_{e_j}\) is \(iN\sum_{v\in S}d_v[W_v,W_{e_j}]\), where d is the coefficient difference after absorbing the chosen position phases. Every leading term lies in \(\operatorname{ran}P_j\), and its distinct shifted labels are HS orthogonal. The direct-sum norm of the two leading terms at time \(\tau\) is at least \(4|\tau|\|d\|_{\ell^2}\). The direct-sum norm of the difference of all higher terms is at most \(8\sqrt{2s}\,C^2 M\tau^2\|d\|_{\ell^2}\) with \(C=7L^2\), as proved using exact ordered scaled commutators and the difference-telescoping coefficient bound \(r C^r r! M^{r-1}\|d\|_1\). Each \(P_j\) is contractive, so these remainder bounds remain valid after projection. With the stated physical-time smallness the sum of remainders is at most \(2|\tau|\|d\|_{\ell^2}\). The factor \(1/\sqrt2\) in (1) therefore gives
\[
         \|Y(A',y')-Y(A,y)\|_{\ell^2}
       \ge\sqrt2|\tau|\,
            \|(g'_v e(v\cdot y')-g_v e(v\cdot y))_{v\in S}\|_{\ell^2}.
\tag{4}
\]
This is a dimension-free inverse on the finite real feature vector, not an operator inverse assumed from projection.

**Scalarization of four vector atoms.** Let Z be a candidate feature atom and d its distance to the four original feature atoms \(Y_j\). If \(d>0\), for each j choose the real unit functional \(\ell_j\) directed along \(Z-Y_j\), so \(\ell_j(Z-Y_j)\ge d\). Set \(\ell=\frac14\sum_j t_j\ell_j\) with independent \(t_j\) uniform on \([-1,1]\). Its operator norm as a real vector functional is at most one. Conditional on the other coefficients, the probability of \(|\ell(Z-Y_j)|\le d/32\) is at most \(1/8\); the union over four j has probability at most \(1/2\). Choose a realization giving all absolute differences greater than \(d/32\). Its tensor powers are norm at most one under the Euclidean tensor norm. Thus (2) gives differences of the four scalar power sums of at most \(4\varepsilon\), and all scalar atom values are in \([-1,1]\). Newton's identity gives successive elementary coefficient differences bounded by \(4,18,44,81\) times \(\varepsilon\), sum \(147\varepsilon\), exactly as in the full one-step moment proof. Evaluate the original monic degree-four scalar polynomial at the candidate scalar root; its value is at most \(147\varepsilon\) but greater than \((d/32)^4\). Hence \(d\le32(147\varepsilon)^{1/4}\). Apply this to candidate y′=0 and use (4), proving (3). The reverse Hausdorff containment also holds, but no multiplicity-stability claim is needed. The parity calibration is then the same sign argument.

**Actual moment contractions, fixed data dimension.** Each complex coordinate in (1) is a scalar matrix coefficient of the actual \(\operatorname{Ad}B(y)\) using fixed normalized unit HS probes. Its conjugate is another such coefficient:
\[
 \overline{\langle W, \operatorname{Ad}(B)Q\rangle_{2,N}}
          = \langle W^*, \operatorname{Ad}(B)Q^*\rangle_{2,N}.
\]
Thus every real or imaginary coordinate is a sum of two such coefficients with factors \(1/(2\sqrt2)\) or \(\pm1/(2i\sqrt2)\). Products of r coordinates followed by uniform y averaging are fixed linear combinations (at most \(2^r\) summands) of the physical r-th balanced moment contractions, each evaluated on specified tensor unit probes. Clearing these finitely many real/imag combinations incurs no N-dependent norm factor. If instead of the Euclidean tensor-error bound (2) each measured real entry has absolute error at most \(\eta\), then \(\varepsilon\le D_0^2\eta\) works because \(r\le4\) and the tensor has \(D_0^r\) entries. If the underlying raw complex contractions are accurate to \(\eta\), the coordinate errors are no greater, from the sum of absolute coefficients. With fixed S, these constants do not grow with N. In particular full knowledge of the moments is unnecessary for this calibrated inverse.

**Precision needed for canonical transfer.** Once \(y_0=0\), HS orthogonality gives \(\|A'(0)-A(0)\|_{2,N}=\|d\|_{\ell^2}\). Real unitary Duhamel in the normalized HS norm therefore gives
\[
 \|B'-B\|_{2,N}
 \le N|\tau|\|d\|_{\ell^2}
 \le (N/\sqrt2)\,32(147\varepsilon)^{1/4}.
\]
By unitary telescoping and \(|N^{-1}\operatorname{Tr}X|\le\|X\|_{2,N}\), the original weighted canonical square-root difference is at most this norm times \((\sum_m m^2w(m/N))^{1/2}=O_w(N^{3/2})\). This proves \(O_w(N^{5/2}\varepsilon^{1/4})\), and by \({\cal V}_N\le\sum w=O(N)\) gives absolute difference \(O_w(N^3\varepsilon^{1/4})\). There is no justification to remove the factor N by a direct Ad distance: projected features do not determine the full adjoint norm with that same error. A local weak random-origin Laplace transfer similarly holds at \(\varepsilon=o(N^{-8})\) from this HS comparison: for normal unitaries the eigenvector overlap squares form a doubly stochastic matrix whose squared-chord transport cost equals the Frobenius squared difference; choose a permutation with no larger cost by finite Birkhoff decomposition. The average unfolded shortest angular displacement is therefore \(O(N\|B'-B\|_{2,N})=o(1)\). Integrating a Lipschitz compact Laplace test over the common uniform circular origin bounds the expected difference by this average displacement times the \(L^1\)-variation of the (periodized) test function. Continuous compact nonnegative tests follow by uniform Lipschitz approximation and exact unit intensity. This transfers a known weak limit under these conditions but does not establish one.

**Consequence and boundary.** The exact original calibrated symbol class has a finite-dimensional metric signature in the actual one-step fibres, with data dimension independent of N, stable at the literal fixed coupling. The complete full-moment inverse theorem remains stronger if its full tensor norm is available, since its selected original projective atom then directly supplies the phase-invariant canonical stability at precision \(o(N^{-6})\). Neither theorem supplies the needed one-step data from the currently controlled long-time quantities or derives the physical pin's microscopic law without an additional dynamical argument.
