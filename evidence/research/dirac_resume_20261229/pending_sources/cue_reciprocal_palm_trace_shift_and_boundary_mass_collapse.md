# Exact reciprocal Palm trace shifts and loss of annealed mass at every approach to the CUE boundary

Here \(U_N\) is **Haar on \(U(N)\)**. This is a reference theorem about random matrices, not a randomization of the fixed native map or a proof of native eigenvalue statistics. Let \(q\ge1\) be a fixed integer and let \(\mu_N\) be any deterministic probability on \([0,1)\times(\mathbb R/2\pi\mathbb Z)\). Write \(z=re^{it}\). Define the nonnegative random mass
\[
 W_N=\int (1-r^2)^{q^2}\,|\det(I-zU_N)|^{-2q}\,d\mu_N(r,t).
\]
Then \(\mathbb E W_N=1\) for \(N\ge q\), while
\[
 \mu_N\{r\le r_0\}\longrightarrow0\quad\text{for every }r_0<1
 \qquad\Longrightarrow\qquad W_N\longrightarrow0
 \quad\text{in probability}.                                      \tag{1}
\]
No angular smoothness or non-atomicity, scale separation, relation between \(N\) and \(1-r\), or independence across \(N\) is required. The angle may be deterministic, the same at all radii, or coupled with radius inside the deterministic mixing law. The assertion is not made for \(\mu_N\) selected after observing \(U_N\), for \(r=1\), or for noninteger powers. The mean-one masses are therefore not uniformly integrable. In fact \(\mathbb E W_N^\delta\to0\) for every \(0<\delta<1\), since the mean bound gives uniform integrability of \(W_N^\delta\).

For every simple odd spectrum define the *unnormalized* positive-edge energy \(E\) of the companion on reciprocal symmetric-power energy. For odd \(N\to\infty\), (1) implies the actual Haar comparison
\[
 \frac{E}{\mathbb E_{\rm CUE}E}\ \longrightarrow\ 0\quad\text{in probability},\qquad
 N E\ \longrightarrow\ 0\quad\text{in probability},\qquad
 N\,\mathbb E_{\rm CUE}E\ \longrightarrow\ 2/\pi .                   \tag{2}
\]
This is an independent proof of typical behavior, **not** an inference from the divergent relative variance. It specifies neither the sharper typical scale nor a rescaling limit. The preceding fixed-\(N\) collision-tail theorem, with constants dependent on \(N\), does not by itself prove (2).

## Exact finite rooted trace moments

Put \(P_k=\operatorname{Tr}U_N^k\). For any holomorphic polynomials \(f,g\) in the \(P_k\), their weighted degrees use \(\deg P_k=k\). For a fixed \(|z|<1\), the probability tilt by \(L_z=(1-|z|^2)^{q^2}|\det(I-zU_N)|^{-2q}\) has the identity
\[
 \mathbb E[L_z\, f(P)\overline{g(P)}]
  =\mathbb E[f(G_k+q\bar z^k:k\ge1)
                \overline{g(G_k+q\bar z^k:k\ge1)}],
 \qquad N\ge q+\max(\deg f,\deg g),                                 \tag{3}
\]
where the \(G_k\) are independent proper complex Gaussians of variance \(k\). A constant polynomial has degree 0. No bounded deterministic cutoff on the reciprocal symmetric characters inside \(L_z\) is being taken.

Here are the symmetric-function ingredients and the reason the degree constraint is independent of every reciprocal degree. Expand
\(\det(I-zU)^{-q}=(\sum_{j\ge0}h_j(U)z^j)^q\) in homogeneous polynomials; \(h_j\) is the character of one symmetric power. By the classical Pieri rule, multiplication by a one-row character adds a horizontal strip, increasing the number of rows by at most one. Every symmetric polynomial of homogeneous degree \(d\) has Schur support of length at most \(d\). Thus multiplying any homogeneous component of \(f\) or \(g\) by any product of \(q\) of these \(h_j\)'s gives Schur lengths at most \(q+d\), even when their total degree tends to infinity. In this length range, Haar inner products are precisely the stable Hall inner products: distinct Schur characters are orthonormal, including across distinct homogeneous degrees. This follows as well by multiplying the two alternant character formulas by the Haar squared Vandermonde and integrating distinct integer Fourier modes.

