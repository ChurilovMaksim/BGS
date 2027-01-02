# A single causal filter whitens the true four-leg clock up to polynomial precision and calibrates its best predictor

**Native input.** Use the actual bi-infinite (absolute-clock, fixed-fibre) sequence \(Y_t(x)\), the stationary limiting correlation \(c(k)\), and \(M=\lfloor a\log N\rfloor\) from a1e0be06. The precise all-base covariance estimate follows from the four main source hashes in 125eaf5c; the positive spectral floor follows from the all-four-active classical sector, not from mere full support of closed quantum eigenangles. The exact limiting real even density \(s(\theta)=\sum_k c(k)e^{-ik\theta}\) is strictly positive and bounded and extends analytically to a strip. Integrals in angle below are against \(dm_c=d\theta/(2\pi)\). Norms are normalized Hilbert--Schmidt in the original mixed-traceless clock fibre. These are **linear combinations of genuine gates**, not single unitaries, measurements of a selected eigenvector, independent time samples, or a perturbation of the native map.

**Theorem.** There are deterministic, real, absolutely and exponentially summable sequences \((a_j)_{j\ge0},(b_j)_{j\ge0}\), independent of dimension, absolute clock and fibre, with \(a_0,b_0>0\). For all allowed \(N\) define the exactly convergent causal filter
\[
  Z_t(x)=\sum_{j\ge0}a_jY_{t-j}(x).
\]
It has the exact inverse \(Y_t(x)=\sum_{j\ge0}b_jZ_{t-j}(x)\). There exists \(\eta>0\) such that uniformly in \(x,s_0,t\) with \(|t-s_0|\le M/2\),
\[
 \left|\langle Z_{s_0},Z_t\rangle-\mathbf1_{s_0=t}\right|=O(N^{-\eta}).
 \tag{1}
\]
In particular every entire panel in this range has operator Gram error \(O(N^{-\eta/2})\) for large \(N\). The infinite physical filter can be implemented with \(\lfloor M/8\rfloor\) real past gates and an \(O(N^{-\eta'})\) normalized-HS error after possibly decreasing the exponent. The finite matrix sequence is not asserted to be white on arbitrarily long lags.

The exact asymptotic *best* recent-past prediction error in that same deterministic finite geometry is
\[
 \inf_{\gamma\in\mathbb C^L}
 \left\|Y_t-\sum_{j=1}^L\gamma_jY_{t-j}\right\|_{2,D}^2
  =\exp\!\left(\int\log s\,dm_c\right)
       +O(e^{-c L}+N^{-\eta'}),\qquad 1\le L\le M/8 .                 \tag{2}
\]
The bound is all-base, all-absolute-clock, with no averaging over native start or coefficients. The deterministic predictor \(\gamma_j=-a_j/a_0\) attains (2) to this accuracy; the Euclidean vector of optimal coefficients differs from this truncation by \(O(e^{-cL}+N^{-\eta'})\) after decreasing constants. This is a geometric-mean innovation floor with a stable causal realization, not simply the lower eigenvalue bound in a1e0be06.

**Proof.** Positivity of \(s\) on the compact circle and complex continuity on a strip imply that \(s\) remains in the open right half-plane on a possibly narrower strip. Hence the principal \(\log s\) is real even on the circle, analytic and periodic, with real exponentially decaying Fourier coefficients \(\ell_{-j}=\ell_j\). Fourier coefficient decay follows by translating the integration contour a fixed imaginary distance. Define for \(|z|\le1+\epsilon\), after choosing \(\epsilon>0\) sufficiently small,
\[
 A(z)=\exp\!\left(-\ell_0/2-\sum_{j\ge1}\ell_j z^j\right),\qquad B(z)=1/A(z).
\]
Both functions are holomorphic and nonzero there, so their Taylor coefficients \(a_j,b_j\) are real exponentially decaying by Cauchy's estimate. Exact boundary identities are \(|A(e^{i\theta})|^2s(\theta)=1\) and \(b_0^2=e^{\ell_0}\). Associativity of absolutely summable convolutions with any uniformly bounded bi-infinite vector sequence yields the exact inverse even before passing to a limit. The \(\|Y_t\|_{2,D}\) are uniformly bounded by \(1+|\mu|\).

Expanding the two filtered inner products gives a double absolutely convergent covariance sum. Discarding \(p>M/8\) or \(q>M/8\) in \(a_pa_q\) costs \(O(e^{-cM})=O(N^{-\eta_1})\) uniformly. When \(|t-s_0|\le M/2\), the retained pairs of dates have lag at most \(5M/8\). The native covariance differs from \(c(t-s_0+p-q)\) by \(O(N^{-\delta})\) and its total coefficient cost is \((\sum |a_j|)^2\), *not* proportional to the number of dates. Restore the discarded classical coefficients with the same tail bound. Fourier inversion of \(s|A|^2=1\) now gives (1). Entrywise-to-operator row sums cost at most \(O(M)\). Truncating the actual filter gives the stated physical implementation error without extending the native covariance estimate beyond its legitimate lags.

For every \(1\le k\le M/8\), use the exact causal inverse to expand \(\langle Z_t,Y_{t-k}\rangle=\sum_{j\ge0}b_j\langle Z_t,Z_{t-k-j}\rangle\). If \(j\le M/8\) the lag is strictly positive and at most \(M/4\); the rest has exponential tail, hence this inner product is uniformly \(O(N^{-\eta_2})\). The Gram of the last \(L\) genuine \(Y\)'s has minimum eigenvalue bounded below by the Riesz theorem. Their orthogonal projection \(\Pi_L\) therefore obeys \(\|\Pi_L Z_t\|\le C\sqrt L N^{-\eta_2}\), by the normal equations. The candidate residual
\[
 R_{t,L}=Y_t+\sum_{j=1}^L(a_j/a_0)Y_{t-j}
         = b_0 Z_t + O_{2,D}(e^{-cL})
\]
has minimum-error component \((I-\Pi_L)R_{t,L}\). Equation (1), the projection bound and \(\sup\|Z_t\|<\infty\) give its squared norm (2). The projection of the candidate residual is \(O(\sqrt L N^{-\eta_2}+e^{-cL})\); applying the bounded inverse least-squares synthesis map proves the asserted coefficient estimate. All log factors can be absorbed in a smaller positive exponent.

For each returning orbit, the filtered spectral measure is *exactly* \(|A(e^{i\theta})|^2\sigma_{N,O}(d\theta)\) (a possible reflection gives the identical factor). Applying the direct squared-Fejér interval argument to (1) gives a discrepancy \(O(1/\log N)\) from normalized uniform circle measure at all arcs, uniformly in orbit. Constants and even the coefficients \(a_j\) are determined by the one fixed physical structural correlation; neither is universal over arbitrary spectral profiles. Classical minimum-phase factorization and the geometric-mean prediction formula are standard; the contribution here is their deterministic native realization and uniform finite-\(N\) polynomial error. Do not extend the infimum in (2) to all earlier gates: a finite unitary periodic orbit in finite dimension has an exact linear recurrence at sufficiently many lags, and a past predictor can then be exact.

