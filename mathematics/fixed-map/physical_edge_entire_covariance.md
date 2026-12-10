# The complete fixed-coupling edge covariance and its nonzero mixed term

**BGS-TRACE-398 (scoped).**

**10 December 2026.** For the two [normalized physical Hermitian edge quadratures](physical_edge_joint_law.md) at the literal \(\tau=10^{-80}\), let \(\Sigma\) be the Green–Kubo covariance of their logarithmic-time Gaussian operator law. The order is **cosine divided by \(\tau^2\)**, **sine divided by \(\tau\)**, centered by their respective classical means. The following are outward intervals for the entries:
\[
\begin{aligned}
5925.0734616876113620406 &< \Sigma_{11} <5925.0734616876113620407,\\
-0.01984919251671678120785833 &< \Sigma_{12}=\Sigma_{21}
       <-0.01984919251671678120785832,\\
197.1815570229064349956518067613819144 &< \Sigma_{22}
       <197.1815570229064349956518067613819147 .
\end{aligned}                                                               \tag{1}
\]
In particular the two coordinates of the limiting Gaussian are **not independent**, despite a correlation coefficient strictly between \(-0.0000185\) and \(-0.0000183\). The unnormalized covariance is obtained by multiplying the entries by \(\tau^4,\tau^3,\tau^2\), respectively. The sine entry and the effective physical pressure machinery are in [the sine-variance note](physical_edge_sine_variance.md). The distribution of Floquet eigenphases and the distribution of matrix diagonals in an eigenbasis of \(U_N\) are not the laws here.

## 1. Reducing the zero-coupling covariance to arithmetic orbits

Write \(C=S^{\mathsf T}\), \(\lambda=3+2\sqrt2\), and \(\mathcal S\) for the 32 native Fourier indices of the actual ordinary-midpoint symbol \(g=\sum c_n e_n\). In the unperturbed cat let \(B=\Psi_0\) be the two-arm phase divided by \(\tau\):
\[
 B=\sum_{n\in\mathcal S}2\pi i c_n\sum_{j\in\mathbb Z}d_j(n)e_{C^j n},\qquad
 d_j(n)=\begin{cases}\lambda^{-j}A_n,&j\ge0,\\-\lambda^{j}D_n,&j<0,\end{cases}
\]
where \(A_n=(2k-l\sqrt2)/4,\ D_n=(2k+l\sqrt2)/4\) for \(n=(k,l)\). These are the [native edge coefficients](primitive_edge_normalization.md), not raw modular coefficients. The zero-coupling limits of the two centered normalized sources are \(-\tfrac12(B^2-\int B^2)\) and \(B\). The second can be replaced in **all Green–Kubo covariances** by the time-cohomologous smooth \(D=(g_q-g_p)/2\). For any centered Wiener symbols \(a,b\) define the orbit coefficients \(a_{\mathcal O}=\sum_{n\in\mathcal O}\widehat a(n)\) on nonzero dual \(C\)-orbits. Absolute convergence gives directly
\[
 \sum_{j\in\mathbb Z}\int a\,(b\circ S^j)
    =\sum_{\mathcal O}\operatorname{Re}(a_{\mathcal O}\overline{b_{\mathcal O}})
       \quad(a,b\text{ real}).                                               \tag{2}
\]
Every pair of indices on the same nonzero orbit contributes exactly once on the left. Equivalently a Wiener coboundary has zero orbit coefficients; for the two-arm phase this also follows from its absolutely convergent shifted reindexing. Replacing \(S\) by \(S^{-1}\) in the two-sided sum does not change it.

