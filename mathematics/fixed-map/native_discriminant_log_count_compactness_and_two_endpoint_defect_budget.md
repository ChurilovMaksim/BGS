# Finite discriminant energy forces true two-point compactness and hyperuniformity: a sharp two-endpoint defect budget even within the weak Sine₂ class

All statements concern one common uniform origin in a deterministic circular spectrum, with its original multiplicities, unfolded circumference \(N\), and exactly \(N\) points. They apply in particular to the literal zero-character pinned operator \(U_N\) at every odd \(N\). The additional bounded-discriminant hypothesis below is not known for that operator as \(N\to\infty\). This is a general log-energy principle, not an assertion of the original microscopic law, of a native form-factor upper bound, or of the canonical \(-4/3\).

Let \(D_N=N\log N-\log|\operatorname{Disc}\det(zI-U_N)|\), infinite at multiplicities, \(E_N=D_N/N\), \(C_s\) the count in an interval of unfolded length \(s\) from the common origin, \(v_N(s)=\operatorname{Var}C_s\), and \(q_N(s)=v_N(s)-\{s\}(1-\{s\})\). Use the exact positive decomposition proved in the companion sharp-discriminant-density note:
\[
 E_N=\int_0^{N/2} k_N(L)q_N(L)\,dL,\qquad k_N(L)=(\pi/N)^2\csc^2(\pi L/N),\quad q_N(L)\ge0.\tag{1}
\]

**Theorem A (unconditional finite logarithmic count control).** For \(0<s\le B<N/2\), \(K>2\), write \(g_{B,s}(y)=0\) if \(0\le y\le1\) and \(g_{B,s}(y)=\log y-(s/B)(1-1/y)\) if \(y>1\). Then
\[
 \boxed{\int_B^{N/2} k_N(L)q_N(L)\,dL\ge
 \frac{1-2/K}{s}\,\mathbb E\left[C_s^2 g_{B,s}\!\left(\frac{C_s}{KB}\right)\right]-\frac1{4B}.}             \tag{2}
\]
The count integrability bound holds even if the weak law or intensity is not known. In particular for each fixed \(s>0\), a uniform bound \(E_N\le C\) implies a uniform bound of \(\mathbb E C_s^2\log(2+C_s)\). Every weak subsequential common-origin limit is stationary, **simple, of intensity one, and has actual two-point correlation convergence** (vague convergence of the ordinary factorial measures, not merely convergence of bounded count tests). It also satisfies \(\operatorname{Var} C_L=o(L)\) as \(L\to\infty\). Thus a finite energy-density bound rules out the loss of microscopic intensity, an invisible second-moment concentration defect, and nonhyperuniform limiting number variance simultaneously. It does not force the full Sine₂ law or higher factorial moments.

**Proof of (2).** For each \(L\in[B,N/2]\), tile a length-\(L\) window by \(n=\lfloor L/s\rfloor\) complete \(s\)-windows plus a last nonnegative remainder. In its \(j\)-th complete window extract the count \(H_j=C_s^{(j)}\mathbf 1_{C_s^{(j)}>K L}\); the threshold deliberately depends on \(L\). All \(H_j\) have the same distribution by origin stationarity. Write \(\mu=\mathbb EH_j\), \(b(L)=\mathbb EH_j^2\); then \(\mu\le b(L)/(K L)\). With nonnegative remainder \(R=C_L-\sum_j H_j\), exact means imply \(\mathbb ER=L-n\mu\). Drop cross products and use Jensen:
\[
 \begin{split}
 v_N(L)&=\mathbb E C_L^2-L^2\ge n b(L)+(L-n\mu)^2-L^2\\
 &\ge n[b(L)-2L\mu]\ge (1-2/K)\lfloor L/s\rfloor b(L).
 \end{split}                                                     \tag{3}
\]
No independence, count decorrelation or high-moment hypothesis enters. Since \(q_N\ge0\), first replace \(k_N\) by \(L^{-2}\) in the tail integral and then apply (3), subtracting at most \(1/(4B)\) from the lattice variance. Use \(\lfloor L/s\rfloor\ge L/s-1\) on the nonnegative term and Tonelli. The maximal count is \(N\), so for each count value \(c\) the upper integration limit forced by \(c>K L\) is \(c/K<N/2\). If \(c>KB\),
\[
 \int_B^{c/K} (L/s-1)L^{-2}\,dL=
 s^{-1}\big[\log(c/(KB))-(s/B)(1-KB/c)\big].
\]
If not, the integral is zero. This proves (2). For \(B=s\) fixed and \(K=4\), \(g_{s,s}(c/(4s))\sim\log c\) as \(c\to\infty\); the remaining bounded counts give the uniform logarithmic second moment bound.

