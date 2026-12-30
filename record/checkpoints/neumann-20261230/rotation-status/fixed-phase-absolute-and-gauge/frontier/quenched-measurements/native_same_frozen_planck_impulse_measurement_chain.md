# Repeated measurements of the unchanged Floquet basis after the very same frozen impulse

Let U be the prescribed unheated Floquet operator, H the single centered Hermitian Planck field, μ its established non-atomic one-site law. Fix any true orthonormal eigenbasis of U with labelled angles θ_i, before drawing H (ties allowed). Apply exp(isH) and then make a complete projective measurement in this basis. Repeat with the SAME H, not independent samples. Arbitrary intervening powers of U on the measured state change only a phase. The exact conditional transition matrix with incoming label i and outgoing label j is
\[
 M_s(i,j)=|\langle\psi_j,e^{isH}\psi_i\rangle|^2,\qquad
 r_s=|\mu(e^{isx})|^2 .
\]
Each M is doubly stochastic, but for a frozen field successive rows and different strengths can be strongly dependent.

**Path law.** For any fixed finite sequence of real strengths and any prespecified starting label, even an arbitrarily rare moving eigenstate, the following ideal process can be coupled to the actual observations. Start at the true initial angle. At step t, independently keep the last angle with probability \(r_{s_t}\), otherwise draw an independent uniform circle angle. With probability tending to one the ideal keep flags agree at every date with the actual events of retaining the very same *label*. The maximum angular distance at all dates tends to zero in probability. After an actual change, a previously visited label (indeed a previously visited angle) has vanishing probability of being revisited at any of these dates, except for consecutive retentions. All conclusions hold conditional on the frozen H **in probability over H** (quenched bounded-Lipschitz path law, including the discrete flags). They are uniform with the supremum over prespecified bases, starting labels and priors OUTSIDE the field probability. There is no total variation comparison of discrete angles with continuous Haar and no simultaneous worst label after sampling H.

**Unbounded number of measured steps, stationary input.** For any fixed \(s\ne0\), \(r=r_s<1\), let \(g_B(i)={\bf1}_{\theta_i\in B}\), \(\lambda(B)=|B|/(2\pi)\), and let \(L^2_i\) use the uniform label probability. Then
\[
 \mathbf E_H\sup_{k\ge1}
 \left\|\,\sup_{B\ {\rm arc}}
 |M_s^k g_B-r^kg_B-(1-r^k)\lambda(B){\bf1}|\,\right\|_{L^2_i}^2\to0.       \tag{1}
\]
Thus k may grow arbitrarily fast or be chosen after observing H; the number-of-steps supremum is OUTSIDE the label norm. For \(k_N\to\infty\), any bounded starting-label observable, even one determined by the true microscopic environment, has vanishing correlation with the centered final macro-angle arc under the uniform initial prior. This is not a transition-density estimate at the level spacing, the law of the whole path for growing k, or a gap for the original unobserved operator. With no intermediate measurements, consecutive identical impulses alone instead give exp(iksH); the retained amplitude then involves μ(exp(iksx)), not multiplication of measured keep probabilities.

## Two inputs and a correlated-path transport estimate

The single-input theorem b9078878 gives uniformly in any deterministically chosen row, in probability, the full angular output \(r_s\delta_{\theta_i}+(1-r_s)\lambda\) in circular arc distance. The rank-one case of e3e54734 applied to exp(isx) gives \(\langle\psi_i,e^{isH}\psi_i\rangle\to\mu(e^{isx})\) in mean square, including degeneracies. The actual unheated coherent cap \(O(1/\log N)\) is uniform for every such eigenvector. The boundedness of these probabilities implies, by the subsequence criterion,
\[
 \sup_i\|e_{s,i}\|_{L^2_H}\to0,\quad
 e_{s,i}=|M_s(i,i)-r_s|+
 \sup_{B\ {\rm arc}}\left|\sum_{j\ne i}M_s(i,j)g_B(j)-(1-r_s)\lambda(B)\right|. \tag{2}
\]
This need not hold with the supremum inside expectation. To use it along a trajectory chosen by the same frozen realization one needs another estimate.

