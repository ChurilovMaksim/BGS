# Literal Pell-residue-resolved signed high-clock increments

**Claim:** BGS-TRACE-1156.

**Scope.** Actual original fixed zero-boundary \(U_N\), \(\tau=10^{-80}\), \(N=41^n\), exact Pell clock \(T=5N/41\) and unfolded tooth distance \(D=N/T=41/5\). Let \(I_i,I_j\) be two fixed unfolded intervals, \(s_i(v),s_j(w)\) their signed endpoint incidences (left -1, right +1; degenerate interval zero). Use the existing independently audited fixed-window distinct-orbit high-clock increment note and its exact W6 and forward corrected primitive expansions. This refinement resolves the signed total increment by **all individual Pell residue classes**, in arithmetic mean absolute error, not by a positive sampler or selected trajectories. It retains the super-Heisenberg scope \(N^2/\log N \ll K_0<K_1\ll N^2\). No canonical \(m\asymp N\) limit or pointwise scaled control of residue zero is asserted.

For \(r\in\{0,\ldots,T-1\}\), let \(\Delta Q_{r,ij}\) be the complete covariance increment at Jackson cutoffs \(K_1,K_0\) restricted to positive clocks \(m\equiv r\pmod T\), including the ordinary factor \(2\Re\) from the conjugate shore. Let \(\Delta C_{r,ij}\) denote its **complete distinct-geometric-orbit** part, in the respective actual W6 or forward corrected primitive-only expansion. Then
\[
 \sum_{r=0}^{T-1}|\Delta Q_{r,ij}|=o(1),
 \qquad
 \frac1T\sum_{r=0}^{T-1}
  \left|T\Delta C_{r,ij}+\log(K_1/K_0)\Gamma_{ij}(r/T)\right|=o(1),
 \tag{A}
\]
where the arithmetic folded endpoint Gram is
\[
 \Gamma_{ij}(u)=\frac1{2\pi^2}
 \sum_{\substack{v,w\\ v-w\in D\mathbb Z}}
 s_i(v)s_j(w)\cos\left(2\pi u(v-w)/D\right).
 \tag{B}
\]
Both expansions hold separately, with or without the verified deleted corrected primitive library in the latter. For the W6 expansion all geometric repeats and re-marked diagonal counts remain included. The pointwise limit at residue \(r=0\) of the *scaled* expression in (A) is not implied by the mean.

## 1. Exact monotonicity of the discrete Jackson coefficients

Put \(n=K+1\), \(u_n(k)=(n-|k|)_+\). The tent normalization cancels in the exact Jackson coefficient \(c_{K,m}=(u_n*u_n)(m)/D_n\) with \(D_n=(2n^3+n)/3\). For integers \(m\ge0\),
\[
 (u_n*u_n)(m)=
 \begin{cases}
 D_n-nm^2+(m^3-m)/2,&0\le m\le n,\\
 ((2n-m)^3-(2n-m))/6,&n\le m\le2n,\\
 0,&m\ge2n.
 \end{cases}
 \tag{C}
\]
Indeed \(\Delta^2 u_n=\delta_{-n}-2\delta_0+\delta_n\) for the centered second difference, so \(\Delta^2(u_n*u_n)(m)=u_n(m+n)-2u_n(m)+u_n(m-n)\). This is \(-2n+3m\) on the first nonnegative branch and \(2n-m\) on the second. The first cubic has that second difference and matches at \(m=0,1\) from evenness; the second has the required difference and vanishes at \(m=2n-1,2n\). Both agree at \(m=n\).