The middle crucial computation is to sum over the *common* iterate of a frequency pair before making a cutoff. For \(n=(k,l),m=(p,s)\) and \(d\ge0\), put
\[
 \begin{split}
 W_d(n,m)&=\sum_{j\in\mathbb Z}d_j(n)d_{j+d}(m)
  =\lambda^{-d}\{W_0(n,m)-dD_n A_m\},\\
 W_0(n,m)&=\frac{\sqrt2}{32}\,[6kp+3ls-4(ks+lp)] .
 \end{split}                                                                \tag{3}
\]
The ranges \(j\ge0,\ j<-d\) are two geometric series and give \(\lambda^{-d}(A_nA_m+\lambda^{-2}D_nD_m)/(1-\lambda^{-2})\); \( -d\le j<0\) gives the displayed \(d\) identical cross terms. Symmetry gives \(W_{-d}(n,m)=W_d(m,n)\). The orbit of \(C^j n+C^{j+d}m\) equals that of \(n+C^d m\). Thus the orbit histogram \(H\) of the leading cosine **in units \(\pi^2\)** is obtained by adding
\[
  2(2-\mathbf1_{d=0})\,c_n c_m W_d(n,m)
      \quad\text{to}\quad H_{[n+C^d m]},\qquad n,m\in\mathcal S,\ d\ge0,     \tag{4}
\]
discarding zero targets (centering). The sign is positive: the cosine contributes \(-1/2\), while \((2\pi i)^2=-4\pi^2\). For \(d>0\) the negative separations give the identical orbit contribution after swapping the two native modes, hence the factor of two. The sine histogram \(J\), **in units \(\pi\)**, adds \(i(k-l)c_n\) to \(J_{[n]}\). Equations (2)–(4) give the bare matrix entries as \(\pi^4\|H\|_2^2,\ \pi^3\operatorname{Re}\langle H,J\rangle,\ \pi^2\|J\|_2^2\). One must combine coincident orbits *before* squaring.

An exact canonical representative minimizes lexicographically \((2k^2+l^2,k,l)\) along the orbit, by comparing a point with its two \(C^{\pm1}\) neighbors while the key decreases. Indeed \(2k^2+l^2=((\sqrt2k+l)^2+(\sqrt2k-l)^2)/2\); after \(C^j\) the two positive terms acquire opposite factors \(\lambda^{2j}\) and \(\lambda^{-2j}\). Both projections are nonzero for any nonzero integer label. The quadratic key is strictly convex in \(j\), diverges at both ends, and can tie only at two adjacent minimizers. Lexicographic comparison breaks such ties without introducing a second local minimum.

## 2. Completeness, mixed sign, and explicit error budgets

The mixed zero-coupling covariance is in fact an exact algebraic multiple of \(\pi^3\):
\[
 \Sigma_{12}(0)=\pi^3
   \left(-\frac{149973}{12500000}+
                 \frac{51398961}{6400000000}\sqrt2\right).                   \tag{5}
\]
To see why the search can end, \(I(k,l)=2k^2-l^2\) is \(C\)-invariant. On \(\mathcal S\), \(|I|\le162\) and each \(|\sqrt2 k\pm l|\) is between \(2/5\) and 14. Consequently
\[
 |I(n+C^d m)|\ge (2/5)^2\lambda^d-14^2\lambda^{-d}-324>162
                     \qquad(d\ge5).
\]
No such bucket meets \(J\). For \(0\le d\le4\), if \(n+C^d m=C^j u\) for \(u\in\mathcal S\), both target projections are bounded by \(14(1+6^4)\); but for \(|j|\ge7\) one native projection is stretched to \(>(2/5)5^7>14(1+6^4)\). Thus \(|j|\le6\). The bare mixed sum from the \(d=0,1,2,3,4\) layers, as coefficient pairs \(a+b\sqrt2\) with denominator \(4000\cdot256000000\) and the outside \(\pi^3\) removed, is respectively
\[
 (0,-359309920),\ (-344156160,143631680),\
 (-11941632000,8439512000),\ (0,0),\ (0,0).
\]
The exact negative sign follows also by squaring \(51398961\sqrt2<512\cdot149973\). The checks use the true Gaussian integer units \(4000c_n\), including the midpoint parity, rather than symmetrizing away an imaginary coefficient.

For the cosine diagonal, let \(H_R\) retain \(0\le d\le R\) in (4), \(r=1/5>\lambda^{-1}\). The native \(\sum|c_n|<2,\ |A_n|,|D_n|\le5,\ |W_0|\le25(1+r^2)/(1-r^2)<28\). Summing the positive majorant before grouping gives
\[
 \begin{split}
 \|H\|_1,\ \|H_R\|_1&\le8[28+2(28r/(1-r)+25r/(1-r)^2)]<500,\\
 \|H-H_R\|_2&\le\|H-H_R\|_1\le E_R
  :=16r^{R+1}\left[\frac{28+25(R+1)}{1-r}+\frac{25r}{(1-r)^2}\right].
 \end{split}
\]
Hence the physical (bare) cosine variance tail is at most \(\pi^4(1000E_R+E_R^2)<2\cdot10^{-36}\) at \(R=64\). The replay uses the slightly sharper actual displayed majorant \(<500\). The rational-radical calculation has 57,274 occupied nonzero buckets before discarding any zero coefficient; 34 zero-label terms were discarded. It gives
\[
 5925.07346168761136204068481982385531
    <\Sigma_{11}(0)<
 5925.07346168761136204068481982385532 .
\]
This final interval includes the analytic truncation, not just arithmetic rounding. The raw \(\sqrt2\)-coefficient products become very large and nearly cancel; the exact replay encloses \(\sqrt2\) by integer square root at 250 decimal places, not binary floating point.

