# Actual full signed primitive-cardinality law for ultra-short windows

Keep the literal native odd tower, zero characteristic, \(\tau=10^{-80}\), and true W6 all-lap primitive monodromies. The sole random variable is the common uniform unfolded origin \(x\). Put \(L_N=e^{-N^2}\), \(a_N=L_N/N\), and use the exact positive two-radius smoothed count \(C_{L_N,a_N}\). Use precisely the continuous physical mark of the native quadratic-cardinality theorem, with
\[
 \Phi(x)=\pi(C_{L_N,a_N}(x)-L_N),\quad
 Q_\gamma=\int v_\gamma(x;\phi)^2\,d\phi/(2\pi),\quad
 S_N=\pi^2\sum_{m\ge1}m|A_m|^2.
\]
Write \(j_\gamma(\theta)=\int e^{i\theta v_\gamma(x;\phi)}d\phi/(2\pi)\) and
\[
 \mathcal E(\theta,z,x)=
 \prod_\gamma[j_\gamma(\theta)+z(e^{i\theta v_\gamma(x)}-j_\gamma(\theta))]
 =\sum_{j\ge0}B_j(\theta,x)z^j .
\tag{1}
\]
The product uses the maintained native primitive-period grouping of the complete signed first-order trace sum. No additional origin, phase, or spectral averaging is used.

**Theorem.** For every fixed \(R>1\), as \(N=41^n\to\infty\),
\[
 \sup_{|\theta|,|z|\le R}
 \left|\mathbb E_x\mathcal E(\theta,z,x)
       -\exp\{(z^2-1)\theta^2 S_N\}\right|
 \le e^{-N^2/2}
 \tag{2}
\]
eventually. The normalization is
\[
 S_N={1\over2}\log N+{1\over2}\log(\pi/2)+2\log(3/2)+o(1).
 \tag{3}
\]
In particular at the fixed physical mark \(\theta=1\), the entire signed cardinality sequence is asymptotic in absolute \(\ell^1\) to an even Poisson distribution:
\[
 \sum_{j\ge0}\left|\mathbb E_x B_j(1,x)
       -{\bf1}_{j=2h,\ h\in\mathbb Z_{\ge0}}e^{-S_N}{S_N^h\over h!}\right|
 \le {R\over R-1}e^{-N^2/2}.
 \tag{4}
\]
In (4) the comparison is zero at odd \(j\). It follows that the complete signed subtotals on any varying sets of cardinalities are approximated by the corresponding even-Poisson masses, without selecting primitive phases or taking absolute values of individual microscopic histories. This is stronger than localization to a relative shell.

For \(r\ge0\), let \(D_{r,j}=\mathbb E_x\partial_\theta^r B_j(0,x)\). Uniformly in every \(j\ge0\) the error from the following explicit table is at most \(r!R^{-r-j}e^{-N^2/2}\):
\[
 D_{r,j}^{(0)}=
 \begin{cases}
 (2k)!S_N^k(-1)^{k-h}{\binom{k}{h}\over k!},&
           r=2k,\ j=2h,\ 0\le h\le k,\\
 0,&\text{otherwise}.
 \end{cases}
 \tag{5}
\]
Thus at every fixed even order there is a compulsory alternating exact signed cancellation of divergent cardinality sectors, with additive \(o(1)\), not just an asymptotic ratio. At \(r=2\), the neutral and two-cardinality values are \(-2S_N\) and \(+2S_N\). At \(r=4\), the neutral, two-, and four-cardinality values are \(12S_N^2,-24S_N^2,12S_N^2\), respectively. The total underlying count derivatives of positive order vanish asymptotically. The higher-order statement concerns the complete native marks, not independent primitive surrogates.

## Proof

Use exactly the all-clock native estimates (8) in `native_full_euler_unmatched_charge_shores_unweighted_parity.md`, the trace ordering of (9), and the quadratic continuous mark of `native_quadratic_cardinality_signed_pair_curvature.md`. These inputs apply at every positive smoothing, arbitrarily small. Let \(d=d_\gamma\) and \(\alpha_\gamma\) be the actual ground eigenvalue. Since \(|A_m|\le 2L_Ne^{-a_Nm/N}/N\), the proof of (10)–(11) of the native parity theorem, retaining the window length factor in every term, gives
\[
 \begin{split}
 \max_\gamma M_\gamma&\le C L_N/N,\qquad
 \sum_\gamma M_\gamma^3\le C(L_N/N)^3,\\
 |\sum_\gamma Q_\gamma-2S_N|&\le C L_N^2/N^2,\\
 \sup_x|\sum_\gamma v_\gamma(x)^2-2S_N|
       &\le C L_N^2\log^2(2N)/N^2 .
 \end{split}
 \tag{6}
\]
Here \(M_\gamma=\sup_{x,\phi}|v_\gamma(x;\phi)|\). Explicitly, \(M_\gamma\le C(L_N/N)d|\alpha_\gamma|\); the repeated-lap part has an extra \(q^d\), where \(q<1\). The squared primitive weight bound \(d\sum_{\gamma:d}|\alpha_\gamma|^2\le C\) makes the cubic and repeat errors summable against \(d^2q^d\) and \(dq^d\). The signed square estimate \(d|\sum_{\gamma:d}(\operatorname{Tr}T_\gamma)^2|\le C\min(1,Ne^{-cd})\) bounds the nonneutral square by \(C(L_N/N)^2\sum_{d\ge1}d\min(1,Ne^{-cd})\). This last series is \(O(\log^2(2N))\) by splitting at a constant multiple of \(\log(2N)\). The mean-zero auxiliary phase and exact first-order signed sum are unchanged.