For every fixed integer \(p\ge1\),
\[
 \sup_{N,i}\sum_j\|M_s(i,j)\|_{L^p_H}\le C_{s,p}<\infty .                    \tag{3}
\]
Indeed let \(A_{ji,k}=\langle\psi_j,H^k\psi_i\rangle\). Weyl invariance makes \(\mathbf E H^{2k}\) scalar. The genuine Weyl Wick expansion, absolute value per pairing, gives
\[
 \sum_j\mathbf E|A_{ji,k}|^2
  \le (2k-1)!!\,[N^{-1}\sum_d q_d]^k\le(2k-1)!! :
\]
the finite covariance has \(q_0=0,\ q_d=s_d^2,\ 0\le s_d\le1,\ \sum_d s_d=N\) and each closed Weyl phase has unit modulus. At k=0 the bound is 1. For completeness a polynomial A of degree at most k in independent standard real Gaussians satisfies
\[
 \|A\|_{2p}\le\sqrt{k+1}\,(2ep)^{k/2}\|A\|_2 .
\]
To see this expand in orthogonal homogeneous Wick chaoses. A chaos of order l with symmetric kernel F has squared norm \(l!\|F\|_2^2\). In its absolute 2p-th moment only matchings without self-contractions of a kernel survive. Each matching costs at most \(\|F\|_2^{2p}\): sum each paired index by Cauchy--Schwarz in the two kernels containing it, replacing each by its conditional Euclidean norm; iterate over the indices. This applies to complex kernels and conjugates. There are at most \((2pl)^{pl}\) matchings; \(l!\ge(l/e)^l\), including the scalar case separately. Sum the chaos bounds by Cauchy--Schwarz and orthogonality. Now take the exponential Taylor series in the norm \(\ell^2_j(L^{2p}_H)\). Its kth term has norm at most
\[
 {|s|^k\over k!}\sqrt{k+1}(2ep)^{k/2}\sqrt{(2k-1)!!}.
\]
The ratio test gives summability for every fixed strength and p. For finite N the series also converges pointwise to the genuine matrix exponential; uniqueness identifies the norm limit. Squaring the resulting row bound proves (3). Neither a large-N cutoff nor matrix-element independence is used.

For any fixed l≥1 and arbitrary nonnegative row errors \(E_j(H)\), starting from a prespecified label i,
\[
 \mathbf E_H\sum_{j_1,\ldots,j_l}
  \Big[\prod_{t=1}^l M_{s_t}(j_{t-1},j_t)\Big] E_{j_l}
 \le \Big[\prod_{t=1}^l C_{s_t,2l}\Big]\sup_j\|E_j\|_{L^2_H},
 \quad j_0=i .                                                               \tag{4}
\]
Use Hölder on the actual product with exponents \(2l,\ldots,2l,2\), then sum the nonnegative numerical row norms backward by (3). This handles the adaptive choice of the next row by an earlier measurement of the same field. Taking \(E=e_{s,i}\) from (2) makes the expected one-step error along the actual history vanish.

## Coupling and long powers

At a given row use one fresh classical uniform variable for the actual and ideal retention flags at thresholds \(M_s(i,i)\) and \(r_s\); it is an observation randomizer, not a resampling of H. The mismatch probability is at most \(e_{s,i}\). On the common scattering branch use another independent uniform for the ordered-angle quantile and the ideal Haar quantile; repeated angles may be split by an extra independent uniform. For \(s\ne0\) non-atomicity of μ gives \(r_s<1\). If \(e_{s,i}\le(1-r_s)/2\), normalization of (2) gives the conditional scattering CDF on \([0,2\pi)\) within \(4e_{s,i}/(1-r_s)\) of the uniform CDF. Quantile error is at most \(2\pi\) times this bound, also at jumps, up to null sets. In bad rows use the trivial diameter and Markov's inequality. For s=0 both transitions are the identity. Successive ideal randomizers are independent of past and H; true retentions carry forward the last error and common scatters reset it. Summing (4) along finitely many dates proves the asserted coupling; conditional failure probability or expected bounded path discrepancy tends to zero in H-probability by Markov. For revisits, the off-label transition to each specified prior angle is at most the arc discrepancy in (2), by taking singleton or decreasing arcs. At most l previously seen angles occur at date l, even if they depend on the path. Conditional on the path the same pointwise bound applies, and (4) finishes. Arbitrary fixed priors follow by averaging the uniform initial estimate.

Finally set \(a_B=g_B-\lambda(B){\bf1}\). Pointwise \(|M_sa_B-ra_B|\le e_s\), simultaneously over B. Positivity gives
\[
 |M_s^k a_B-r^k a_B|\le\sum_{l=0}^{k-1}r^{k-1-l}M_s^l e_s .
\]
A doubly stochastic Markov matrix is a contraction in uniform-label \(L^2\) by Jensen and stationarity, without symmetry or normality. The norm on the right is bounded by \(\|e_s\|_{L^2_i}/(1-r)\) for every k on each single realization. Square, take the indicated suprema, and use (2) to get (1). For the correlation consequence apply Cauchy--Schwarz to the initial observable and note the \(r^k\) term vanishes. No mixing estimate is inferred for arbitrary final label observables.

**Direct dependencies:** b9078878 one-shot native angular halo; e3e54734 rank-one scalarization and genuine Planck covariance (and their established native hypotheses). No new external scientific contract.
