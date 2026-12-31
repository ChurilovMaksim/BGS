# Sharp short-trace upper-pin coefficient and complete mesoscopic crystallization at extremal escape

Use the positive physical mark \(Z_N=e^{-\sum_j Q_N(x-y_j)}\) of the cluster-capacity companion (9a02ff13), original levels in a circle of unfolded length \(N\), common uniform origin, and \(0<a<b\). Consider an integer \(H=H_N\to\infty\), \(H=o(N)\), such that
\[
 b_N=\frac1N\sum_{m=1}^{H-1}(1-m/H)|p_m|\longrightarrow0,\qquad
 p_m=\operatorname{Tr}U_N^m .
\tag{1}
\]
Put \(M=N/H\), not the discrepancy quantity of the companion. This applies to the actual all-odd fixed unitary without preprocessing the eigenbasis or assuming anything about late powers.

**Conclusions.** The sharp lower bounds (4)-(5) of the companion for the *deficiency* \(\mathbb E[(1-Z_N)^\gamma]\) apply with this \(M\), \(1/2\le\gamma\le1\). In particular
\[
 \liminf\sqrt{N/\log N}\,\mathbb E(1-Z_N)
 \ \ge\ 2\sqrt{\frac{ab}{\pi\log\beta}}
 \ >\ 2\sqrt{\frac{2ab}{\pi\log(3+2\sqrt2)}}
\tag{2}
\]
for the native TRACE-113 exponent \(1<\beta<\sqrt{3+2\sqrt2}\). The first constant is class-optimal along *every* dimension even restricted to simple spectra satisfying \(|p_m|\le C\beta^m\) at all clocks. Strictness of the second inequality uses the strict TRACE-113 pressure saving, not an asserted numerical value of \(\beta\).

If along a subsequence for any one **fixed** \(1/2<\gamma\le1\) one has the extremal equality
\[
 \sqrt M\,\mathbb E[(1-Z_N)^\gamma]\longrightarrow
 C_\gamma(a,b)=\int_{\mathbb R}(1-e^{-ab/(\pi^2t^2)})^\gamma\,dt ,
\tag{3}
\]
then the following two nontrivial structures are forced simultaneously.
1. For a uniformly sampled true label \(j\), the number of labels in unfolded distance at most \(\epsilon\sqrt M\), divided by \(M\), tends to one in probability for **every** fixed \(\epsilon>0\). Equivalently one can choose a deterministic \(\epsilon_N\downarrow0\) slowly enough in this conclusion. Sampling the label here just averages a finite deterministic list.
2. On the coarser scale \(M\) the entire rescaled *mass measure*
\[
 \Xi_{N,x}=M^{-1}\sum_{j=1}^N\sum_{\ell\in\mathbb Z}
                   \delta_{(y_j-x+\ell N)/M}
\]
converges vaguely **in law**, for the original uniform common origin \(x\), to \(\sum_{k\in\mathbb Z}\delta_{k+S}\) with \(S\) uniform in \([0,1)\). This is not a microscopic unscaled crystal claim. Its dual diffraction statement is
\[
 \frac1{N^2}\sum_{m\in\mathbb Z}|p_m|^2\,\delta_{m/H}
       \ \longrightarrow\ \sum_{n\in\mathbb Z}\delta_n
              \quad\text{vaguely}.
\tag{4}
\]
In particular every fixed nonzero integer multiple of the near-Ehrenfest clock \(H\) carries total normalized Bragg energy converging to one in any fixed open neighborhood of radius less than \(1/2\), with no attribution to a single clock. None of (3) or actual mesoscopic crystallization is asserted for the original map; (2) is unconditional, while (3) is a testable extremal alternative. A nonvanishing improvement on its coefficient is not yet a fixed sine pin upper.

## 1. Sharp concentration cap and coefficients directly from short traces

The nonnegative Fejér kernel in unfolded coordinates is
\[
 F_H(t)=\frac{1}{H}\left|\sum_{\ell=0}^{H-1}e^{2\pi i\ell t/N}\right|^2 .
\]
Uniformly in all origins,
\[
 \left|\sum_j F_H(y_j-x)-N\right|\le 2N b_N.
\tag{5}
\]
Let \(L=M/\log M\). For all sites of distance at most \(2L\), \(F_H(t)/H=1+o(1)\), uniformly, by the sine quotient. Thus the number of actual levels in any radius-\(2L\) ball is at most \((1+o(1))M\). Choose an integer \(B=(1+o(1))M\) bounding all these counts, for example the ceiling of \(M(1+2b_N)/\inf_{|t|\le2L}F_H(t)/H\) with the denominator interpreted as \(\inf_{|t|\le2L}(F_H(t)/H)\). More generally scaled intervals of bounded length contain \(O_R(M)\) points: cover by a bounded number of radius \(M/10\) balls, where \(F_H/H\) has a positive uniform lower bound. On a ball of radius \(\epsilon M\), \(0<\epsilon<1/2\), the upper bound divided by \(M\) is at most \((1+o(1))/\min_{|s|\le\epsilon}\mathrm{sinc}^2(\pi s)\), with \(\mathrm{sinc}(u)=\sin(u)/u\).