**Compactness and genuine pair convergence.** The periodically extended origin law on the line has mean count \(s\) for fixed \(s\) eventually. Markov bounds on compact exhaustions give tightness in the space of locally finite counting measures, including multiplicities. Translation stationarity passes under vague weak convergence; its intensity measure is locally finite by the mean bound and Fatou and therefore a constant times Lebesgue measure, with no atom at a prescribed endpoint. The uniform logarithmic second moment gives uniform integrability of both \(C_s\) and \(C_s^2\); hence the limiting intensity is exactly one and all fixed-window count variances converge. For a continuous compactly supported test \(f(x,y)\), the factorial observable
\[
 \langle f,\xi^{[2]}\rangle=\iint f(x,y)\,d\xi(x)d\xi(y)-\int f(x,x)\,d\xi(x)
\]
is continuous for vague point configurations (also at coinciding labels), by finite compact product approximation and locally bounded total masses. It is dominated in absolute value by a fixed constant times the squared count in one enclosing compact interval. Uniform integrability and weak convergence transfer its expectation, proving true pair convergence, without assuming any density of limiting pair statistics. The limit's nonnegative scale integral
\[
 I(P)=\int_0^\infty [\operatorname{Var}_P C_L-\{L\}(1-\{L\})] L^{-2}\,dL
\]
is at most \(\liminf E_N\) by (1) and Fatou. If the limiting process had any positive probability of coinciding labels, their diagonal ordered-pair measure would have positive intensity by stationarity and its local second moment would be finite. For \(L<1\) the excess is exactly \(\mathbb E_P C_L(C_L-1)\), bounded below by the diagonal pair intensity times \(L\). This makes \(I(P)=\infty\), a contradiction. Thus the limit is simple.

**True (not merely logarithmically averaged) hyperuniformity.** The following comparison has an absolute constant \(C_0\) and requires no large-\(N\) stochastic model:
\[
 \frac{v_N(L)}{L}\le C_0\int_{L/2}^L \frac{v_N(T)}{T^2}\,dT\le C_0\int_{L/2}^L k_N(T)q_N(T)\,dT+\frac{C_0}{4L},\qquad 0<L\le N/2.            \tag{4}
\]
Enlarging the absolute constant is allowed. Indeed ordinary count Parseval is
\[
 v_N(L)=2\sum_{m\ge1}|\operatorname{Tr}U_N^m|^2\,\frac{\sin^2(\pi m L/N)}{\pi^2m^2}.
\]
For every real \(x\), \(\sin^2x\le C\int_{1/2}^1\sin^2(tx)\,dt\): near zero the ratio tends to \(1/\int_{1/2}^1 t^2dt\), the compact nonzero interval has strictly positive denominator, and as \(|x|\to\infty\) the denominator is \(1/4+O(|x|^{-1})\). Apply this term by term and integrate using positivity. The right comparison then follows from \(k_N\ge T^{-2}\) and the bounded lattice variance; note \(\int_{L/2}^L (1/4)T^{-2}dT=1/(4L)\). Passing to the limiting law is legitimate at each fixed \(L\): both fixed count variances converge and are dominated uniformly for \(T\in[L/2,L]\) by the second moment in a length-\(L\) enclosing window. The integral tail of finite \(I(P)\) tends to zero, proving \(v_P(L)/L\to0\). If moreover \(E_N\to I(P)\), the integrable spatial energy densities in (1) converge in \(L^1(0,\infty)\), after extension by zero: the negative difference from the limit is dominated by that limit and tends to zero, while the total masses converge. Thus for **every** moving scale \(L_N\to\infty\), \(L_N\le N/2\), (4) gives \(v_N(L_N)/L_N\to0\). This stronger moving-scale conclusion requires saturation, not merely bounded energy.

