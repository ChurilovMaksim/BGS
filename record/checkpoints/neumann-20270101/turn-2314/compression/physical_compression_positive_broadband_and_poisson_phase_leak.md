# The true one-port broadband budget, strict Abel headroom, and an explicit mixing Poisson two-phase obstruction

**Companion** to compression-only criterion 4a31cb40b0ce12593fc69275f716146781dc6960f42e3999f3a5cc86f156ec65. Here \(G_N(a)={\cal O}_{N,a}-{\cal E}_{C,N}(a)\) is precisely the nonnegative genuine uniform single-phase correction in (6) there, not the energy of the closed native matrix alone. The following unconditional finite identities include every native dimension, port and physical strength. They do not presuppose full BGS or create phase-blind self-averaging.

## 1. Complete positive return measure and fixed-strength low-calendar deletion

With \(b_{k,m}=[z^m]S^k\), \(d=\deg S\le N\), denote \(c_m=\mathbb E_q|\operatorname{Tr}U_q^m|^2-|\operatorname{Tr}C^m|^2\). The exact phase-polynomial identity gives
\[
 c_m=m^2\sum_{k\ge1}{|b_{k,m}|^2\over k^2},\qquad
 \nu_N={1\over\zeta(2)}\sum_{m\ge1}{c_m\over m^2}\delta_{m/N}
       ={1\over\zeta(2)}\sum_{k\ge1}{1\over k^2}\sum_m|b_{k,m}|^2\delta_{m/N}.
                                                                    \tag{1}
\]
Every inner \(S^k\) has unit boundary modulus, zero at the origin and positive degree \(kd\). Parseval and winding give \(\sum_m |b_{k,m}|^2=1,\ \sum_m m |b_{k,m}|^2=kd\). The latter is the elementary inner/Kac return sum, not a new return principle. In particular \(\nu_N\) is a probability, the exact excess of log-weighted phase power is \(\sum c_m/m^2=\zeta(2)=\pi^2/6\), and
\[
 G_N(a)=\zeta(2)\int x^2e^{-2ax}d\nu_N(x),\qquad
 \int_0^\infty a G_N(a)\,da=\pi^2/24 .                              \tag{2}
\]
The components are powers of the SAME coherent first-return function, not independent sums of \(k\) return times. Nevertheless Markov and \(d/N\le1\) give \(\nu_N((T,\infty))\le\zeta(2)^{-1}\sum_{k\ge1} k^{-2}\min(1,k/T)=O((1+\log T)/T)\) uniformly for \(T\ge1\). There may be mass collapsing to zero; (2) over the whole half-line may not be passed to a \(\nu_N\) weak limit with such loss of positive frequencies. With \(r=e^{-a/N}\), the exact positive disk identity is
\[
 G_N(a)={1\over4}\partial_a^2
  \int_{\mathbb T}{\rm Li}_2\big(|S(re^{i\theta})|^2\big){d\theta\over2\pi}.
\]
Indeed expand the dilogarithm into \(\sum |S|^{2k}/k^2\) and use (1). The open trace energy likewise equals one quarter the second \(a\)-derivative of \(\int|\log d_0(re^{i\theta})|^2d\theta/(2\pi)\), \(d_0(z)=\det(I-zC)\) with analytic log zero at zero. Fixed finite interior radii justify termwise derivatives.

Writing \(X=S(e^{i(\theta+t/N)})\overline{S(e^{i\theta})}\), we have the exact real characteristic-function bound
\[
 \Re\widehat\nu_N(t)={\mathbb E_\theta\Re {\rm Li}_2(X)\over\zeta(2)}
 \ge-\tfrac12\quad (t\in\mathbb R).
\]
Here \(\sum_{k\ge1}\cos(k\theta)/k^2=(\theta-\pi)^2/4-\pi^2/12\) on \(0\le\theta\le2\pi\), e.g. by two integrations by parts for the Fourier coefficients of the periodic square. At \(t=\pi/c\) this implies
\[
 \nu_N([c(1-\epsilon),c(1+\epsilon)])\le{3\over2(1+\cos(\pi\epsilon))}
 \quad(c>0,\ 0\le\epsilon<1/3).
\]
The same conclusion holds for any weak limit (use the continuous characteristic function inequality directly). Thus no positive frequency can carry more than \(3/4\) of the physical response probability even in a limit. This concerns the newly isolated positive phase correction, not the original signed unmarked measure.