In the stable Hall inner product \(\langle p_\lambda,p_\nu\rangle=\mathbf1_{\lambda=\nu}\prod_k k^{m_k}m_k!\), where \(p_\lambda=\prod P_k^{m_k}\). To see the normalization, expand the Schur Cauchy kernel \(\sum_\lambda s_\lambda(x)\overline{s_\lambda(y)}=\exp(\sum_{k\ge1}p_k(x)\overline{p_k(y)}/k)\) degree by degree in the power-sum basis. These are exactly the holomorphic polynomial inner products of independent \(G_k\) of variance \(k\). Combining the two facts proves equality of the unnormalized inner products on both sides after replacing the determinant factor by the corresponding holomorphic Gaussian series
\[
 H(z;G)=\exp\!\left(q\sum_{k\ge1} z^k G_k/k\right).
\]
More precisely this comparison is coefficientwise in two variables before their evaluation at \(z,\bar z\). Convergence at every \(|z|<1\) requires no limiting statement at a boundary root: the finite-\(N\) analytic series converge uniformly in the matrix on compact subdiscs. On the Gaussian side the series in the exponent converges locally almost surely (by absolute convergence of the series of expected absolute values on compact subdiscs), and its exponential times each fixed polynomial is an analytic random function with locally bounded second moment by Gaussian exponential integrability. Cauchy's circle integral on a strictly larger compact radius bounds the \(L^2\) norm of each Taylor coefficient, so the Taylor series converge also in \(L^2\) at the requested interior point.

Finally the Gaussian exponential tilt by \(|H(z;G)|^2\) has normalizing expectation \(\exp(q^2\sum r^{2k}/k)=(1-r^2)^{-q^2}\) and shifts each mean by \(q\bar z^k\) without changing the independent covariances. These assertions follow by completing squares in each of finitely many complex Gaussians and integrating the independent square-integrable remainder. This proves (3), and its constant case proves the mean claim in (1). Unweighted traces similarly match any fixed joint Gaussian moment once the fixed degrees fit \(N\) (use zero reciprocal factors).

## A separating event at the critical logarithmic scale

