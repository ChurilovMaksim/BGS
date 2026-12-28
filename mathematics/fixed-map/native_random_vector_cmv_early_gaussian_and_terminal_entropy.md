# Native fixed-prefix random-vector CMV Gaussian law and exact terminal reciprocal-secular-derivative entropy criterion

**Registry:** BGS-TRACE-2068. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**BGS-TRACE-2068 candidate.** An auxiliary normalized complex Gaussian cyclic vector supplies random positive spectral weights of a deterministic unitary; it does not change its eigenvalues or the original point process with a uniform origin. This theorem establishes the genuinely native early fixed-prefix Verblunsky law and a terminal identity and conditional entropy limit for arbitrary deterministic simple spectra. Neither is by itself a CUE law or a proof of BGS. TRACE-2067 treats a different structural constraint, exact half-length reconstruction in the full deterministic-spectrum coefficient filtration.

Let \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), be the actual native unitary on odd dimensions. In an exact eigenbasis write \(z_i\in\mathbb S^1\), counted with multiplicity. For the auxiliary Haar complex unit vector the spectral weights are
\(w_i=E_i/\sum_{j=1}^N E_j\), \(E_i\) independent rate-one exponentials: take independent standard complex Gaussian coordinates, whose absolute squares are independent exponentials, and normalize; their complex isotropy gives Haar on the sphere. Group repeated eigenvalues if needed. Let \(\mu_N=\sum_i w_i\delta_{z_i}\), optionally rotate its full support by the same independent uniform unit scalar. The corresponding complex moments are \(m_k=\int z^k d\mu_N\). Write \(\Phi_k\) for the monic orthogonal polynomials and \(\alpha_{k-1}=-\overline{\Phi_k(0)}\) for their Verblunsky coefficients.

The following claims hold.

1. For every fixed \(l\), the actual native initial coefficient vector satisfies
\[
           \sqrt N\,(\alpha_0,\ldots,\alpha_{l-1})
                          \Longrightarrow (G_1,\ldots,G_l),          \tag{1}
\]
where the G's are independent centered proper complex Gaussians of second absolute moment one. This holds through the actual odd dimensions, allowing multiplicities; it is a law of auxiliary vector weights and optional rotation, not microscopic spectral convergence or a claim for growing l.