### B. A single budget for microscopic logarithmic clusters and arbitrarily small pair gaps

For \(t\in(0,1)\) and simple finite spectra define the log-gap energy
\[
 A_N(t)=\frac2N\sum_{i\ne j,\ 0<d_{ij}<t}\left[\log(t/d_{ij})-1+d_{ij}/t\right],\qquad d_{ij}=x_j-x_i\pmod N\in(0,N).\tag{5}
\]
Here the factor two is essential: the summation sees only those directed separations below \(t\) on one side of the circle. From the exact small-window hinge identity \(q_N(L)=\frac2N\sum_{i\ne j}(L-d_{ij})_+\) for \(0<L<1\),
\(A_N(t)=\int_0^t L^{-2}q_N(L)dL\le\int_0^t k_N q_N\). In fact their difference tends to zero for fixed \(t\) when \(E_N\) is bounded, since \(k_N(L)L^2=1+O(t^2/N^2)\) uniformly there.

Let the weak law be \(P\) with \(\limsup E_N<\infty\). Set \(\Delta=\limsup E_N-I(P)\ge0\). For each fixed \(s>0\),
\[
 \boxed{\lim_{t\downarrow0,\ R\uparrow\infty}\limsup_N
 \left[A_N(t)+\frac1s\mathbb E(C_s^2\log C_s\mathbf1_{C_s>R})\right]\le\Delta.}                \tag{6}
\]
The double limit exists by nonnegative monotonicity (take \(R>1\)); separate independent limsups of the two terms need not occur on the same subsequence. In particular under exact saturation \(E_N\to I(P)\), the logarithmic count moment is itself uniformly integrable, not just the second moment, and the vanishing-gap log-energy is tight down to zero. At saturation ordinary pair measures thus have no hidden logarithmic subscale mass of the form (5). For weak Sine₂ the baseline is exactly \(I(P)=1-\gamma\).

To prove (6), split (1) into \((0,t)\), \([t,B]\), and \((B,N/2]\) for fixed \(B\ge s\), \(B>t\). The first dominates (5), the middle tends to the corresponding integral of the limit density by local pair convergence and bounded fixed-window second moments, and the last dominates (2). For fixed \(B,K,s\), uniformly for all \(c>R\to\infty\), \(g_{B,s}(c/(KB))/\log c\to1\). Its unretained part is nonnegative. Let \(R\to\infty\) first, so that the tail contribution is at least \((1-2/K)s^{-1}\) times the logarithmic second-moment tail, in the limsup inequality (any missing factor tending to one is harmless by the uniform moment bound). Then let \(B\to\infty\), \(t\downarrow0\), and \(K\to\infty\); the middle integral tends to \(I(P)\) and \(1/(4B)\to0\). This proves the claimed joint budget. It is not a classification of all infinity-scale energy defects: long-scale density waves can also carry energy.

### C. Exact sharpness inside the deterministic weak Sine₂ class

For **every** pair of prescribed finite numbers \(a,b\ge0\), there exist sequences of simple deterministic circular spectra in all odd dimensions (indeed all dimensions) whose single-origin weak laws are Sine₂ and satisfy
\[
 E_N\longrightarrow 1-\gamma+a+b,\qquad
 \lim_{t\downarrow0}\liminf_N A_N(t)=b,\qquad
 \lim_{R\uparrow\infty}\liminf_N \frac1s\mathbb E(C_s^2\log C_s\mathbf 1_{C_s>R})=a\quad(s>0).          \tag{7}
\]
The limsups agree. In particular the coefficient 1 in (6) is sharp for both contributions simultaneously, for the very same weak Sine law. Bounded discriminant energy cannot improve the logarithmic count exponent; for any \(\varepsilon>0\) there are bounded-energy weak Sine₂ spectra with \(\mathbb E C_s^2(\log(2+C_s))^{1+\varepsilon}\to\infty\) for every fixed \(s>0\). Full weak Sine convergence does not itself enforce the CUE energy constant. All comparator sequences below differ from the native matrix; their only purpose is sharpness and logical separation.

