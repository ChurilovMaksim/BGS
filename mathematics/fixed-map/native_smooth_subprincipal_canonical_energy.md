# Smooth microscopic path: canonical energy stability with quadratic occupancy control

**BGS-TRACE-1042.**

An earlier [smooth subprincipal stability theorem](../spectral_research/proofs/research_round3_2026_10_21/subprincipal_stability_theorem.md) establishes microscopic eigenphase motion and full factorial-law equivalence. Here the canonical squared-tent statistic is controlled by a derivative inequality and just uniform integrability of squared bin occupancies, without a local-law or higher-order moment assumption. This is a sufficient criterion, not proof of actual occupancy uniform integrability or BGS.

For actual literal \(U_N\), let \(U_N(s)=e^{isQ_N(a)/N}U_N\), \(|s|\le S\) fixed, where \(a\) is a fixed real smooth ordinary Weyl symbol of mean zero. A general compact smooth-generator path admits the same proof with centered symbols; the fixed path is sufficient here. The operator \(Q_N(a)\) has uniformly bounded norm. Along absolutely continuous eigenangle lifts \(\theta_j(s)\) in radians,
\[
  \theta_j'(s)=a_j(s)/N\quad\text{a.e.},
 \qquad a_j(s)=\langle \psi_j(s),Q_N(a)\psi_j(s)\rangle .
\]
At multiple eigenvalues choose a basis diagonalizing the generator compression for the first variation; analytic Hermitian logarithms on local cuts give this description. Thus \(|a_j(s)|\le C\). Put
\[
 Q_N(s)=N^{-1}\sum_j |a_j(s)|^2
\]
as a scalar quantum variance, distinguished from the Weyl quantization \(Q_N(a)\). For any fixed \(T\), the conjugation averages of \(Q_N(a)\) under \(U_N(s)\) and \(U_N\) differ by \(O_T(N^{-1})\) in norm, uniformly in bounded \(s\). The diagonal is unchanged by conjugation by the propagator. Native fixed-time Egorov then bounds \(Q_N(s)\) by the squared \(L^2\) norm of the classical time average of \(a\), plus \(o_T(1)\). Taking \(N\to\infty\) and then \(T\to\infty\) gives \(\sup_{|s|\le S}Q_N(s)=o(1)\) by ergodicity and mean zero. This phase-motion argument is the established subprincipal stability input.

## 1. Canonical energy derivative

Let
\[
 w(t)=16(1-4|t-3/2|)_+^2,\quad G_N(x)=N^{-1}\sum_{m\ge1}w(m/N)e^{imx},\quad
 \mathcal V_N(s)=N^{-1}\sum_{j,k}G_N(\theta_j(s)-\theta_k(s)).
\]
Pairing conjugate terms makes the last expression real and equal to the canonical weighted trace-square. For some fixed constant,
\[
 \frac{|G_N'(x)|}{N}\le\frac{C}{1+N^2\operatorname{dist}(x,2\pi\mathbb Z)^2}.
 \tag{1}
\]
Indeed \(t w(t)\) is compactly supported, continuous piecewise polynomial with derivative of bounded variation. The sampled sequence has second differences of total absolute sum \(O(N^{-1})\). Two discrete summations by parts give \(O((N\operatorname{dist}(x,2\pi\mathbb Z))^{-2})\); a trivial bound suffices at distances \(O(N^{-1})\).

At almost every parameter value differentiate the finite trace formula and use (1):
\[
 |\mathcal V_N'(s)|
 \le \frac{C}{N}\sum_j |a_j(s)|\sum_k
           \frac{1}{1+N^2\operatorname{dist}(\theta_j(s)-\theta_k(s),2\pi\mathbb Z)^2}.
 \tag{2}
\]
Partition the circle into \(N\) equal half-open bins, with occupancy \(n_i(s)\) and let
\[
 A_p(s)=N^{-1}\sum_i n_i(s)^p,\quad
 S_i(s)=(K*n)_i,\qquad K_h=\frac{1}{1+d_N(h,0)^2},
\]
where \(d_N\) is circular bin distance. The inner sum in (2) for an eigenphase in bin \(i\) is bounded by \(CS_i\); \(\|K\|_{\ell^1}=O(1)\). Cauchy--Schwarz in the particle label and Hölder and Young on bins yield
\[
 \begin{split}
 |\mathcal V_N'(s)|&\le C Q_N(s)^{1/2}
          \left(N^{-1}\sum_i n_i S_i^2\right)^{1/2}\\
 &\le C\sqrt{Q_N(s)A_3(s)} .
 \end{split}\tag{3}
\]
Indeed \(\sum n_i S_i^2\le\|n\|_3\|S\|_3^2\le C\sum n_i^3\).
Thus a bounded cubic microscopic moment is one sufficient condition for canonical energy stability.

## 2. A weaker sufficient quadratic threshold

Let \(A_2^{>R}=N^{-1}\sum_{i:n_i>R}n_i^2\). Split the convolution in (2) into low and high occupancy bins. Since \(K*n^{\le R}\) is bounded by \(CR\), its contribution is bounded by \(CR\sqrt{Q_N(s)}\). For the high part use the uniform bound on \(a_j\), followed by \(\ell^2\) Young:
\[
 |\mathcal V_N'(s)|\le CR\sqrt{Q_N(s)}
      +C\sqrt{A_2(s)A_2^{>R}(s)}.
 \tag{4}
\]
A starting-spectrum hypothesis alone is enough:
\[
 \lim_{R\to\infty}\limsup_{N\to\infty}
       A_2^{>R}(0)=0.
 \tag{5}
\]
It also gives bounded \(A_2(0)\). The pointwise displacement of every phase along the fixed bounded path is at most \(CS/N\). Hence each deformed bin is covered by a fixed number of initial bins and vice versa. If a target bin has occupancy \(>R\), one of its neighboring source bins has occupancy \(>R/C_S\) and the target squared occupancy is at most \(C_S^2\) times the largest such source squared occupancy. Each source participates in at most \(C_S\) targets. Thus (5) propagates uniformly along the path. First take \(N\to\infty\) at fixed \(R\) in (4), then \(R\to\infty\). This gives
\[
 \sup_{|s|\le S}|\mathcal V_N(s)-\mathcal V_N(0)|=o(1).
\]
No local spectral-law convergence, full factorial moment hypothesis, or bounded cubic occupancy is needed.

The scalar mean of a general real path generator produces only a common phase and cancels in (2). In particular a nonvanishing change of the complete canonical statistic under a bounded smooth subprincipal perturbation requires failure of the initial quadratic uniform integrability (5). The actual native spectrum has not been proved to satisfy (5); the earlier nonnative transport comparator is not a fixed smooth-symbol perturbation and is consistent with this criterion.
