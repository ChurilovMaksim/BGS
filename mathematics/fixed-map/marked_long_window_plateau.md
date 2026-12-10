# A true late-window plateau and signed lag decorrelation of the original coherent marks

**Claim ID:** `BGS-TRACE-375`

**10 December 2026. A specific fixed-coupling asymptotic, with both time scales stated.** Take \(\tau=10^{-80}\), odd \(N\to\infty\) with \(7\nmid N\) (density \(6/7\) among the odd dimensions). Let \(Y_m\) be the actual coherent two-mark average in [the primitive-mark criterion](physical_full_pair_equivalence_two_primitive_marks_20261209.md), \(\mu\) its actual real normalization, \(M\ge0\), and \(T\) a positive integer. Write the eigenvalues as \(e(\theta_k)=e^{2\pi i\theta_k}\), and let \(\Delta_N=\min_{k\ne l}\|\theta_k-\theta_l\|_{\mathbb R/\mathbb Z}\). The [algebraic spectral simplicity theorem FM-008](frozen_algebraic_spectral_simplicity.md) gives \(\Delta_N>0\) for each of these actual unitaries; the distinct-eigenvalue hypothesis has not been silently dropped.

Define
\[
 C_d(M,T)=\frac1{NT\mu^2}\sum_{m=M+1}^{M+T}Y_{m+d}\,\overline{Y_m},
 \qquad d\ge0.
\]
Uniformly in \(M\ge0\), \(d\ge0\),
\[
 \begin{aligned}
 C_0(M,T)&=1+O_\tau\!\left((\log N)^{-1}
            +\frac{1+\log N}{T\Delta_N}+\frac NT\right),\\
 C_d(M,T)&=N^{-1}\operatorname{Tr}U^d+O_\tau\!\left((\log N)^{-1/2}
            +\frac{1+\log N}{T\Delta_N}+\frac NT\right).            \tag{1}
 \end{aligned}
\]
Consequently the iterated limit \(\lim_{N\to\infty,7\nmid N}\lim_{T\to\infty} C_0(0,T)=1\), and the corresponding limits of \(C_d\) vanish for each fixed positive lag. The limit in \(T\) is genuine at every fixed \(N\), by the geometric-sum argument below. For an explicit joint scale use the [FM-011 effective gap floor](frozen_effective_gap_floor.md)
\(\Delta_N^*=2^{-N(N-1)/2} e^{-\mathcal B_N/2}/\pi\), with \(\mathcal B_N\) as defined there and the same transcendence-theorem input. For every \(T\ge(1+\log N)^2/\Delta_N^*\), and **any window start**, \(C_0=1+O_\tau(1/\log N)\) and
\[
 \sup_{1\le d\le c\log N}|C_d(M,T)|=O_\tau((\log N)^{-1/2}).
\]
The last step uses the actual [FM-007 logarithmic trace estimate, (9)](frozen_seven_cut_reduction.md#short-time-trace-input-used-for-the-unconditional-bound) \(|\operatorname{Tr}U^d|/N=O(N^{-1/40})\) in this range. The effective dephasing time here is astronomically larger than \(N\); substituting \(T\asymp N\) is not valid. The [log-free dephasing proof](marked_long_window_logfree.md) gives the same error rates with the weaker window-length requirement \(T\ge(1+\log N)/\Delta_N^*\). The [sparse-collision variant](marked_long_window_sparse_collisions.md) records a local near-pair criterion instead of a minimum-gap hypothesis and explains precisely why it does not yield \(T\asymp N\). The value 1 for the zero lag is not distinctive of CUE: simplicity plus control of the marked diagonal, not microscopic spectral repulsion, produce it. No Gaussian law, independence of the shifted traces, result for seven-divisible dimensions, or BGS universality is asserted.

## Proof and normalizations

Write \(a_k=\langle k,A_Nk\rangle\), \(|a_k|\le1\). By [the quantitative physical-edge diagonal estimate](marked_sparse_heisenberg_quantum_rate.md),
\[
 N^{-1}\sum_k|a_k-\mu|^2=O_\tau(1/\log N),\qquad
 N^{-1}\sum_k a_k=\mu+O_\tau(N^{-c_0})
\]
for some \(c_0>0\). For the second estimate, take \(R=c\log N\) small enough in that note's smooth finite-edge approximation (4), use the torus trace correspondence at the exponentially bounded fixed-order seminorm, and approximate its integral by \(\mu\). Thus \(N^{-1}\sum|a_k|^2/\mu^2=1+O_\tau(1/\log N)\), using the variance identity around \(\mu\), whereas \(N^{-1}\sum_k||a_k|^2/\mu^2-1|=O_\tau((\log N)^{-1/2})\) by Cauchy–Schwarz. For the iterated-limit assertions alone the original qualitative [December 9 proof](physical_full_pair_equivalence_two_primitive_marks_20261209.md) suffices instead.

Replace each phased \(Y_j\) by \(S_j=\sum_k a_k e(j\theta_k)\). The known edge replacement bounds the absolute difference by \(C_\tau N\lambda^{-\lfloor j/2\rfloor}\). All amplitudes have modulus at most \(N\). In the normalized consecutive-block covariance this replacement costs \(O_\tau(N/T)\), uniformly for every start and nonnegative lag, by the summable geometric tail. The common phases from \(\eta_j=e(\coth(j\log\lambda/2)/(4\sqrt2 N))\) may be omitted as in the actual statement: \(|\eta_{m+d}\overline{\eta_m}-1|\le C \lambda^{-m}/N\) for \(d\ge0, m\ge1\), so this extra error is only \(O(1/T)\).

Expand \(S_{m+d}\overline{S_m}\). After the \(1/(NT)\) average its diagonal is \(N^{-1}\sum_k |a_k|^2 e(d\theta_k)\). Its off-diagonal has absolute size at most
\[
 \frac1{2NT}\sum_k\sum_{l\ne k}1/\|\theta_k-\theta_l\|
 \le \frac{1+\log N}{T\Delta_N}.
\]
Indeed the consecutive geometric average in any starting window is at most \(1/(2T\|x\|)\). Starting at the center \(k\), split other angles into clockwise and counterclockwise arcs of half a turn; the \(j\)-th angle on either arc has distance at least \(j\Delta_N\). Summing the harmonic series gives the displayed bound. The diagonal statements above prove (1). In the effective joint estimate note also \(\Delta_N^*\le\Delta_N\le1/N\). This uses only full dephasing on a window whose length pays the gap, never an unjustified interchange of limits.

## Several physical charges: a rank-one limit and stronger signed lag bound

Let \(J\) be any fixed finite set of signed integer charges (including \(0\) if desired). Write \(Z_{m,j}=\eta_{m,j}\operatorname{Tr}_{E_{x_{m,j}}}(V^m W(-j e_1/N))\) in the December 9 centered convention, \(Z_{m,0}=\operatorname{Tr}U^m\). Put \(z_j=\int e^{ij\Phi_\tau}\), with \(z_0=1\); no division by a possible zero \(z_j\) is needed. The same edge estimates hold for each fixed charge (constants may depend on \(J,\tau\)); the translated displacement and the geometric tail are just scaled by \(j\). On the explicit windows above,
\[
 \sup_{0\le d\le c_J\log N}\left|
 \frac1{NT}\sum_{m=M+1}^{M+T}Z_{m+d,j}\overline{Z_{m,k}}
    -{\bf1}_{d=0}z_j\overline{z_k}\right|
       =O_{J,\tau}(1/\log N)\qquad(j,k\in J).                       \tag{2}
\]
Hence these actual noncentral marks are not independent in this second-moment sense: their zero-lag covariance is rank one if the vector of their means is nonzero. Their residual after subtracting \(z_j\operatorname{Tr}U^m\) has mean squared modulus \(O_{J,\tau}(N/\log N)\) on these windows. The coherent symmetric pair and the central comparator are included by taking linear combinations of rows. For unphased different-charge pairs, account for the known phases: their limiting constant phase factors differ from one by \(O_J(1/N)\), so the conclusion on these windows is unchanged, as the averaged squared norms are bounded in \(1/(NT)\) normalization by (2). The explicit phased statement avoids any convention ambiguity.

Here is why the signed nonzero-lag error in (2) improves upon the elementary Cauchy bound in (1). The [actual short-time model estimate FM-007, (10)–(12)](frozen_seven_cut_reduction.md#short-time-trace-input-used-for-the-unconditional-bound) has an explicit version with any inserted smooth symbol \(b\). Write \(\mathcal L_d(b)=N^{-1}\operatorname{Tr}(U^{-d}\operatorname{Op}_N(b))\). In its localization proof decompose \(b=b\chi_\delta+\sum_i(b a_i)d_i\), with the same displacement functions and cohomological coefficients. The near-return part has Hilbert–Schmidt upper bound \(C\|b\|_{C^4}e^{Cd}(\delta+N^{-1/2}\delta^{-8})\), using \(\|b\chi_\delta\|_2\le\|b\|_\infty\|\chi_\delta\|_2\) and the product derivative bound. Each remaining term costs \(C\|b\|_{C^4}N^{-1}e^{Cd}\delta^{-10}\) by the same trace cyclicity and Egorov estimate. Positive powers follow by taking adjoints. Choose \(\delta=N^{-1/20}\), and insert the finite-edge symbols of \(E_{N,j}\) or their conjugates up to \(R=\lfloor c'\log N\rfloor\), whose \(C^4\) norms are bounded by \(e^{C'R}\) and whose operator approximation has negative-power error by (4) of [the sparse-time note](marked_sparse_heisenberg_quantum_rate.md). Small fixed \(c',c_J>0\) yield, for some \(\epsilon>0\),
\[
 N^{-1}|\operatorname{Tr}(U^d E_{N,j})|+
 N^{-1}|\operatorname{Tr}(U^d E_{N,j}^*)|=O_{J,\tau}(N^{-\epsilon}),
 \qquad 1\le d\le c_J\log N .
\]
There is no claim of this polynomial bound for a single Heisenberg-time trace.

For the dephased diagonal use \(a_{j,l}=\langle l,E_{N,j}l\rangle\). Its mean differs from \(z_j\) by a negative power of \(N\) and \(N^{-1}\sum_l|a_{j,l}-z_j|^2=O_{J,\tau}(1/\log N)\), by the same complex-symbol version of the sparse-time proof. Expand \(a_{j,l}\overline{a_{k,l}}\) around \(z_j\overline{z_k}\). The joint centered term sums in absolute mean to at most \(O(1/\log N)\). At \(d=0\) the two linear terms have negligible mean; at positive logarithmic lags they are sums of the displayed inserted traces and ordinary traces and are again negligible. The geometric off-diagonal and summed finite-edge remainder have already been bounded on these windows. This proves (2). The square-mean statement is unchanged by possible degeneracies outside the declared dimension set only if those degeneracies are dealt with separately; no such extension is implicit.