**Base and positivity events.** Use the deterministic CUE sample selection from the companion sharp floor: finite lists of origin Laplace tests are approximated with probability tending to one, and the nonnegative energy has expectation \(1+\log N-H_N\to1-\gamma\). Markov's inequality at any fixed excess tolerance gives strictly positive probability of a low energy event there, so high-probability additional events may be imposed before diagonal selection. If \(a=0\), choose the usual deterministic base with energy saturating the floor and omit the first modification. If \(a>0\), put \(r=r_N=\lfloor\sqrt{2aN/\log N}\rfloor\) for large \(N\); then \(r\to\infty\), \(r=o(N)\), and \(r^2\log r/N\to a\). Choose a fixed centered arc \(J=(-r/2,r/2)\) in the unfolded circle. With high probability the number \(h\) of CUE sites in \(J\) is \((1+o(1))r\), and the number in its central half is \((1/2+o(1))r\), by the variance bound \(O(\log(2+r))\) from the elementary projection kernel (applied also to the half interval). The barycentre \(c\) of those \(h\) sites in the real lifts of \(J\) then obeys \(|c|\le 3r/8+o(r)\), by bounding the central half of the sites by \(r/4\) and the others by \(r/2\). Hence its distance to the ends is at least \(r/10\) eventually. Also with probability tending to one,
\[
 \#\{x: \operatorname{dist}(x,0)\le 3r\}\le r\sqrt{\log r},\qquad
 \sum_{\operatorname{dist}(x,0)>3r}\operatorname{dist}(x,0)^{-2}\le r^{-1}\sqrt{\log r}.              \tag{8}
\]
This is just Markov, since the intensity-one CUE expectations are \(6r\) and \(2\int_{3r}^{N/2} x^{-2}dx\), respectively. Choose realizations satisfying these high-probability events, finite origin tests, and low energy, with a slow diagonal as above. They have weak Sine₂ law and base energy tending to \(1-\gamma\) by the sharp floor. No randomness is retained after selection.

**Large-count modification.** Replace the \(h\) points of \(J\) by \(h\) distinct equally spaced points in a diameter \(\ell=(\log r)^{-1}\) segment centered at their own barycentre \(c\). Every other point remains fixed. At most \(o(N)\) labels have moved; for a test supported in any fixed bounded window, the probability of seeing a moved label before or after is \(O_f(h/N)=o(1)\), by a simple union bound on origin arcs. Thus the weak Sine₂ law is unchanged. For internal ordered pairs, the old distances are at most \(r\), the new ones are \(\ell|i-j|/(h-1)\), and chord/distance ratios are bounded by absolute constants (as \(r/N\to0\)). Their total increase in \(D_N\) is at most
\[
 \sum_{i\ne j}\log\left(\frac{C r (h-1)}{\ell|i-j|}\right)
 \le h(h-1)\log(r/\ell)+O(h^2),                         \tag{9}
\]
using \(\sum_{k=1}^{h-1}\log(h/k)=O(h)\) by integral comparison. For an outside point within circular distance \(3r\) of zero, old distances are at most \(4r\), all new distances at least \(r/11\), so the increase for each internal label is bounded above by an absolute constant. There are at most \(r\sqrt{\log r}\) such exterior points. For a farther exterior point \(y\), Taylor-expand the old and new log chord as a function of the inner location about \(c\): their first-order sums cancel **exactly**, because both inner sets have the same cardinality and barycentre. The second derivative of the log chord on all locations in \(J\) is bounded in absolute value by \(C\operatorname{dist}(y,0)^{-2}\) (including across the antipode, where the chord is smooth and positive). Consequently the total absolute change at that exterior point is at most \(C h r^2 \operatorname{dist}(y,0)^{-2}\). The far and near estimates (8), counting both directed orders, yield an upper bound \(O(r^2\sqrt{\log r})=o(N)\) on the mixed increase. From (9), \(\limsup E_N\le1-\gamma+a\).