For bounded complex \(\theta,z\), every individual factor of (1) is uniformly near one for \(N\) large. Taylor expansion of its analytic logarithm at one, with absolute remainder bounded by \(C_R M_\gamma^3\), gives
\[
 iz\theta v_\gamma
 -{\theta^2\over2}(z-z^2)v_\gamma^2
 -{\theta^2\over2}(1-z)Q_\gamma+O_R(M_\gamma^3).
\]
The first order converges in the prescribed native trace ordering; second and higher orders are absolutely summable for every fixed \(N,a_N>0\). Summing using (6),
\[
 \mathcal E(\theta,z,x)=
  \exp\big\{iz\theta\Phi(x)+(z^2-1)\theta^2 S_N+\mathcal R_N\big\},
 \qquad
 |\mathcal R_N|\le C_R(L_N/N)^2\log^2(2N).
 \tag{7}
\]
Uniform convergence on each such polydisk and the explicit boundedness at fixed \(N\) permit averaging and coefficient extraction.

The exact count kernel is a convolution of the sharp count with a nonnegative probability kernel (the positivity is the algebraic identity in the parity theorem). Hence \(0\le C_{L_N,a_N}\le N\) and \(\mathbb E C_{L_N,a_N}=L_N\). In particular \(\mathbb E|\Phi|\le2\pi L_N\), \(|\Phi|\le\pi(N+1)\). The elementary complex inequality \(|e^u-1|\le |u|e^{|u|}\) gives
\[
 |\mathbb E e^{iz\theta\Phi}-1|
       \le 2\pi R^2L_N e^{\pi R^2(N+1)}.
\tag{8}
\]
The extra error from \(\mathcal R_N\) in (7) is bounded by
\(e^{\pi R^2(N+1)} |\mathcal R_N|_{\sup} e^{|\mathcal R_N|_{\sup}}\).
This controls complex marks without any unproved count moment or spacing input.

To compute \(S_N\) with no Riemann-sum error at these extraordinarily small radii, set \(b=2\pi L_N/N\), \(s_j=ja_N/N\), \(j=2,3,4\). The elementary absolutely convergent logarithmic identity is
\[
 \sum_{m\ge1}{e^{-s m}(1-\cos bm)\over m}
 =\tfrac12\log {1-2e^{-s}\cos b+e^{-2s}\over(1-e^{-s})^2}.
\]
It follows from the power series of \(-\log(1-z)\). With the native two-radius multiplier \(h_m=2e^{-a_Nm/N}-e^{-2a_Nm/N}\), the endpoint sine formula gives \(S_N=\sum_m h_m^2(1-\cos bm)/(2m)\). Thus \(S_N\) is one fourth the combination with weights \(4,-4,1\) of the three logarithms on the right (without their factor \(1/2\)). Their inner ratios equal \(1+2e^{-s_j}(1-\cos b)/(1-e^{-s_j})^2=1+(2\pi N/j)^2(1+o(1))\), since \(b,s_j\to0\). This proves (3). By (7)–(8) and \(S_N=O(\log N)\), the absolute error in (2) is bounded by \(e^{-N^2+O_R(N+\log N)}\), proving (2).

The \(z\)-coefficient of the comparison at \(\theta=1\) is exactly the even-Poisson law. The Cauchy coefficient estimate on \(|z|=R\) bounds its error by \(R^{-j}e^{-N^2/2}\); summation proves (4). The two-variable Cauchy estimate gives error \(r!R^{-r-j}e^{-N^2/2}\) in (5), and direct expansion of \(\exp((z^2-1)\theta^2S_N)\) gives the displayed constants. Finally at \(z=1\), the genuine physical product equals \(e^{i\theta\Phi}\), so all genuine totals agree with the corresponding vanishing derivatives (also directly from \(\mathbb E|\Phi|=O(L_N)\) and \(|\Phi|\le\pi(N+1)\)).

## Exact scope

These are evaluations of the actual complete signed orbit marker, not a reconstruction that leaves an unknown spectrum functional on the right. The earlier vanishing-endpoint TRACE1129 variance cancellation and native fixed-window parity shell theorem do not provide the full even-Poisson signed cardinality mass or all-order infinitesimal table (5). The present strong scale comes from choosing \(L_N\) so small that even bounded complex marks cannot amplify its rare counts significantly. Its active orbit clocks extend to \(N/a_N\), extraordinarily far beyond the Heisenberg scale. The statement neither establishes the fixed positive local-window count law nor the canonical \(V_N=8/3+o(1)\); the latter remains unresolved.