**Independent check without (3), orbit buckets, or canonical representatives.** Truncate the actual two-arm \(B\) at \(-R\le j<R\), convolve its full finite Fourier polynomial to form \(-B_R^2/2\), and assemble all signed Fourier coincidences of both observables directly at \(j=0,\pm1,\ldots\). If the two finite supports have radius \(M\), both projections of every nonzero frequency lie in absolute value between \(1/(3M)\) and \(3M\) (their product is a nonzero integer). Thus a lag with \(5^{|j|}>9M^2\) is impossible. The independent computation in the original frequency basis uses no dual-orbit key and does not replace the sine by \(D\). At \(R=11\) it uses 662 nonzero phase frequencies, 201,434 squared-phase frequencies and 1,549,134 direct coefficient matches. The three *direct finite* entries are approximately \(5925.073461687676,-0.0198491924414,197.181555527252\), respectively. For \(r'=5/29>\lambda^{-1}\), \(\|B/\pi\|_A,\|B_R/\pi\|_A\le30\) and \(\|(B-B_R)/\pi\|_A\le30(r')^R\) by summing the native tails; the centered cosine support difference in units \(\pi^2\) is therefore at most \(900(r')^R\). Dropping zero labels only shrinks that Wiener seminorm. Thus direct Green–Kubo errors for cosine, mixed and sine are bounded by \(810000\pi^4(r')^R,\ 40500\pi^3(r')^R,\ 1800\pi^2(r')^R\), respectively, by (2). In particular the entirely independent direct expansion at \(R=11\), even with its coarser proven mixed error \(<0.005026\), certifies the strict bare mixed sign.

## 3. Effective transfer to the true nonlinear physical map

Use the analytic \(C^{1/4}\) source \(\Psi_t\circ H_t\) and forward geometric potential from [the sine variance proof, §2](physical_edge_sine_variance.md). In complex \(|t|\le2R_0,\ R_0=10^{-19}\), its norm is \(<2\cdot10^7\). The two uncentered sources
\[
 a_{1,t}=\frac{\cos(t\Psi_t\circ H_t)-1}{t^2},\qquad
 a_{2,t}=\frac{\sin(t\Psi_t\circ H_t)}{t}
\]
have removable values at zero and respective Hölder norms \(<3\cdot10^{14},3\cdot10^7\) by the power series in the Hölder Banach algebra. Deterministic centering constants give only linear tilt terms, not Hessian changes. Let \(S_c=10^{-21},S_s=10^{-14}\). For the geometric potential plus \(z_c a_{1,t}+z_s a_{2,t}\), on \(|z_c|\le2S_c,\ |z_s|\le2S_s\) the fixed two-sided code bound has \(K=10^{11}|t|+10^{15}|z_c|+10^8|z_s|\). The one-sided norm is at most \(100K<0.0005\). The fixed reference transfer norm \(\le9\), resolvent \(<80\), and \(9(e^{.0005}-1)<1/80\) therefore give the same holomorphic pressure branch \(|\mathcal P|<.06\) on this whole polydisk. It is the true physical pressure on real parameters for the reasons in the sine note, not a surrogate positive-orbit weight.

Cauchy gives \(\sup_{|t|\le R_0}|\partial_{z_c}^2\mathcal P(t,0,0)|\le 2(.06)S_c^{-2}\) and \(\sup|\partial_{z_c}\partial_{z_s}\mathcal P|\le .06/(S_cS_s)\). Multiply by \((|\tau|/R_0)/(1-|\tau|/R_0)\) for the difference between \(t=0\) and the true \(\tau\). These errors are \(<1.3\cdot10^{-20}\) and \(<6.1\cdot10^{-28}\), respectively. Combining with the separate sine bound and the exact printed enclosures proves (1). The small nonzero covariance is not an assumption of genericity.

The finite checks are **not** tests of the asymptotic quantum Gaussian. The orbit and direct-lag replays independently reproduce the relevant arithmetic; the Lean module checks the short mixed sum by native decision (trusting its compiled evaluator) and the final exact rational-radical sign arithmetic without axioms. The analytic tail and pressure estimates are not formalized.