For every fixed \(s>0\), the full compressed cluster lies in the length-\(s\) window for a set of origin starts of measure \((s-\ell)/N\) eventually. On those starts \(C_s\ge h\) and \(h^2\log h/N\to a\). For every fixed cutoff \(R\),
\[
 \liminf_N s^{-1}\mathbb E(C_s^2\log C_s\mathbf1_{C_s>R})\ge a.              \tag{10}
\]
Applying (6) to every subsequence (in particular one attaining the lower energy liminf), the upper energy bound and (10) force exact energy limit \(1-\gamma+a\) and exactly the claimed count defect, with zero vanishing-gap defect in the iterated limit. Replacing the logarithm by power \(1+\varepsilon\) in (10) makes the lower bound divergent for \(a>0\), proving optimality of the logarithmic exponent even with weak Sine₂. The original CUE sampling method is only a way to select deterministic base spectra; the final sequence is not asserted Haar-distributed.

**Independent small-gap modification.** If \(b=0\) nothing further is needed. Otherwise the intermediate deterministic spectra have weak Sine₂ and intensity one. There is a bounded local pattern of positive Sine₂ probability consisting of two consecutive points within some finite interval \((-T,T)\), separated by at least \(\delta>0\) and with free flanks of length at least \(\delta\). One does not need a Janossy bound: the stationary simple process has positive probability of two points in some bounded interval (indeed its mean can be taken larger than one); select two consecutive points and use local finiteness/simplicity, then cover this event by countably many rational subintervals each carrying one point, separated by a rational empty guard neighborhood around the pair. One such event has positive probability. Its boundary is null since all specified interval boundaries are deterministic. For all sufficiently large finite spectra the event therefore holds for a positive fraction \(p>0\) of origins. Exclude the \(O(T+s)/N\) fraction whose bounded pattern meets the compressed segment (when present). Averaging the weight \(\sum_x (1+\operatorname{dist}(x,X)^2)^{-1}\) over origins is bounded by an absolute constant, by exact intensity one. Markov permits an origin with the desired pattern outside the large cluster and with the weight at most a constant depending on \(p\). Move just the two selected consecutive points symmetrically toward their own midpoint so that their new gap is \(e^{-bN/2}\) in unfolded units. The finite spectrum remains simple. No exterior point was between them; the guards ensure the exterior points nearby stay at least \(\delta\) from them. At each far exterior point, Taylor expansion about the midpoint cancels both first-order terms and leaves absolute error bounded by a constant depending on \(T,\delta\) times \((1+\operatorname{dist}(x,X)^2)^{-1}\); the nearby points obey the same bound after increasing that constant, by the guards and bounded distances. The mixed increase is consequently \(O_{T,\delta,p}(1)\). The internal pair contributes twice the log old/new chord ratio, namely \(bN+O_{T,\delta}(1)\). Thus exactly \(b\) is added to the limiting energy density. The weak law is unaffected and (10) still holds, since the compressed cluster has not moved. For any fixed \(t>0\) the single new directed small gap gives \(\liminf A_N(t)\ge b\) by (5); (6) now forces both iterated lower bounds to be exact and the upper bounds to agree. This proves (7).

**Attribution and boundary of the result.** The known renormalized-energy constant for Sine₂ is Borodin–Serfaty, *Renormalized energy concentration in random matrices*, arXiv:1201.2853, Proposition 3.2 and equation (3.26); the companion note independently evaluated it by finite CUE expectation. The deep log-gas energy compactness and variational theory of Sandier–Serfaty and Leblé–Serfaty (arXiv:1502.02970) provides broader context; no theorem from their electric-field formulation or uniqueness/LDP theory is invoked here. The proofs above are finite pair-count algebra plus positive scale integration, requiring no Gibbs ensemble for the original spectrum. There is no claim of priority for general energy compactness. The specific conclusions are the exact adaptive finite tail inequality, the common budget for the two endpoint defects, and sharp deterministic weak-Sine realizations. A native uniform energy bound or a native violation of it still needs separate analysis; neither small finite native discriminants nor the constructed comparator spectra settle the fixed microscopic BGS limit.