2. For any deterministic simple n-point circle support \(z_1,\ldots,z_n\), \(P(z)=\prod_i(z-z_i)\), with positive arbitrary weights \(w_i\), the terminal nonunit-modulus parameter has the exact identity
\[
  \boxed{\quad
   \alpha_{n-2}=\overline{P(0)}
      \frac{\sum_i z_i/(w_i|P'(z_i)|^2)}
           {\sum_i 1/(w_i|P'(z_i)|^2)} .\quad}                       \tag{2}
\]
The dual spectral measure from the last original orthonormal polynomial has weights proportional to \((w_i |P'(z_i)|^2)^{-1}\); its early parameters are the explicitly reversed original parameters up to the terminal phase.

3. For the same simple deterministic spectra in a growing sequence, with Haar complex vector weights, put
\[
       p_i=\frac{|P'(z_i)|^{-2}}{\sum_j |P'(z_j)|^{-2}},\qquad
       H=\sum_i p_i\log(1/p_i),\qquad
       \nu=\frac1H\sum_i p_i\log(1/p_i)\,\delta_{z_i}.
\]
Suppose \(H\to\infty\). For any deterministic uniformly bounded array of complex tests \(b_i\) on the support, the dual measure has asymptotically deterministic conditional average, specifically
\[
  \frac{\sum_i b_i p_i/E_i}{\sum_i p_i/E_i}
         -\frac{\sum_i b_i p_i\log(1/p_i)}{H}
                       \xrightarrow{\mathbb P}0.                    \tag{3}
\]
This holds jointly for every fixed finite list of such tests. In particular removing the explicit phase \(\overline{P(0)}\), the coefficient (2) differs by \(o_{\mathbb P}(1)\) from the deterministic entropy-weighted barycenter \(\nu(z)\). If along a subsequence the deterministic \(\nu\) converge weakly to a measure with at least \(L+1\) support points, the first L dual Verblunsky parameters converge in probability to those of that limit; equivalently the phase-adjusted last L nonterminal original parameters concentrate there.

In particular for a perfect clock these entropy weights are uniform, and each fixed number of last nonterminal coefficient magnitudes tends to zero, despite (1) holding also for the clock and the Haar CUE example. For the actual native simple spectrum (e.g. all \(N=41^\ell\) by FM-008), (2)--(3) give a precise reciprocal secular derivative datum needed for tail estimates. We do **not** presently prove divergent \(H\), its limiting entropy-weighted distribution or the full native CMV process, nor infer native BGS from any of them.

## 1. Early native Gaussian law by direct finite-vector moments

FM-013 gives actual fixed-time bounds \(|\operatorname{Tr}U_N^k|=O_k(1)\) for every fixed nonzero integer k through all odd N. Thus for fixed l the centered scaled vector
\[
       X_N=\frac1{\sqrt N}\sum_{i=1}^N(E_i-1)(z_i,z_i^2,\ldots,z_i^l)
\]
has conjugate covariance entries \(N^{-1}\operatorname{Tr}U_N^{k-j}\to\delta_{kj}\) and nonconjugate covariance entries \(N^{-1}\operatorname{Tr}U_N^{k+j}\to0\). This formula remains exact with repeated labels. The Gaussian limit follows directly from independence. For any fixed real linear combination of real and imaginary parts, write the resulting real variable as \(N^{-1/2}\sum_i c_i(E_i-1)\) with |c_i| bounded by a fixed constant. Its characteristic function is the product of \(\exp(-it c_i/\sqrt N)/(1-it c_i/\sqrt N)\), because E is rate-one exponential. At fixed t, the log of each factor is \(-t^2 c_i^2/(2N)+O_{t,l}(N^{-3/2})\), uniformly; summing the remainder gives \(o(1)\). The variance limit is exactly that of the independent proper complex Gaussian vector by the covariance identities. This proves the claimed finite-dimensional Gaussian limit. The noncentered mean term \(N^{-1/2}\operatorname{Tr}U_N^k\) tends to zero, and \(\sum_i E_i/N\to1\) by Chebyshev. Hence \(\sqrt N(m_1,\ldots,m_l)\) has that same limit. Multiplication by a common independent origin phase gives coordinate factors \(\xi^k\) and leaves the independent proper Gaussian law unchanged. These arguments use only fixed-time trace bounds, not a local law or growing-clock estimate.

For fixed k≤l the Gram matrix \(G\) of \(1,z,\ldots,z^{k-1}\), with \(\langle f,g\rangle=\int\bar f g\,d\mu_N\), has diagonal exactly one and offdiagonal entries \(m_{j-\ell}=O_{\mathbb P}(N^{-1/2})\), hence \(G=I+O_{\mathbb P}(N^{-1/2})\) in its fixed-size norm. For all sufficiently large N there are at least k+1 distinct spectral labels: otherwise the fixed trace bounds imply macroscopic Haar convergence inconsistent with a uniformly bounded support size (equivalently the fixed unweighted Gram of size k+1 tends to I and has full rank). Write
\(\Phi_k(z)=z^k+\sum_{j<k}c_j z^j\). Orthogonality to the previous powers gives the exact linear system \(G c=-b\), with \(G_{j,\ell}=m_{\ell-j}\) and \(b_j=m_{k-j}\) (indices start at zero). In particular \(b_0=m_k\). Inverting \(G\) on the event \(\|G-I\|<1/2\) gives \(c_0=-m_k+O_{\mathbb P}(N^{-1})\), by the norm bounds on \(G-I,b\); the event probability tends to one. Hence \(\alpha_{k-1}=\bar m_k+O_{\mathbb P}(N^{-1})\) and (1) follows. This proves the fixed-prefix comparison without even assuming simplicity of the entire native unitary.

## 2. Exact finite interpolation at the terminal end

Now consider any simple n-point spectrum and positive weights. For prescribed finite values \(f_i=f(z_i)\), the unique interpolating polynomial of degree ≤n−1 is
\[
                      f(z)=\sum_i f_i\,\frac{P(z)}{(z-z_i)P'(z_i)} .
\]
It is monic of degree n−1 if and only if \(\sum_i f_i/P'(z_i)=1\). The squared norm is \(\sum_i w_i|f_i|^2\). The unique monic polynomial of smallest norm is its orthogonal projection \(\Phi_{n-1}\), since any other monic polynomial is \(\Phi_{n-1}\) plus a lower-degree polynomial orthogonal to it. Weighted Cauchy--Schwarz under the displayed constraint gives the exact minimizer and its squared norm:
\[
      \Phi_{n-1}(z_i)=\frac{c}{w_i\overline{P'(z_i)}},\qquad
                     c=\left(\sum_i\frac{1}{w_i|P'(z_i)|^2}\right)^{-1},
                     \qquad \|\Phi_{n-1}\|_\mu^2=c .
\]
Every denominator is nonzero by simple spectrum and positive weights. Evaluating the interpolation at zero gives
\[
       \Phi_{n-1}(0)
           =-P(0)c\sum_i\frac{\bar z_i}{w_i|P'(z_i)|^2}.
\]
Its negative conjugate is (2), since \(|z_i|=1\). This proves the identity in the exact finite system.

The spectral measure under the normalized last-vector \(\phi_{n-1}=\Phi_{n-1}/\sqrt c\) has weights
\[
         \tilde w_i=|\phi_{n-1}(z_i)|^2 w_i
             =\frac{(w_i|P'(z_i)|^2)^{-1}}{\sum_j(w_j|P'(z_j)|^2)^{-1}}.        \tag{4}
\]
The transformation of positive-simplex weights is a smooth involution (apply it twice), preserving absolute continuity. This does not change the support.

In fact the complete finite duality admits two direct derivations. Use the unnormalized weights \(\widehat w_i=(w_i|P'(z_i)|^2)^{-1}\), which give the same monic dual polynomials and parameters as (4).

First, for every \(0\le k\le n\), form the Toeplitz Gram determinant \(D_k(w)\) of the monomials \(1,z,\ldots,z^{k-1}\), with \(D_0=1\), allowing unnormalized positive weights. By Cauchy--Binet on the weighted Vandermonde matrix,
\[
 D_k(w)=\sum_{|I|=k}\left(\prod_{i\in I}w_i\right)|\Delta(z_I)|^2 .
\]
For \(I\) of size k and \(J\) its complement, \(|\Delta(z)|^2=|\Delta(z_I)|^2|\Delta(z_J)|^2\prod_{i\in I,j\in J}|z_i-z_j|^2\) and
\(\prod_{i\in I}|P'(z_i)|^2=|\Delta(z_I)|^4\prod_{i\in I,j\in J}|z_i-z_j|^2\). Taking the complementary term in \(D_{n-k}(w)\) and dividing by \(D_n(w)=(\prod_i w_i)|\Delta(z)|^2\) therefore gives exactly
\[
 \boxed{\quad D_{n-k}(w)/D_n(w)=D_k(\widehat w)\quad(0\le k\le n).\quad} \tag{5}
\]
In particular no normalization factor is omitted on the unnormalized dual side. The monic norm ratio \(\|\Phi_j\|^2=D_{j+1}/D_j\) follows by triangular Gram--Schmidt with unit leading coefficients. Using the Szegő norm recurrence
\(1-|\alpha_j|^2=D_{j+2}D_j/D_{j+1}^2\), which is invariant under scaling all weights, (5) gives
\[
              |\alpha_{n-k-2}(w)|=|\widehat\alpha_k|\qquad(0\le k\le n-2).
\]
Here and below \(\widehat\alpha_k\) are the dual parameters. For clarity the norm recurrence follows already from finite orthogonality: \(\Phi_j^*\) has constant term one and is orthogonal to \(z,\ldots,z^j\), so \(z\Phi_j-\Phi_{j+1}=\bar\alpha_j\Phi_j^*\); orthogonality to the degree-j reversed polynomial and its equal norm yield the stated norm recurrence.

The full complex relation, not only its modulus, follows from an exact interpolation formula. Write \(G_k=\widehat\Phi_k\) for the dual monic polynomial of degree \(0\le k\le n-2\), \(\widehat h_k=\sum_i\widehat w_i|G_k(z_i)|^2\). Define candidate original values
\[
        f_i=\frac{\overline{G_k(z_i)}}{\widehat h_k w_i\overline{P'(z_i)}} .
\]
The unique interpolation polynomial \(f\) of degree at most \(n-1\) at these values has degree at most \(n-k-1\) precisely if
\(\sum_i f_i z_i^j/P'(z_i)=0\) for \(0\le j<k\). To see this equivalence, the sum is the coefficient of degree \(n-1\) of the interpolation of \(z^j f\); repeatedly starting at j=0 eliminates the highest k coefficients, so \(z^j f\) is of degree at most \(n-1\) at each subsequent step. The same test at j=k then gives the leading coefficient of \(f\) at degree \(n-k-1\). For the displayed \(f_i\) the sums with \(j<k\) vanish by dual orthogonality, and the sum at \(j=k\) is
\(\widehat h_k^{-1}\sum_i\widehat w_i z_i^k\overline{G_k(z_i)}=1\)
by dual monicity. Thus \(f\) is monic of degree \(n-k-1\).

For every original orthogonality test \(0\le j<n-k-1\),
\[
 \sum_i w_i f_i\bar z_i^j
          =\widehat h_k^{-1}\overline{\sum_i z_i^jG_k(z_i)/P'(z_i)}=0,
\]
because \(z^jG_k\) has degree at most \(n-2\) and its interpolation coefficient of degree \(n-1\) vanishes. Hence \(f=\Phi_{n-k-1}\). Lagrange expansion at zero now gives
\[
  \Phi_{n-k-1}(0)
      =-\frac{P(0)}{\widehat h_k}
               \overline{\sum_i\widehat w_i z_iG_k(z_i)}
      =-P(0)\widehat\alpha_k .
\]
For the last equality integrate the dual Szegő recurrence \(G_{k+1}=zG_k-\overline{\widehat\alpha_k}G_k^*\), use orthogonality of \(G_{k+1}\) to 1 (k+1<n), and \(\sum_i\widehat w_i G_k^*(z_i)=\widehat h_k\), again by monicity and orthogonality. Therefore
\[
 \boxed{\quad
   \alpha_{n-k-2}=\overline{P(0)}\,\overline{\widehat\alpha_k}
             \quad(0\le k\le n-2),\qquad
             \widehat\alpha_{n-1}=\alpha_{n-1}.\quad}               \tag{6}
\]
The last equality follows from the same support polynomial P. This includes (2) at k=0 and gives the full reversed terminal sequence with its exact scalar phase (\(\alpha_{n-1}=-\overline{P(0)}\)). The reversal (6) is the known finite Verblunsky mirror relation of Killip--Nenciu, *Matrix models for circular ensembles*, Proposition B.2 (arXiv:math/0410034, p. 25); no priority for this identity is claimed. The elementary interpolation proof identifies the associated inverse-derivative weights and fixes phases without extra external load-bearing results. Its use below is as a conditional terminal-weight analysis and sharp contrast with the native early fixed-prefix law.

## 3. Reciprocal-derivative entropy limit

For the auxiliary Haar complex vector, insert \(w_i=E_i/\sum_j E_j\) in (4). The common factor cancels: \(\tilde w_i=p_iY_i/\sum_j p_jY_j\) with \(Y_i=1/E_i\) independent. No eigenvalue randomness has been introduced. Suppose \(H=\sum p_i\log(1/p_i)\to\infty\). For all sufficiently large n, take \(T_i=H/p_i\ge1\). The elementary tail bound \(\mathbb P(Y_i>t)=1-e^{-1/t}\le1/t\) gives
\[
              \mathbb P(\exists i:Y_i>T_i)\le \sum_i p_i/H=1/H .
\]
For \(T\ge1\) direct integration using the exponential density gives
\[
 \mathbb E[Y\mathbf1_{Y\le T}]=\int_{1/T}^{\infty}e^{-u}\frac{du}{u}
                                 =\log T+O(1),\qquad
 \mathbb E[Y^2\mathbf1_{Y\le T}]\le C T .
\]
For the first equality split at u=1, use \(|e^{-u}-1|\le u\) for 0≤u≤1, and bound the fixed tail; the second integral has \(u^{-2}\) and is bounded by \(T\).

Set \(Y_i^0=Y_i\mathbf1_{Y_i\le T_i}\). The independent sum \(S^0=\sum_i p_iY_i^0\) has
\[
        \mathbb E S^0=H+\log H+O(1),\qquad
        \operatorname{Var}S^0\le C\sum_i p_i^2 T_i=C H.
\]
For a deterministic array |b_i|≤B the analogous complex \(R^0=\sum_i p_i b_i Y_i^0\) has
\[
   \mathbb E R^0=\sum_i p_i b_i\log(1/p_i)+O_B(\log H+1),
       \qquad \mathbb E|R^0-\mathbb E R^0|^2\le C B^2 H .
\]
Here the cross terms vanish by independence, and the complex variance is the mean-square modulus. Divide by H; both fluctuations are \(o_{\mathbb P}(1)\). On the event with no truncation all original and truncated sums coincide simultaneously, and that event has probability tending to one. Thus \(S/H\to1\) and \(R/H-\sum_i p_i b_i\log(1/p_i)/H\to0\) in probability, giving (3). The proof does not require the maximal p_i to go to zero; divergent entropy handles the aggregate tail by the adaptive truncation. It gives simultaneous convergence for any fixed finite list of uniformly bounded tests by the union bound.

Taking \(b_i=z_i^k\) for a fixed arbitrary list of integer k proves convergence of the corresponding dual moments to those of \(\nu\) with \(o_{\mathbb P}(1)\) error. If deterministic \(\nu\) converge weakly to a measure with at least L+1 support points, its degree-L monomial Gram matrices are positive definite. Consequently their finite linear solves are continuous at the limiting matrices, and the first L dual parameters converge in probability to those of this limit. If a Gram limit is singular no assertion is made for the corresponding coefficients. Formula (6) transfers those L parameters to the last L original nonterminal ones up to the explicit determinant phase. In particular at the penultimate parameter (2) the entropy-weighted barycenter criterion always follows directly from (3).

For a perfect clock \(z_i=e^{it}e^{2\pi i i/n}\), \(P(z)=z^n-e^{int}\), \(|P'(z_i)|=n\); hence \(p_i=1/n\), \(H=\log n\), and \(\nu\) is the uniform clock measure, converging weakly to Haar. The limiting Haar orthogonal polynomials are powers z^k, so all of its Verblunsky coefficients vanish. Thus every fixed number of last nonterminal original coefficient magnitudes tends in probability to zero, even though its first fixed coefficients have exactly the Gaussian limit (1), because all fixed nonzero traces are zero for n→∞. In contrast, the actual Haar CUE unitary with a fixed basis vector (equivalently an independent Haar vector by unitary invariance) has \(\alpha_{n-2}\) uniform in the unit disk: Killip--Nenciu, *Matrix models for circular ensembles*, IMRN 2004, Proposition 3.3, equation (3.5), arXiv:math/0410034, doi:10.1155/S1073792804141597. This elementary finite-clock comparison concerns coefficient laws, not an inference that such coefficients together with early Gaussian convergence uniquely classify unknown deterministic spectra. The CUE theorem is contextual only and not a hypothesis of (1)--(5).

## 4. Scientific interpretation and limitations

Kolganov--Trunin, *Streamlined Krylov construction and classification of ergodic Floquet systems*, arXiv:2412.19797v3 (May 2025), Phys. Rev. E 111 L052202, doi:10.1103/PhysRevE.111.L052202, propose a conjectural coefficient-profile classifier, not an inference from early fixed coefficients alone. Killip--Stoiciu, *Eigenvalue statistics for CMV matrices: from Poisson to clock via circular beta ensembles*, arXiv:math-ph/0608002, Theorem 1.7 and the relative-phase martingale proof in Section 4, use independent rotationally invariant coefficient laws with precise decay assumptions. Neither hypothesis can be replaced by random weights on the fixed native spectrum without a further argument; TRACE-2067 gives an exact deterministic-support filtration constraint. All probabilistic calculations here are elementary auxiliary weight integrals/characteristic functions, finite orthogonalization and exact interpolation. FM-013 is the sole model-specific positive hypothesis in (1). For the actual native spectrum the denominator in (2)--(4) is well-defined at simple dimensions (FM-008 for \(7\nmid N\), including \(N=41^\ell\)); terminal limits depend on presently unestimated reciprocal secular derivatives. In particular nothing here gives the native \(H\to\infty\), its entropy-weighted barycenter, independent Verblunsky increments at linear clocks, actual primitive force sum, the fixed canonical plateau, or Sine2. These are new actual early and conditional terminal coefficient statements with an explicit deterministic clock adverse comparison, not another spectral ensemble substituted for the native pin.