For each fixed integer \(m\), \(c_{K,m}\) is nondecreasing in integer \(K\). Here is a simple real-variable certificate evaluated between consecutive integer n: on the outer branch put \(x=2n-m\), set the ratio zero for \(x\le1\) (which has the correct values at the support edge integers), and use the displayed cubic for \(1\le x\le n\). Its derivative numerator is \((6x^2-2)D_n-(x^3-x)D_n'\). The first term is at least \((8/3)x^2 n^3\), and the second is at most \((7/3)x^2n^3\) for \(1\le x\le n,\ n\ge1\). Hence the ratio increases. On the inner branch \(n\ge m\ge1\), the derivative numerator of \(1-c\) is
\[
 m^2(D_n-nD_n')+\tfrac12(m^3-m)D_n'
 \le-\tfrac43m^2 n^3 + \tfrac76m^2n^3<0.
\]
Here \(D_n'=2n^2+1/3\) and \(m\le n\). The two formulas agree at \(x=n\); \(m=0\) is constantly one. Thus \(a_m=c_{K_1,m}^2-c_{K_0,m}^2\ge0\) at every integer \(m\).

## 2. Absolute whole-covariance control on every residue partition

For any of the stated expansions let \(p_m\) denote its full literal or corrected remaining scalar trace. With \(\widehat f_{i,+}(t)=\int_{I_i}e^{2\pi i t x}\,dx\), one has
\[
 \Delta Q_{r,ij}=2\Re\sum_{m\equiv r,\ m>0}
 a_m\frac{|p_m|^2}{N^2}
 \widehat f_{i,+}(m/N)\overline{\widehat f_{j,+}(m/N)}.
\]
For the same interval the summands are nonnegative by (C). The preceding fixed-window high-clock note proves the *full* same-interval increments \(\Delta Q_{ii}\), \(\Delta Q_{jj}\) are \(o(1)\) independently in each model: physical by native BV/arc cap and Jackson smoothing, forward corrected by the one-sided radial bandpass argument, and corrected after library deletion by its additive full pair stability. Cauchy--Schwarz over all positive m with weights \(a_m|p_m|^2/N^2\) gives
\[
 \sum_r|\Delta Q_{r,ij}|\le\sqrt{\Delta Q_{ii}\Delta Q_{jj}}=o(1).
\]
This sum is absolute without assuming that mixed covariances have a sign. No factor T is lost, despite the linearly growing number of residues. It would hold for any partition of frequencies, but the diagonal analysis below detects the specific native Pell spacing.

## 3. Uniform diagonal sum and folded endpoint phases

The same-geometric-orbit diagonal with exact W6 re-marking is \(m+e_m\). Its known bound is
\[
 e_m=O(m\theta^m)+O(m^2N^{-2}e^{Cm/N^2}+N^{-1}m^3b^m)
\]
with fixed \(\theta,b<1\). In the forward corrected primitive-only expansion it is \(m+O(m\theta^m)\); removing its verified logarithmic primitive library changes this diagonal by an exponentially small term in the relevant range of odd m. Since \(0\le a_m\le1\), upper support \(2K_1\), and both interval Fourier factors divided by N have product \(O_{ij}(\min(N^{-2},m^{-2}))\), the diagonal error summed **absolutely** over all residues is \(O_{ij}(K_1/N^2+N^{-2})=o(1)\) (and \(o(1)\) in the other expansion as well). This is not a uniform scaled residue estimate for this error.

Replacing the diagonal by m, write \(b_m=a_m/m\), extending \(b_0=0\). Its global total variation is \(O(K_0^{-1})\). To verify, for a single cutoff the sequence \(d_{K,m}=(1-c_{K,m}^2)/m\) for \(m\ge1\), \(d_{K,0}=0\), has absolute first-difference sum \(O(K^{-1})\): normalized tent convolution gives \(\sup|\Delta^2 c_K|\ll K^{-2}\) by distributing centered differences to the tent factors (or by (C)); evenness makes \(|c_{K,1}-1|\ll K^{-2}\). Consequently \(1-c_{K,m}^2\ll m^2/K^2\) and the consecutive difference is \(O((m+1)/K^2)\) for \(1\le m\le2K+1\), where the actual zero extension is understood. Dividing by m shows \(O(K^{-2})\) consecutive variation on this range, including its first term. The exact \(1/m\) tail is monotone with total variation \(O(K^{-1})\). Take \(b=d_{K_0}-d_{K_1}\).

For residue r choose its first positive representative \(\widetilde r=r\) when \(r>0\), or \(T\) when \(r=0\). Partition the positive m into consecutive blocks of T integers. In each block the difference between T times its selected \(b_{\widetilde r+kT}\) and the sum of all b in the block is bounded by T times the variation in that block. Summing gives the uniform estimate
\[
 T\sum_{m\equiv r,\ m>0} b_m
   =\sum_{m\ge1} b_m+O(T/K_0)
   =\log(K_1/K_0)+o(1).
 \tag{D}
\]
The last identity is the already checked tent-taper harmonic limit \(\sum_{m\ge1} c_{K,m}^2/m=\log K+C_J+o(1)\). Both K tend to infinity and \(T/K_0=o(1)\). This proof handles r=0 with no division by r.

For an endpoint difference \(\delta=v-w\), if \(\delta\in D\mathbb Z\), all \(e^{2\pi i m\delta/N}\) in the residue are exactly the common phase \(e^{2\pi i r\delta/N}\), even in the case r=0. Otherwise \(e^{2\pi i T\delta/N}=e^{2\pi i\delta/D}\ne1\), fixed away from one for these fixed endpoints. Summation by parts over the residue progression gives
\[
 \left| T\sum_{m\equiv r}b_m e^{2\pi i m\delta/N}\right|
 \le C_\delta T\bigl(|b_{\widetilde r}|+
            \sum_{k\ge0}|b_{\widetilde r+(k+1)T}-b_{\widetilde r+kT}|\bigr)
 \ll_\delta T/K_0=o(1)
\]
uniformly r. The initial term and the sampled variation are bounded by the global variation, using \(b_0=0\).

The interval Fourier identity \(\widehat f_{i,+}(m/N)/N=(2\pi i m)^{-1}\sum_v s_i(v)e^{2\pi i m v/N}\) now gives
\[
 T\Delta Q^{\mathrm{diag},m}_{r,ij}=
 \log(K_1/K_0)\Gamma_{ij}(r/T)+o(1)
\]
uniform r for the substituted m-diagonal. The coefficient is \(1/(2\pi^2)\) from \(2\Re\) of the positive shore. Combining with the estimated absolute error on the true diagonal and section 2 proves (A), since distinct means complete covariance minus the entire same-geometric-orbit diagonal.

## 4. Signed mass consequences and exact boundary

For a self interval of positive length \(L\notin D\mathbb Z\), \(\Gamma_{ii}=1/\pi^2\) on every residue; for \(L=kD\), \(\Gamma_{ii}(u)=(1-\cos(2\pi k u))/\pi^2\ge0\). More generally (B) is a real Hermitian Gram on the folded classes of endpoints, because \(v,w\) in the same class contribute the product of complex signed incidences at phases \(e^{2\pi i u v/D}\). Thus for any self interval the sum of the **positive parts** of actual signed distinct high-clock increments over all Pell residue classes is \(o(1)\), even if the total negative logarithmic increment diverges. In the nonresonant self case almost every residue (a fraction \(1-o(1)\)) has scaled distinct increment \(-\pi^{-2}\log(K_1/K_0)+o(1)\) with a threshold tending to zero by Markov's inequality on (A).

Moreover, the absolute-error estimate implies uniformly for **every** subset \(A_N\) of Pell residues
\[
 \sum_{r\in A_N}\Delta C_{r,ij}
  =-\frac{\log(K_1/K_0)}{T}\sum_{r\in A_N}\Gamma_{ij}(r/T)+o(1).
 \tag{E}
\]
If the cutoff ratio tends to infinity, choose a shrinking residue window around the exact Pell multiples, containing asymptotically \(c T/\log(K_1/K_0)\) residues for fixed \(c>0\). For a nonresonant self interval the complete signed distinct increment in this window tends to \(-c/\pi^2\). These are actual super-Heisenberg clocks localized even modulo the linearly growing native Pell period. The error is still absolute, not only relative to the diverging global total.

No conclusion at actual early Pell multipliers \(m=kT\), \(k=O(1)\), follows. The contribution of \(m=O(N)\) to the unscaled full increment is \(o(1)\) by the cited high-clock theorem (small taper difference), and this includes the canonical test clocks. In particular (E) does not force an unmarked canonical \(V_N\) sign or 8/3 limit, nor pointwise **scaled** behavior at the exceptional residue 0. The new information is full signed cancellation resolved by the arithmetic tower and its folded endpoint incidence, at high smoothing scales. It uses no random-phase replacement, altered coupling, or assumption of bounded pair variance.
