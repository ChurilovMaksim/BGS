# Actual Schur Cauchy partition law: finite Hardy projection and native Bernoulli lower edge

For the literal physical unitary \(U_N\), zero characteristic, fixed \(\tau=10^{-80}\), \(N=41^n\), write \(D(z)=\det(I-zU_N)=\sum_{j=0}^N c_jz^j\), \(p_m=\operatorname{Tr}U_N^m\). Keep \(a\) in a compact interval \(I=[a_0,a_1]\subset(0,\infty)\), \(r=e^{-a/(2N)}\), \(x=r^2=e^{-a/N}\). All asymptotic constants may depend on \(I\) but not on the dimension or the radial point in \(I\).

Use the complete positive Schur Cauchy measure on integer partitions \(\lambda=(\lambda_1\ge\cdots\ge\lambda_N\ge0)\),
\[
 \mathbb P_{N,a}(\lambda)=Z_N(a)^{-1}x^{|\lambda|}|s_\lambda(U_N)|^2,\qquad
 Z_N(a)=\exp E_N(a),\quad E_N(a)=\sum_{m\ge1}x^m|p_m|^2/m.
 \tag{1}
\]
This is an auxiliary exact partition measure of the actual fixed spectrum, not a randomization of the map and not the original eigenangle point process. The normalization follows from Schur Cauchy, with absolute convergence for \(x<1\). Its shifted occupied sites are \(h_i=\lambda_i+N-i\), a set of \(N\) distinct nonnegative integers. Write \(X_j={\bf1}_{j\in\{h_i\}}\).

**New native result.** For some fixed \(c>0\), \(L=\lfloor c\log N\rfloor\), and \(q(a)=1-e^{-a}\), the complete law of \((X_0,\dots,X_{L-1})\) converges in total variation to independent Bernoulli \(q(a)\) variables, uniformly over \(a\in I\). In fact every specified pattern has probability within a relative factor \(1+O(LN^{-3/4})\) of the product Bernoulli probability. The partition length deficiency \(J=N-\ell(\lambda)\) has a geometric limit in total variation, uniformly on \(I\), with exact universal tail bound \(\mathbb P(J\ge k)\le q(a)^k\). The theorem controls a complete lower edge of a whole secular partition, not a selected primitive family. It gives no unconditional macroscopic partition-size or canonical BGS limit.

## 1. Exact full determinantal law from Schur alternants

Let the physical eigenvalues be \(u_1,\dots,u_N\), simple by FM-008 on this tower. The algebraic identities also hold for all finite unitary spectra, with repeated roots handled by continuity. Consider the operator \(A:\mathbb C^N\to\ell^2(\mathbb Z_{\ge0})\) with entries \(A_{j,i}=r^j u_i^j\), and \(C=A^*A\). Since the roots are distinct, the first \(N\) rows form an invertible Vandermonde times a diagonal matrix, so \(C\) is positive definite. The Schur alternant formula gives for any increasing set \(S\) of \(N\) nonnegative integer sites
\[
 |\det A_S|^2=x^{\sum_{h\in S}h}|\Delta(u)|^2|s_{\lambda(S)}(U_N)|^2.
\]
Here \(\sum h=|\lambda(S)|+N(N-1)/2\); the order reversal of the rows changes only a sign. Finite truncation of \(A\), ordinary Cauchy--Binet and monotone convergence give \(\sum_S|\det A_S|^2=\det C\). Hence (1) is exactly the projection determinantal measure with kernel
\[
 K=A(A^*A)^{-1}A^*,\qquad \mathbb P(\{h_i\}=S)=\det K_S.
 \tag{2}
\]
For a bounded finitely supported diagonal weight \(t_j\), expanding the Cauchy--Binet formula after multiplication of row weights by \(1+t_j\) gives
\[
 \mathbb E\prod_j(1+t_jX_j)
 =\det_{\mathbb C^N}(I+C^{-1}A^*\operatorname{diag}(t)A)
 =\sum_{T}\det K_T\prod_{j\in T}t_j.
\]
The final sum is over subsets of the weight support, by finite Sylvester determinant formula. This proves all cylinder inclusion formulas, not merely the complete set probabilities.