The padded concavity bound of the companion is
\[
 \mathbb E[(1-Z_N)^\gamma]\ \ge\ \frac1B\int_{-L}^L
                    (1-e^{-BQ_N(t)})^\gamma\,dt .
\tag{6}
\]
For \(1/2<\gamma\le1\), after multiplication by \(\sqrt M\) its right side tends to \(C_\gamma\) by dominated convergence at \(t=\sqrt B\,u\) (use \(BQ_N(\sqrt B\,u)\le C/u^2\) away from zero). At \(\gamma=1/2\) use the logarithmic shell of the companion, since \(B/M\to1\). TRACE-113 gives (1) with \(H=\lfloor(\log N-2\log\log N)/\log\beta\rfloor\) by the geometric trace bound; \(C_1=2\sqrt{ab/\pi}\) gives (2).

To attain the constants without requiring divisibility let \(G=\lceil\log N/\log\beta\rceil\), \(s=\lfloor N/G\rfloor\), \(r=N-sG<G\). Use \(s\) copies of the \(G\)-clock and, if \(r>0\), one rotated \(r\)-clock. For \(m<G\), the extra trace is zero unless \(r\mid m\), in which case it is bounded by \(r\le m\le C_\beta\beta^m\); for \(m\ge G\) use \(N\le\beta^m\). The repeated group has folded uniform-turn pin \(\exp[-s Q_{T}(Tv)]\), \(T=N/G=s+O(1)\), with the same expression (1) of the capacity companion at real dimension parameter \(T>0\); the exact finite polynomial factorization is over the integer \(G\). Since \(T/s\to1\), the scaled half-order and higher-order integrals have precisely the same asymptotics by that companion's rescaling proof. Each filler label affects the *mean* of the mark by at most \(O(1/N)\) by its integrable profile. Thus the effect on \(\mathbb E[(1-Z_N)^\gamma]\) is \(O((r/N)^\gamma)\) for \(0<\gamma\le1\) by Hölder continuity and Jensen, which is negligible at our scales for \(\gamma>1/2\) and for the logarithmic endpoint. Choose the filler rotation disjoint from the other finite levels; split the repeated clocks by the same mutually distinct centered offsets of magnitude \(<e^{-N}\), avoiding any accidental filler coincidences. This preserves the trace envelope and changes the physical means negligibly by the derivative estimate of the companion. This proves sharpness for every \(N\), including on \(41^n\). It does not match the actual native short trace *values*.

## 2. Positive Jensen variance remnant forces Palm aggregation on a smaller scale

At a given \(x\) form a list of exactly \(B\) nonnegative numbers \(s_i\): the quantities \(Q_N(x-y_j)\) for participating levels \(|x-y_j|\le L\), padded with zeros. For \(\gamma=1\) the local Jensen surplus beyond \(\sum (1-e^{-Bs_i})/B\) equals
\[
 B^{-1}\sum_i e^{-Bs_i}-e^{-\sum_i s_i}
    \ \ge\ \operatorname{Var}_{i\ {\rm uniform}}
                      (1-e^{-Bs_i/2}).
\tag{7}
\]
Indeed \((B^{-1}\sum e^{-Bs_i/2})^2\ge e^{-\sum s_i}\). For \(0<\gamma<1\), the binomial series
\((1-e^{-u})^\gamma=\sum_{k\ge1}c_k(1-e^{-ku})\) has \(c_k=(-1)^{k+1}\binom\gamma k>0,\ \sum c_k=1,\ c_1=\gamma\), by the binomial theorem and monotone convergence at \(e^{-u}=1\). Thus every local Jensen surplus for \(g_\gamma\) dominates \(\gamma\) times the right side of (7). Far labels only increase the full local statistic. Set
\[
 v_N(t)=\mathbf1_{|t|\le L}(1-e^{-BQ_N(t)/2}),\quad
 R_N(d)=\frac{\int v_N(t)v_N(t+d)\,dt}{\int v_N(t)^2\,dt}
\]
on the unfolded circle; all integrals are in the unnormalized length measure. Integrating (7) gives the finite nonnegative improvement to (6),
\[
 \mathbb E[(1-Z_N)^\gamma]-\frac1B\int_{-L}^L g_\gamma(BQ_N(t))\,dt
 \ \ge\
 \frac{\gamma\|v_N\|_2^2}{B}
 \left[1-\frac1{NB}\sum_{j,k}R_N(y_j-y_k)\right]\ge0 .
\tag{8}
\]
No truncation of the complete unmarked determinant is hidden here. The correction contains a single genuine two-level correlation and costs no unknown higher moment.

