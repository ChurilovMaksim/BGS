# Pressure law for unsupported dates at the quantum radius and almost-full assignments

12 December 2026. Independent proof for review, companion to the rare-center theorem. **No signed estimate.** This result concerns the true rooted absolute-product distribution at the literal coupling, not a random-phase model. It distinguishes lack of any close neighbor from a deficit in a bijection. The exponentially many small discrepancies that may survive a partial assignment cannot be deleted from a signed sum on this basis.

## 1. Statement

Use the notation of the rare-center theorem: \(p(t)=P_F(-t\phi)\), \(\chi_t=-p'(t)\), \(h_t=p(t)+t\chi_t\), \(P=p(1/2)\). The two roots below are \(x,y\), independently distributed with the actual half-weight law \(w\). For \(\delta=m^{-1/2+o(1)}\), let \(U_\delta(x;y)\) be the number of dates of \(x\) with **no** target date within \(\delta\), and \(J_\delta\) the minimum number of dates left unmatched on each side by a partial injective matching within \(\delta\), ignoring all chronology. Always \(U_\delta(x;y),U_\delta(y;x)\le J_\delta\).

Let \(t_*\) solve \(\chi_{t_*}=2P\), and \(t_0\) solve \(p(t_0)=P/2\), in \((1/2,1)\). Define
\[
 d_L=1-t_*-\frac{p(t_*)}{2P},\qquad d_U=\frac34-t_0.
 \tag{1}
\]
The subscripts refer to lower and upper **deficit-size** bounds; \(d_L\ge d_U\). Then for every fixed \(\epsilon>0\), with probability \(1-O_\epsilon(m^{-c_\epsilon})\) for some \(c_\epsilon>0\),
\[
 m^{1-d_L-\epsilon}
 \le \min\{U_\delta(x;y),U_\delta(y;x)\}
 \le \max\{U_\delta(x;y),U_\delta(y;x)\}
 \le m^{1-d_L+\epsilon},
 \qquad
 \max\{U_\delta(x;y),U_\delta(y;x)\}\le J_\delta\le m^{1-d_U+\epsilon}.
 \tag{2}
\]
This gives a single limiting exponent for the two unsupported counts, and a narrow **interval** for the optimal partial matching deficit. In particular with probability tending to one there is no complete assignment whatsoever at that radius, yet a one-to-one partial matching covers \(m-o(m)\) dates. These are simultaneous asymptotic statements at fixed nonzero literal coupling and permit restriction to distinct primitive orbits **after** the proof.

## 2. Calibration

Write \(H=\log(3+2\sqrt2)\), \(V=62\,677\,248\,488\pi^2/32\,000\,000\), \(\tau=10^{-80}\). Uniformly for \(1/2\le t\le1\) the rare-center disk calculation gives
\[
 p(t)=(1-t)H+(t^2-t)V\tau^2/2+R(t),\quad
 |R|\le E,\ |R'|\le4E,\ |R''|\le32E,\quad
 E=.06\,10^{-183}/(1-10^{-61}).
\]
Cauchy in \(t\) uses radius \(1/4\). Thus \(p\) decreases strictly and \(p''>0\) on this interval. In particular \(\chi_1<2P<\chi_{1/2}\) and \(p(3/4)<P/2\), proving existence and uniqueness in (1). The strictly concave \(d(t)=1-t-p(t)/(2P)\) has its maximum at \(t_*\), and \(d(t_0)=d_U\). Then
\[
 342.65\,10^{-160}<d_U<342.86\,10^{-160},\qquad
 0\le d_L-d_U<2\cdot10^{-212}.
 \tag{3}
\]
Indeed \(d_U=(P/2-p(3/4))/\chi_v\) for some \(v\in(t_0,3/4)\). The numerator differs from \(V\tau^2/32\) by at most \(3E/2\), \(1.762<\chi_v<1.763\), and \(19331.20<V<19331.33\) follows from \(3.14159<\pi<3.14160\). Further \(|t_*-3/4|\le6E/(V\tau^2-32E)\) since \(p'(3/4)+2P\) vanishes through order two. Taylor's inequality at \(t_*\) bounds the gap by
\[
  \frac{V\tau^2+32E}{4P}
  \left(\frac{6E}{V\tau^2-32E}+d_U\right)^2,
\]
giving (3) as \(2P>1.762\). No equality of the two deficit exponents follows from this numerical proximity.

## 3. Tilted rare centers: the lower bound

Let \(t>t_*\) be sufficiently close, so \(\chi_t<2P\). Repeat the proof in §§3–4 of the rare-center theorem with \(n=\lfloor(1-u)(\log m)/(2\chi_t)\rfloor\), and a good word now typical under the stationary symbolic measure at \(-t\phi\), with both length-\(n\) averages within \(\nu\) of \(\chi_t\) for every extension. The ratio of the half-potential Gibbs mass to the tilted mass on this word is bounded below by
\[
 c\exp\!\left[(t-1/2)S_{2n}\phi(F^{-n}z)-2n(P-p(t))\right]
 \ \ge\ c\exp[-2n(P-p(t)+(1/2-t)\chi_t+(t-1/2)\nu)] .
\]
Consequently the source hit exponent at \(u=\nu=0\) is
\[
 a(t)=\frac{P-p(t)+(1/2-t)\chi_t}{\chi_t},
 \quad a(t)\longrightarrow d_L\quad(t\downarrow t_*).
\]
The one-target-date exponent at zero losses is \((P+\chi_t/2)/\chi_t>1\), by the same first-exit proof, which uses only the two half sums. First take \(t\) sufficiently close to \(t_*\), then \(u\) small, then \(\nu\) small so that the source exponent is below \(d_L+\epsilon/3<1\), target exponent stays above 1 and \((1-u)(\chi_t+\nu)<\chi_t\). The cyclic separated observations and conditional Markov step now give the lower in (2). The excess in the target exponent can depend on \(\epsilon\).

## 4. Balanced stopping cylinders of controlled geometric diameter

In a genuine, sufficiently fine two-sided mixing Markov code for \(F\), let \(R=\log(C/\delta)=\frac12\log m+o(\log m)\), with \(C\) a fixed sufficiently large constant. In the future use the **first** prefix on \([0,s-1]\) such that the infimum of \(S_s^+\phi\) over all extensions is at least \(R\); in the past use independently the first suffix on \([-r,-1]\) whose infimum of \(S_r^-\phi\) is at least \(R\). Each first crossing is well-defined by positivity. Both sums lie in \([R,R+C_1]\) for every extension: their immediately preceding prefix/suffix has infimum below \(R\), bounded distortion costs \(O(1)\), and a final term costs at most \(\sup\phi\). The simultaneous labels \(A\), the nonempty admissible concatenations of these two stopping words, are a finite disjoint partition of the code. Their lengths \(\ell_A=r+s\) are \(O(\log m)\). Membership is determined by one common length \(O(\log m)\) padded interval, and for each fixed real tilt \(t\) their symbolic probabilities obey
\[
 \nu_t[A]\asymp_t e^{-2tR-\ell_A p(t)} .
 \tag{4}
\]
All comparison constants are uniform in the label, length and dimension.

The projection of a single \(A\) at its central date has diameter at most \(C_2 e^{-R}\le\delta\). Here is a proof retaining the actual expansion rate. On \([-r,s-1]\) the difference between any two extensions stays within the small partition diameter. Use the small lifts \(v_i\) and average derivative matrices \(D_i\) of [physical cone estimates](physical_native_two_encounter_gibbs_bound.md) §1. The cone estimate (5) there gives \(\sum_{-r}^{s-1}|v_i|\le C\) and smoothness gives \(\|D_i-DF(z_i)\|\le C|v_i|\), where \(z_i\) follows the first extension. Suppose the nonzero difference at the central date lies in the unstable cone. On \(0\le i<s-1\) write its slope in the basis \((\mathrm{stable},\mathrm{unstable})\) as \((a_i,1)\), \(|a_i|\le1\), and the actual unstable line at \(z_i\) as \((a_i^u,1)\). The projective action of each average derivative has derivative bounded by \(2/25\) on this cone: the numerator is \(|\det D_i|\le2\) by proximity to the diagonal matrix and the squared denominator is at least \(5^2\). Its difference from the projective action of \(DF(z_i)\) is \(O(|v_i|)\). Thus
\[
 |a_{i+1}-a_{i+1}^u|\le(2/25)|a_i-a_i^u|+C|v_i|,\qquad
 \sum_{i=0}^{s-1}|a_i-a_i^u|=O(1).
\]
The logarithm of the expansion on unit cone vectors is uniformly Lipschitz in matrix and slope. Summing shows \(\log(|v_{s-1}|/|v_0|)=S_{s-1}^+\phi(z)+O(1)\), hence \(|v_0|\le C_2 e^{-R}\) by allowing the missing last term. In the stable cone apply the identical argument to the averaged derivative of \(F^{-1}\) and the true stable line backwards over \(r\) steps. Its unstable logarithm for the inverse sums to \(S_r^-\phi(z)+O(1)\) by area preservation and the bounded endpoint ratio of the stable/unstable parallelogram areas, as in (4) of that note. Coincident extensions need no estimate. This proves the diameter bound; simply using the crude uniform expansion 5 instead would lose the tiny critical pressure gap.

## 5. Upper bounds: support and injective matching are different

Let \(p_A=\nu_{1/2}[A]\). At a deterministic date, the event of symbolic label \(A\) under \(w\) on non-boundary roots has probability at most \(C p_A\), by the cyclic comparison with one padded observation. Across any \(K\asymp m/\log m\) dates separated by a sufficiently large multiple of \(\log m\) around the circle, the probability of avoiding \(A\) is at most \(C(1-p_A)^K\) on those roots. In both assertions sum over all allowed longer atom tuples and use the relative product upper bound. Boundary probability \(O(e^{-cm})\) can be counted once per root. If the second orbit visits \(A\), every occurrence of \(A\) on the first orbit has a neighbor by §4, whether or not different occurrences share that neighbor. Independence gives
\[
 \mathbb E U_\delta(x;y)
 \le C\sum_A mp_A\exp(-c mp_A/\log m)+O(me^{-cm}).
\]
For \(q=p(t_*)/P\in(0,1)\), use \(v e^{-cv/\log m}\le C_q(\log m)^{1-q}v^q\). By (4), \(p_A^q\le C e^{(2t_*-q)R}\nu_{t_*}[A]\) because \(p(t_*)=qP\) cancels the variable length **exactly**. Summation gives
\[
 \mathbb E U_\delta\le C(\log m)^{1-q}m^q e^{(2t_*-q)R}+O(me^{-cm})
                    =m^{1-d_L+o(1)}
\]
as an upper bound. Markov's inequality yields the unsupported upper in (2).

To bound \(J_\delta\), split the \(m\) dates into \(O(\log m)\) classes, each padded interval separated from the others in the same class by gaps of at least \(A_0\log m\) cyclically (split first into at most three arcs of length at most \(m/2\), then take residue classes of a sufficiently large logarithmic step). Write \(X_A\) for the number of occurrences on the first root. Within one class of size \(k\), on non-boundary roots the expectation of the **nonnegative** statistic \(|X_{A,{\rm class}}-k p_A|\) is at most \(C\) times the expectation of \(|{\rm Bin}(k,p_A)-kp_A|\), by the full atomwise comparison. The latter is at most \(\sqrt{k p_A}\). This does **not** subtract two large raw moments using a constant-factor bound. Summing by Cauchy over the classes gives
\[
 \mathbb E\big[1_{\rm nonboundary}|X_A-mp_A|\big]\le C\sqrt{m\log m}\,\sqrt{p_A}.
\]
Match all occurrences of identical labels up to their common multiplicity. On two non-boundary orbits the unmatched count is at most half the sum of absolute empirical count differences, and on the exceptional boundary event it is at most \(m\). By (4) with \(p(t_0)=P/2\) one gets
\[
 \mathbb E J_\delta
 \le C\sqrt{m\log m}\sum_A \sqrt{p_A}+O(me^{-cm})
 \le C\sqrt{m\log m}\ e^{(2t_0-1/2)R}+O(me^{-cm})
 =m^{1-d_U+o(1)}
\]
as an upper bound. A final Markov inequality gives (2). No independence of observations on adjacent dates is required.

## 6. A separate nonexistence extension

Let \(\chi_{\min}=\inf_\rho\int\phi\,d\rho\) over invariant probabilities, \(D_+=1+2P/\chi_{\min}\). For any \(\alpha>1/D_+\) and \(\delta_m=m^{-\alpha+o(1)}\), a complete assignment fails with probability tending to one. Indeed \(\chi_t\to\chi_{\min}\) as \(t\to+\infty\), since the variational principle gives \(0\le\chi_t-\chi_{\min}\le H/t\). Choose a finite \(t>1\) such that \(\alpha_t=\chi_t/(\chi_t+2P)<\alpha\). Its entropy \(h_t>0\): the fixed mixing finite-state code has a branching state, and for the normalized future Gibbs transfer all allowed predecessor probabilities at that state are uniformly bounded below by continuity and positivity on compact allowed tails; that state has positive measure. The conditional entropy of the preceding symbol given its full future is positive. The code is an almost-everywhere isomorphism as before. Equivalently, two different admissible future continuations after any given prefix have conditional probabilities bounded below by the Gibbs distortion estimate for bounded-length extensions, giving exponential decay of cylinder weights and positive entropy.

At scale exponent \(\alpha_t\) the tilted source-hit exponent is
\[
 \frac{2\alpha_t}{\chi_t}(P-p(t)+(1/2-t)\chi_t)
 =1-\frac{h_t}{P+\chi_t/2}<1.
\]
At a fixed \(\beta\) slightly larger than \(\alpha_t\) but smaller than \(\alpha\), this source exponent remains below 1 and the one-target-date exponent \(2\beta(P+\chi_t/2)/\chi_t\) is strictly above 1. Repeat §3 with \(n=\lfloor(1-u)\beta\log m/\chi_t\rfloor\), then use monotonicity in the radius. No equality-case threshold statement is made. This extension does not determine the sharp partial-assignment deficit at such radii.