Define the finite inner Blaschke function
\[
 B(z)=\frac{D_r^*(z)}{D_r(z)},\qquad
 D_r(z)=D(rz),\qquad D_r^*(z)=z^N\overline{D_r(1/\bar z)},\qquad
 B(z)=\sum_{j\ge0}\beta_j z^j .
 \tag{3}
\]
The column vectors of \(A\), viewed as Hardy functions, are the reproducing kernels \(1/(1-r u_i z)\) at the zeros \(r\bar u_i\) of \(B\). They are orthogonal to \(BH^2\) by evaluation. The orthogonal complement \(H^2\ominus BH^2\) has dimension \(N\): for a single Blaschke factor its complement is the one-dimensional evaluation line, and an inner-product-preserving multiplication gives \(K_{B_1B_2}=K_{B_1}\oplus B_1K_{B_2}\). Thus the span of the \(N\) independent columns is this full Hardy model space. Its reproducing kernel is
\[
 \sum_{j,k\ge0}K_{jk}z^j\bar w^k
   =\frac{1-B(z)\overline{B(w)}}{1-z\bar w},
 \qquad
 K_{jk}=\delta_{jk}-\sum_{v=0}^{\min(j,k)}\beta_{j-v}\overline{\beta_{k-v}}.
 \tag{4}
\]
Indeed subtract from the ordinary Hardy reproducing kernel the kernel of \(BH^2\), which is multiplied by \(B(z)\overline{B(w)}\). For general repeated unitary roots, approximate by distinct points: the coefficients (4) are continuous at fixed \(r<1\) and every finite cylinder inclusion probability is continuous by determinant; the Schur measure cylinders converge by dominated convergence since at fixed \(N,r\), \(|s_\lambda(U)|\le s_\lambda(1,\dots,1)\) grows at most polynomially in \(|\lambda|\) (Weyl dimension formula). This justifies general repeated-root extension without invoking singular Vandermonde inversion at a multiplicity.

## 2. Native lower edge and all-pattern relative control

The exact self-inversive symmetry \(c_{N-j}=c_N\bar c_j\), \(|c_N|=1\), gives
\[
 B(z)=\bar c_N r^N\,D(z/r)/D(rz)
     =\beta_0\exp\left(-\sum_{m\ge1}p_m(r^{-m}-r^m)z^m/m\right),\qquad
 \beta_0=\bar c_N r^N .
 \tag{5}
\]
The logarithm is valid near \(z=0\) and as a formal Taylor identity. The actual source TRACE-632, physical_native_raw_clock_pressure_prefix.md, equation (C4), gives
\[
 |p_m|\le C e^{Pm},\qquad 1\le m<Q=\lfloor\log N/P\rfloor,\quad P>0.
\]
For \(a\in I\), \(m<Q\) implies \(|r^{-m}-r^m|\le C_I m/N\), by the elementary exponential mean-value bound at \(am/(2N)=o(1)\). Take \(R=e^{-P-1}\). The truncated exponent in (5) through \(m<Q\) is bounded by \(C_I N^{-1}\sum_{m\ge1}e^{-m}\) on \(|z|=R\). Its exponential minus 1 has modulus \(O_I(N^{-1})\). By Cauchy's coefficient estimate, for \(1\le j<Q\),
\[
                   |\beta_j|\le C_I N^{-1}R^{-j}.                 \tag{6}
\]
Choose \(L=\lfloor c\log N\rfloor<Q\) with fixed \(c>0\) and \(c\log(1/R)\le1/4\). Then \(\sum_{1\le j<L}|\beta_j|\le C_I N^{-3/4}\) by geometric summation. The exact restriction of (4) to the first \(L\) sites is \(K_L=I-T_LT_L^*\), with \(T_L=(\beta_{j-k}{\bf1}_{k\le j})_{0\le j,k<L}\). Since \(\|T_L-\beta_0I\|_{\rm op}\le\sum_{1\le j<L}|\beta_j|\), it follows that
\[
                  \|K_L-q(a)I\|_{\rm op}\le C_I N^{-3/4},
 \qquad q(a)=1-|\beta_0|^2=1-e^{-a}.                              \tag{7}
\]