First consider the *unweighted* limiting sequence \(G=(G_k)\). Set
\[
 X_M(t)=\sum_{k=1}^M\operatorname{Re}(G_k e^{ikt})/k,\qquad
 H_M=\sum_{k=1}^M 1/k .
\]
At each fixed angle this is centered normal of variance \(H_M/2\). For \(M=2^m\) and a universal large constant \(C\), almost surely
\[
 \sup_t |X_{2^m}(t)|\le H_{2^m}+C\log(m+1)
 \quad\text{eventually}.                                             \tag{4}
\]
Indeed sample a uniform grid of \(O(Mm^2)\) angles with mesh at most \(1/(Mm^2)\). The trigonometric Bernstein inequality \(\|X'_M\|_\infty\le M\|X_M\|_\infty\) bounds the supremum by \((1-m^{-2})^{-1}\) times the grid maximum for \(m\ge2\). The additive loss on the proposed threshold is \(O(1)\). A union and the pointwise Gaussian tail \(2e^{-u^2/H_M}\), with \(u=H_M+4\log(m+1)\), bound the grid exceedance probability by \(O(m^2 M e^{-H_M}(m+1)^{-8})\), summable. This proves (4).

Next fix any angle \(t_*\), and take the shifted sequence \(P_k'=G_k+q e^{-ikt_*}\). At the single tested angle \(t_*\),
\[
 X_M(t_*;P')=q H_M+S_M,\qquad
 S_M=\sum_{k\le M}\operatorname{Re}(G_k e^{ikt_*})/k.
\]
Almost surely \(X_{2^m}(t_*;P')>H_{2^m}+C\log(m+1)+2\) for infinitely many \(m\), including when \(q=1\). For an elementary proof take integer \(m_j=2^{j^2}\) and \(M_j=2^{m_j}\). The independent Gaussian increments \(S_{M_j}-S_{M_{j-1}}\) have variance asymptotic to \((\log 2)m_j/2\), so each exceeds \(\sqrt{m_j}/4\) with probability bounded below; infinitely many do by independence. Since \(\sum_j m_{j-1}/m_j<\infty\), Chebyshev and Borel–Cantelli give \(|S_{M_{j-1}}|\le\sqrt{m_j}/8\) eventually. Hence the required exceedances hold. Absolute summability of rare past failures and independence of the fresh blocks are separate uses of Borel–Cantelli; no independence across grid angles is used. This argument works after mixing \(t_*\) with *any* law on the circle, independently of \(G\); the event about the supremum is measurable, hence Fubini gives probability one.

We now transfer this separation back to finite Haar matrices. On any subsequence extract a further subsequence for which the angular marginal of \(\mu_N\) converges to a probability \(\eta\) on the compact circle. The radial assumption forces the joint limit at \(r=1\) with marginal \(\eta\). Under Haar, finite trace vectors converge in distribution to those of \(G\). Under the probability weighting with density \(W_N\), Eq. (3) and integration over \(\mu_N\) show convergence to the finite trace vectors of the mixed shifted law \(G_k+q e^{-ikt_*}\), \(t_*\sim\eta\) independent of \(G\). To justify the moment method for each fixed vector, every mixed moment matches the bounded-shift Gaussian comparison for all sufficiently large \(N\); its limit follows by continuity of the polynomial in \(z,\bar z\). Uniform higher moments give tightness and moment convergence on subsequences, and the limiting bounded-shift Gaussian mixture has finite exponential moments of all linear functionals and is moment-determinate.

For any small \(\delta>0\), Eq. (4) allows an \(m_0\) so large that under the unweighted Gaussian law the probability of *any* exceedance of its boundary after \(m_0\) is less than \(\delta\). Under the mixed shifted law the boundary plus 2 is exceeded infinitely often, so a finite \(m_1\ge m_0\) suffices for at least one such exceedance in \([m_0,m_1]\) with probability \(>1-\delta\). Take a bounded continuous function \(0\le\psi\le1\) of the first \(2^{m_1}\) modes: clip to \([0,1]\) the maximum over this finite window of \(\sup_t|X_{2^m}(t)|-H_{2^m}-C\log(m+1)\). Supremum of these finite trigonometric polynomials is continuous in the finite coefficient list. Thus \(\mathbb E\psi(G)\le\delta\) while the shifted law has \(\mathbb E(1-\psi)\le\delta\). For all \(\epsilon>0\) the elementary inequality
\[
 \mathbb P(W_N>\epsilon)
 \le\mathbb E\psi(P)+\epsilon^{-1}\mathbb E[W_N(1-\psi(P))]
\]
now bounds the subsequential upper limit by \(\delta(1+\epsilon^{-1})\). Sending \(\delta\) to zero proves (1).

## The reciprocal energy is exactly one of these deterministic mixtures

By Parseval (or the companion's Eq. (1) followed by the elementary Laplace integral),
\[
 E=\frac4\pi\int_0^1 r^{N-1}(-\log r)\int_0^{2\pi}
          |\det(I-re^{it}U_N)|^{-2}\frac{dt}{2\pi}\,dr .
\]
Take \(q=1\) and the uniform angular law, with radial probability density proportional to \(r^{N-1}(-\log r)/(1-r^2)\). Its normalizer \(I_N=\sum_{j\ge0}(N+2j)^{-2}\sim 1/(2N)\) by monotone integration/integral comparison. For any fixed \(r_0<1\), its integral up to \(r_0\) is \(O_{r_0}(r_0^{N/2}/N^2)\) **before** normalization: bound \(r^{N/2}\le r_0^{N/2}\), \(1/(1-r^2)\le(1-r_0^2)^{-1}\), and integrate \(r^{N/2-1}(-\log r)\). Thus \(W_N=E/\mathbb E E\), \(\mathbb E E=4I_N/\pi\), and (2) follows.

Classical background: unitary Schur orthogonality, Pieri and the Cauchy identity are standard inputs, not new project claims. Diaconis–Evans, *Linear functionals of eigenvalues of random matrices*, Theorem 2.1, gives the familiar stable **unweighted** trace moments (the Hall calculation above suffices here). Critical rooted-field separation belongs to the general framework of Gaussian multiplicative chaos; no boundary GMC convergence theorem or finite-matrix critical law is imported as a premise. The finite tilted stability independent of reciprocal degree, arbitrary deterministic boundary approaches, and the energy consequences are the specific statements proved here; no claim of external priority is made.