**Actual frozen native low clocks.** At literal \(\tau=10^{-80}\), \(N=41^n\), TRACE651 as used in native_flat_clark_first_return_survival.md (12) supplies \(L=\lfloor c\log N\rfloor\) and \(|N^{-1}\operatorname{Tr}U^m|\le C N^{-\gamma}\), \(1\le m\le L\). Conditional on this deterministic input the second moment of \(v^*U^mv-N^{-1}\operatorname{Tr}U^m\) is \(\le(N+1)^{-1}\) for Haar by the Dirichlet covariance, with \(O_A(N^{-A})\) error for the genuine native fixed-design port, uniformly in \(m\). A union and Chebyshev bound \(O(L N^{2\gamma'-1})\) is summable on this tower for any fixed \(0<\gamma'<\min(\gamma,1/2)\). Hence even with ONE frozen true pulse, all \(q_m=v^*U^mv\), \(1\le m\le L\), are \(O(N^{-\gamma'})\) almost surely for all sufficiently large \(n\). In the truncated convolution algebra up to degree \(L\), \(S=1-g^{-1}\), \(g=1+\sum q_m z^m\), gives \(\|S\|_1\le b_N=O(LN^{-\gamma'})=o(1)\) by a geometric series and \(\|S\|_2=O(\sqrt L N^{-\gamma'})\) by Young applied to \((g-1)g^{-1}\). For every \(k\ge1\), \(\|S^k\|_{2,\le L}\le b_N^{k-1}O(\sqrt L N^{-\gamma'})\). Consequently
\[
       \nu_N([0,L/N])=O(L N^{-2\gamma'})\quad\text{almost surely}.    \tag{3}
\]
This removes the actual complete positive power response in that band, not all \(m=o(N)\). First-return weight at positive *sublinear* \(m\gg\log N\) remains uncontrolled. In particular (3) does not exclude a limiting atom at zero.

## 2. Strict universal positive headroom at the physical CUE Abel threshold

Schwarz–Pick and Jensen give \(G_N(a)\le r^2[1-\int |S|^2]/[N^2(1-r^2)^2]\), and
\[
 \int|S|^2\ge g_N(r)^2,\quad
 g_N(r)=r^d\prod_{r<|\eta|<1}(|\eta|/r)\ \ge r^N .
\]
This follows from (2) of the parent and \(\mathbb E\log|re^{it}-\bar\eta|=\log\max(r,|\eta|)\); boundary dark labels are already removed. Thus the channel alone costs no more than \(r^2(1-r^{2N})/[N^2(1-r^2)^2]\to C_*(a)\). Its slack splits into nonnegative radial \(g_N^2-r^{2N}\), angular \(\int|S|^2-g_N^2\), and pointwise Schwarz–Pick defects, with the appropriate common prefactor on the first two. The open trace term must still be paid.

The coherence of the powers gives a **strictly positive dimension-free headroom**:
\[
                  G_N(a)\le {15\over16 e^2a^2}\zeta(2)
                           < {0.209\over a^2}\qquad(a>0).            \tag{4}
\]
It does not assume any distribution of open resonance widths. The scalar estimate
\[
 1-y^2e^{2-2y}\ \ge\ {1\over16}|1+e^{i\pi y}|^2\quad(y\ge0)         \tag{5}
\]
has the following elementary proof. Write \(x=y-1,\ g=(1+x)e^{-x}\). For \(-1\le x\le-1/2\), \(1-g^2\ge1-e/4>1/4\); for \(-1/2\le x\le0\), \(1-g\ge x^2/2\) by integrating \(-s e^{-s}\) and \(g\ge e^{1/2}/2>1/2\), so \(1-g^2\ge3x^2/4>\pi^2 x^2/16\) except at \(x=0\) where equality is harmless. For \(0\le x\le1\), \((1+x)e^{-2x}\ge1-x\), since \(\log[(1+x)/(1-x)]\ge2x\) on \(0\le x<1\). Hence \(1-g^2=\int_0^x 2s(1+s)e^{-2s}ds\ge x^2(1-2x/3)\). On \([0,1/2]\) this is \(\ge2x^2/3\ge\pi^2 x^2/16\). On \([1/2,7/10]\) it is at least \(x^2/2\ge(1/4)\sin^2(\pi x/2)\), since \(\sin(\pi x/2)/x\) decreases and equals \(\sqrt 2\) at \(1/2\). On \([7/10,1]\) the lower bound is increasing and already exceeds \(1/4\) at \(7/10\). For \(x\ge1\), \(1-g^2\ge1-4/e^2>1/4\). These cover (5), using \(4\sin^2(\pi x/2)=|1+e^{i\pi y}|^2\).

Now apply (5) with \(y=am/N\) and use (1). For \(X\) at delay \(t=\pi a\), Parseval gives
\[
 \sum_k k^{-2}\sum_m |b_{k,m}|^2 |1+e^{i\pi am/N}|^2
 =\mathbb E_\theta\sum_{k\ge1}{|1+X^k|^2\over k^2}\ge\zeta(2)
\]
by the same elementary cosine series. Thus the naive extremum \(y^2e^{-2y}\le e^{-2}\), multiplied by \(\zeta(2)\), loses at least the fraction \(1/16\). This proves (4). In particular whenever the BLIND output is ergodic along a subsequence, for fixed \(a\) the liminf of the actual open trace energy is at least \(C_*(a)-15\zeta(2)/(16e^2a^2)\); at \(a=2\) this exceeds \(0.0091\). This follows from the parent’s Abel lower alternative without assuming squared UI. If the limiting density is below one, the open energy must instead diverge since (4) is uniform. The positive open floor is conditional on ergodicity; the strictly bounded channel (4) is unconditional, in particular on all literal physical levels. There is NO universal upper bound on the SUM resembling (8); bulk dark clusters are adverse examples.

## 3. A genuinely mixing input leaks *any pair* of distinct phases at complete ratio order two

Consider stationary unit-intensity Poisson input on the line. It and each singly reflected output are translation mixing (the independently exponentially marked Poisson input is mixing; the level-set output is its equivariant factor). Nevertheless every two distinct interior cot levels have **distinct unweighted outgoing laws**, visible already in the bounded complex order-two ratio probes near positive alignments, not just at an unspecified high-order or Bragg observable. The output of a mixture of those two phases is not ergodic. This is a comparator, not a statement that the native spectrum is Poisson.

For input \(P\), write \(H=J E Q\) in the maintained two-law weak Jacobi identity (3) of the parent, with two numerator and two denominator probes. Let \(B=\partial_{u_1}+\partial_{u_2}=-(\partial_{v_1}+\partial_{v_2})\) on stationary expectations, \(U=\partial_{u_1}\partial_{u_2}\), \(V=\partial_{v_1}\partial_{v_2}\). Then \(D_u(c)=c^2+cB+U,\ D_v(c)=c^2+cB+V\). If the two outgoing \(H\)'s were identical on the bounded real-centroid-zero probe neighborhood, commute the two constant-coefficient differential operators to eliminate this common outgoing law exactly:
\[
    0=(c_2-c_1)(c_1+c_2+B)(U-V)H .                                  \tag{6}
\]
This uses only distributional tangential derivatives; neither outgoing global moments nor analytic continuation are assumed. It is an input-only necessary condition at two phases, not the conclusion \(P=\mathrm{Sine}_2\) for all laws satisfying (6).

Put \(t=(u_1+u_2-v_1-v_2)/2,\ a=(u_1-u_2)/2,\ b=(v_1-v_2)/2\), with \(v_1\) upper and \(v_2\) lower. The Poisson generating functional at the slice gives
\[
 H=J e^E,\quad
 J={4ab\over ((t+a)^2-b^2)((t-a)^2-b^2)},\qquad
 E=i\pi\left[b+{t^2-a^2\over b}\right].
\]
Indeed factor the ratio over points in a symmetric interval \([-R,R]\), where the expectation is the exponential of the integral of the single-point ratio minus one. Its partial fractions at \(v_1,v_2\) have coefficients \(((b-t)^2-a^2)/(2b)\) and \(-((b+t)^2-a^2)/(2b)\). Symmetric integrals of \(1/(x-v_1)\) and \(1/(x-v_2)\) are \(+i\pi,-i\pi\). On small safe neighborhoods the products have modulus at most one by the single-particle estimate, and converge by Poisson centered \(L^2\) reciprocal tails and the absolutely integrable remainder (or a.s. symmetric PV), so dominated convergence proves the displayed formula without transverse UI. At \(a=i,\ b=2i,\ t=i/8\) the modulus of each single-particle ratio is strictly below one at EVERY real \(x\): both numerator absolute heights are at most \(9/8<2\), denominator heights are both 2 at the same real center. The real-centroid-zero derivatives on a small neighborhood therefore apply there.

Direct rational differentiation gives the particularly simple current
\[
 (U-V)H=(\partial_b^2-\partial_a^2)H/4=-{a\pi^2\over b^3}e^E .
\]
Since \(B=\partial_t\), the nonzero factor of (6), at that one completely explicit interior probe and \(s=c_1+c_2\), equals
\[
        {\pi^2\over8}\exp(-193\pi/128)\big(s+i\pi/8\big)\ne0
           \qquad(s\in\mathbb R).
\]
Contradiction for every pair \(c_1\ne c_2\), including opposite levels. Equivalently a suitable smooth compact test of the distributional identity supported near this tuple detects the gap in bounded outgoing ratios (the display is a derivative witness, NOT the numerical total-variation gap for one unintegrated observable). The absence of Bragg order or even mixing of every fixed-phase law cannot replace mixed-phase ergodicity. The unknown general two-phase assertion remains open: (6) alone locally permits \((U-V)H\propto e^{-(c_1+c_2)t}\). Bandlimited finite modes without uniform transverse growth bounds do not rule out such weak limits. No conclusion that the native required inequalities or full pair law are proved.

**References.** In addition to the parent sources for exact rank-one Jacobi and the single-Abel threshold, the usual Kac/first-return Hardy energy at native logarithmic clocks is already recorded in TRACE1599, native_flat_clark_first_return_survival.md (1)–(3),(12). We do not claim new priority for the elementary cosine series, Schur/Blaschke winding or the Poisson generating functional. For distinction, Aizenman–Warzel arXiv:1312.7769v2 §5.3 Theorem 5.6 relates a real additive Herglotz-shift cocycle to tightness; no implication from their one-point Cauchy law to full marked phase independence or to our discrete two-phase obstruction is used.