Here is a direct elementary finite-dimensional comparison of the entire distribution, not just its individual marginal probabilities. For any prescribed occupied subset \(S\subset\{0,\dots,L-1\}\), use the cylinder inclusion formula and inclusion-exclusion or, equivalently, expand the columns of \(K_L-I_{S^c}\) to obtain the exact pattern probability
\[
 P(S)=(-1)^{|S^c|}\det(K_L-I_{S^c}).
\]
The product probability is \(P_0(S)=q^{|S|}(1-q)^{L-|S|}>0\). Factor the diagonal invertible matrix \(D_S=qI-I_{S^c}\). Since \(q\) and \(1-q\) are bounded below uniformly on \(I\), the perturbation \(F_S=D_S^{-1}(K_L-qI)\) has operator norm \(O_I(N^{-3/4})\), regardless of the choice of \(S\). Exactly \(P(S)/P_0(S)=\det(I+F_S)\). All complex eigenvalues of \(F_S\) have modulus at most its operator norm, so expansion of their product gives
\[
 \left|P(S)/P_0(S)-1\right|
 \le(1+\|F_S\|)^L-1=O_I(LN^{-3/4}).
 \tag{8}
\]
This proves the claimed all-pattern estimate and total variation bound (one half of the sum of absolute differences), with no dependence on the number \(2^L\) of patterns. The proof uses the actual native pressure prefix, not independent eigenangles or averaging.

## 3. Exact geometric boundary law and rank truncation

By the shifted-site definition, \(J=N-\ell(\lambda)\ge k\) means exactly \(X_0=\cdots=X_{k-1}=1\), for \(0\le k\le N\). The first missing site is \(J\), including the empty partition where \(J=N\). Thus
\[
 \mathbb P(J\ge k)=\det K_{\{0,\ldots,k-1\}}\le q(a)^k.
 \tag{9}
\]
The universal bound is Hadamard's inequality for the positive semidefinite kernel, since \(K_{jj}=1-\sum_{v=0}^j|\beta_v|^2\le q(a)\). For \(k>N\) the probability is zero. The initial occupied-run law truncated at \(L\) is a deterministic function of the first \(L\) occupation variables. By (8) it is within \(O_I(LN^{-3/4})\) total variation of the truncated iid initial run, and the two discarded tails are bounded by \(2q(a)^L\). Consequently the full deficiency law is within \(O_I(LN^{-3/4}+q(a_1)^L)\) total variation of the geometric law \(\Pr(J=j)=(1-q)q^j,\ j\ge0\), uniformly on \(I\).

There is also an exact rank-\(k\) Toeplitz expression. Put \(T_k(\nu)\) for the order-\(k\) Toeplitz matrix of \(d\nu=|D(r e^{it})|^{-2}dt/(2\pi)\), with \(D_k=\det T_k(\nu)\), \(D_0=1\). Heine's integration formula and Schur Cauchy/orthogonality for \(U(k)\) give
\[
 D_k=\sum_{\ell(\lambda)\le k}x^{|\lambda|}|s_\lambda(U_N)|^2,\qquad
 \mathbb P(J\ge j)=D_{N-j}/D_N.
 \tag{10}
\]
This is consistent with the independently audited reciprocal Schur radial terminal collar theorem TRACE-2306. In its notation \(\ell_d=-\log(1-|b_d|^2)\), \(d=1,\ldots,N\), and the monic squared OPUC norm is \(\sigma_j=\prod_{d>j}(1-|b_d|^2)^{-1}\). Then \(\log D_k=\sum_{d=1}^N\min(k,d)\ell_d\), and
\[
 \log\mathbb P(J\ge j)=j\log q
  -\sum_{N-j<d<N}(d-N+j)\ell_d.
\]
Thus TRACE-2306's uniform terminal collar also gives \(\mathbb P(J\ge j)=q^j\exp(O_I(j^2N^{-3/2}))\) for \(j\le K=\lfloor c'\log N\rfloor\). The full occupation law (8) is stronger in distributional content, and was proved directly from the pressure prefix without needing the OPUC terminal recursion. Universal bound (9) holds for every finite unitary.

## 4. Exact bulk-size formulas, positive tails, and actual remaining target