Extend \(v_N(\sqrt B\,u)\) by zero outside its lifted central support. It converges in \(L^2(\mathbb R)\) to the nonzero \(v(u)=1-e^{-ab/(2\pi^2u^2)}\) by (1) and the uniform bound \(\min(1,C/u^2)\); hence \(\|v_N\|_2^2\sim\sqrt B\,\|v\|_2^2\). Its normalized correlations converge uniformly over *all* translates to the real-line correlations of \(v\), since translations are isometries and Cauchy--Schwarz controls the uniform norm of their difference. Take the short signed distance on the circle; when \(4L<N\) there is no wrap-around overlap near the ends of the lifted interval. A nonzero \(L^2(\mathbb R)\) function cannot equal a nontrivial translate of itself; its correlations vanish at infinity by compact-support approximation. Consequently \(0\le R_N\le1\), \(R_N=0\) outside radius \(2L\), and for each fixed \(\epsilon>0\) all \(\epsilon\sqrt M\le |d|\le2L\) have \(R_N(d)\le1-c_\epsilon\) eventually.

Under (3), (6)'s baseline already has its limiting value. Therefore by (8), \(\sum R_N/(NB)\to1\). Each \(j\) has at most \(B\) labels in radius \(2L\), so omitting too many inner labels or having too many in the region of strict correlation loss would produce a positive deficit. Precisely the mean fraction of ordered pairs in radius \(\epsilon\sqrt M\), normalized by \(NM\), tends to 1. The individual counts divided by \(M\) are bounded above by \(B/M\to1\), giving convergence to 1 in probability under the uniform label. A diagonal choice gives the asserted slowly decreasing radii.

## 3. Complete mesoscopic lattice and dual comb, not merely large local groups

Let \(\Pi_N=(NM)^{-1}\sum_{j,k,\ell}\delta_{(y_k-y_j+\ell N)/M}\) be the mesoscopic periodic Palm pair measure. For each fixed bounded interval it is uniformly bounded in mass by the local bound following (5), and the bound is uniform over its position (translation-boundedness). The previously forced near pairs have mass \(1+o(1)\) in a shrinking neighborhood of the zero displacement, and \(F_H/H\) tends there to one. On one period, the total integral of \(F_H(Mt)/H\) against \(\Pi_N\) is
\[
 \frac{\sum_{j,k}F_H(y_k-y_j)}{N^2}
 =1+\frac{2}{N^2}\sum_{m=1}^{H-1}(1-m/H)|p_m|^2=1+o(1),
\tag{9}
\]
since \(|p_m|\le N\) and (1) holds. The kernel is nonnegative, and \(F_H(Mt)/H\to\mathrm{sinc}^2(\pi t)\) uniformly on bounded \(t\)-intervals. Thus any limit of \(\Pi_N\) is supported on \(\mathbb Z\): all noninteger compact subintervals are paid for by a vanishing remainder in (9).

The uniformly translated local mass bounds make the stationary \(\Xi_{N,x}\) tight in the space of locally finite measures for vague convergence. For any subsequential limit \(\Xi\), stationarity and intensity exactly 1 pass by local boundedness. The bound following (5) for arbitrarily small fixed balls gives that **every** limiting atom has mass at most 1 (first apply portmanteau to rational open intervals, then shrink). The product measures on bounded windows also have bounded masses. For any compactly supported continuous two-variable test \(f\), direct common-origin integration gives
\[
 \mathbb E_x\iint f(u,v)\,d\Xi_{N,x}(u)d\Xi_{N,x}(v)
 =\int_{\mathbb R}\left(\int_{\mathbb R} f(u,u+t)\,du\right)d\Pi_N(t).
\tag{10}
\]
Pass to a further convergent subsequence of \(\Pi_N\). Equation (10), positivity and its integer support show that almost surely all differences between points of the closed support of \(\Xi\) are integers: a contrary pair has two small rational neighborhoods whose differences avoid \(\mathbb Z\), with positive product mass, contradicting (10) on a countable dense family of nonnegative tests. Thus each nonempty realization lies in one coset of \(\mathbb Z\). In each half-open unit interval its mass is at most 1, but expectation is 1 by the exact stationary intensity. Almost surely all integer unit intervals therefore have mass one; every site of the coset is present and weighs one. Its phase is uniform by translation invariance. This identifies every subsequence and also identifies the pair measure in (10) uniquely as the unit Dirac comb.

With Fourier convention \(e^{-2\pi i st}\), the Fourier transform of \(\Pi_N\), by periodization of a finite measure with period \(H\), is exactly the left side of (4), including \(m=0\) with mass one. The uniform translated interval bounds on \(\Pi_N\) upgrade its vague convergence to convergence against all Schwartz functions by tail summation. Fourier transform and Poisson summation therefore give distributional convergence to the unit comb; positivity of the transformed measures upgrades this to vague convergence (smooth majorants bound masses of compact sets, then approximate compact continuous tests). This proves (4), and the open-neighborhood assertion follows since each such interval's boundary has no mass in the limit. The pin itself still has not been evaluated asymptotically at the sine benchmark.