The projection structure gives \(\sum_{j\ge0}K_{jj}=N\). Since \(\sum_{n\ge0}|\beta_n|^2=1\) for the inner function, (4) gives \(K_{jj}=\sum_{n>j}|\beta_n|^2\). Thus \(\sum_{n\ge1}n|\beta_n|^2=N\), and Tonelli gives
\[
 \mathbb E|\lambda|=\sum_{h\ge0}hK_{hh}-N(N-1)/2
 =\frac12\left(\sum_{n\ge1}n^2|\beta_n|^2-N^2\right).
 \tag{11}
\]
All sums are finite for fixed \(N,a>0\), because \(B\) is analytic on a neighborhood of the closed disk. The angular derivative of \(B\) on the circle has modulus equal to \(\sum_iP_{r\bar u_i}(e^{it})\), a sum of the positive Poisson kernels, by logarithmically differentiating its Blaschke factors. Its squared circle norm is \(N^2+2\sum_{m\ge1}x^m|p_m|^2\) by the scalar Poisson Fourier expansion. Parseval for \(B'\) in (11) yields exactly
\[
 \mathbb E|\lambda|=\sum_{m\ge1}x^m|p_m|^2=N^2\mu_N(a).
 \tag{12}
\]
More generally, for \(0\le t\le1\), homogeneity and Schur Cauchy give
\[
 \mathbb E t^{|\lambda|}=\frac{Z_N(xt)}{Z_N(x)}
 =\exp\left(\sum_{m\ge1}\frac{x^m|p_m|^2}{m}(t^m-1)\right).
 \tag{13}
\]
Here \(Z_N(y)\) denotes the same Schur partition sum with fugacity \(y\). Thus the *total number of boxes*, without shape information, is exactly distributed as \(\sum_{m\ge1}mY_m\) with independent Poisson variables of means \(x^m|p_m|^2/m\). The total intensity is finite at fixed radius. Also the empty partition has exactly the occupied set \(\{0,\ldots,N-1\}\), so
\[
 e^{-E_N(a)}=\mathbb P(\lambda=\varnothing)=\det K_N.
 \tag{14}
\]
This is an exact positive determinant channel for radial energy, without signed phase selection. It gives the universal clock floor by (9) and the additional elementary inequality
\[
 E_N(a)\ge -N\log q(a)+q(a)^{-1}\sum_{n=1}^{N-1}(N-n)|\beta_n|^2 .
 \tag{15}
\]
Indeed each positive diagonal at \(j<N\) is \(q-\sum_{n=1}^j|\beta_n|^2\); positivity follows since (14) is strictly positive. Apply Hadamard and \(-\log(1-y)\ge y\) termwise. This does not give the needed upper.

The global radial upper would follow from a uniform bound \(E_N(a)=O(N)\) at the actual pin, or a suitable bound on the distribution of singular values of \(T_N\) away from 1 because \(K_N=I-T_NT_N^*\). Equation (12) relates the derivative \(E_N'(a)/N=-\mu_N(a)\) to the actual shape size, and the logarithmic energy \(E_N\) is the intensity in (13). Neither follows from the entire lower-edge Bernoulli law alone. Indeed TRACE-632 gives two nonnative comparison spectra matching every actual pressure-prefix trace \(p_m\), \(m<Q\), and the determinant exactly. The lower-edge proof (5)--(8) applies to both with identical \(\beta_j\) for \(j<Q\). But the high comparison's raw energy on the macroscopic window \(N\le m\le2N\) is of order \(N^3/\log N\), giving \(\mu_N(a)\gtrsim_I N/\log N\), while the low comparison has \(O(N^2)\) energy on every length-\(N\) window uniformly up to starts \(N^3\). Summing those blocks with the radial exponential weight, and using the elementary \(N^2\) per-clock cap beyond \(N^3\), gives \(\mu_N(a)=O_I(1)\) for the low comparison. These spectra are already established nonnative comparisons, not new counterexamples or modifications to the true map. They demonstrate that even the *entire* logarithmic lower-edge determinantal law and the exact pressure prefix do not control the macroscopic Young shape size. The complete deep Hardy projection/Schur intensity still requires an actual native estimate.
