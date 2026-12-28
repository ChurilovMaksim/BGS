# A Gaussian threshold for optimal one-copy prediction from the physical tent packets

**BGS-TRACE-422 (scoped).**

**Observable and experiment.** All clocks in the statement are nonnegative integers. The native kick and correction conventions are in the [odd-trace normalization note](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), especially §5.2. Draw a genuine continuous physical phase point \(x\) by invariant area \(dx\) (total mass one). Prepare the original unsqueezed \(N\)-dimensional tent state \(P_{q_N(x)}=|v_{q_N(x)}\rangle\langle v_{q_N(x)}|\), where \(q_N\) rounds to the nearest point of the native \(N\times N\) torus grid. Given **one** copy, but not \(x\), predict \(Y_j=f(F_\tau^j x)\) by any measurement and classical postprocessing. \(F=F_\tau,\ \tau=10^{-80}\) is the original nonlinear area-preserving map. In particular \(f=p\circ\chi\) can be the genuine smooth two-plateau detector of [the endpoint horseshoe](physical_edge_clock_capacity.md), composed with the actual only-Hölder principal endpoint phase \(\chi=e^{i\Phi_\tau}\); its area variance is strictly positive by the two open plateaus. This is a prediction problem for a continuous classical input label encoded in the real quantum preparation. It is **not** evolution of a continuous label through a quantum measurement, Egorov at every such clock, tracking a discrete grid trajectory at late times, or Floquet eigenangle statistics.

Let \(\phi(x)=\log\|DF_x|_{E_x^u}\|\), measured in any smooth metric, \(h=\int\phi\,dx>0\), and \(\sigma^2=\lim_m m^{-1}\int(S_m\phi-mh)^2 dx>0\). Metric gauges change \(\phi\) by a bounded coboundary. Use natural logarithms and
\[
 b_N=\tfrac12\log N,\qquad j_0=b_N/h,\qquad
 w_N=(\sigma/h)\sqrt{j_0}.
\]
For a bounded continuous real \(f\), put \(\mu=\int fdx,\ V_f=\int(f-\mu)^2dx\). Write \(R_{N,j}(f)\) for the infimum of area-averaged squared prediction error over all estimators. Independent ancillas, feedback, and any fixed evolution before decoding only change the POVM. Then along odd \(N\to\infty\),
\[
 \boxed{\quad j=\lfloor j_0+t w_N\rfloor,\quad
      R_{N,j}(f)\longrightarrow V_f\,\mathcal N(t),\quad t\in\mathbb R,\quad}       \tag{1}
\]
where \(\mathcal N\) is the standard normal distribution function. In particular at the middle clock the limit is \(V_f/2\). If \(\limsup j/j_0<1\) the limit is zero; if \(\liminf j/j_0>1\) it is \(V_f\), with **no upper time restriction** in the latter statement. The value in that regime is exactly the risk of ignoring the state and predicting \(\mu\), in the limit. The attaining early strategy is a covariant initial measurement followed by **classical** dynamics, not a claim that the specific later endpoint measurement attains this optimized risk.

## 1. Uniform preparation estimates and an explicit decoder

The [native tight torus frame](physical_edge_operator_thermodynamics.md) has \(L=\lfloor\sqrt N\rfloor\), tent \(v(s)\propto (L-|s|)_+\), \(v_{a,d}(s)=e^{2\pi i d s/N}v(s-a)\). It satisfies \(N^{-1}\sum_{a,d}P_{a,d}=I\). Each grid cell has area \(N^{-2}\), hence the mean prepared state is \(I/N\). For any Hermitian \(D\) with \(\|D\|\le1\), write \(g_D(x)=\operatorname{Tr}(P_{q_N(x)}D)\). Adjacent grid tents differ (up to phase) by at most \(C/\sqrt N\) in vector norm. Bilinearly interpolate \(g_D\) from its grid-center values; the result \(g^*_D\) satisfies, uniformly over **all** such effects or contractions,
\[
       \|g_D-g_D^*\|_\infty\le C/\sqrt N,\qquad
       \|g_D^*\|_\infty\le1,\qquad \operatorname{Lip}(g_D^*)\le C\sqrt N .      \tag{2}
\]
Ties at cell boundaries are immaterial.

Measure \(N^{-1}P_z\) at time zero and let its grid outcome \(y\) estimate \(x\). The conditional error satisfies
\[
                 \sup_x {\mathbb E}[d(x,y)^2\mid x]\le C/N .                  \tag{3}
\]
Translation covariance reduces this to displacement from the center of the original tent. For the position offset \(|a|/N\le 2L/N\) on the support. For the momentum offset, character orthogonality in the position translations makes its marginal the law of \(K-K'\bmod N\), for independent \(K,K'\) with probabilities given by the unitary discrete Fourier transform \(|\widehat v|^2\). If \(|k|_N\) is the centered absolute residue, then \(|e^{2\pi ik/N}-1|\ge4|k|_N/N\). Parseval bounds \({\mathbb E}(|K|_N/N)^2\le\|(\mathrm{shift}-I)v\|^2/16\le 3/(16L^2)\). The triangle inequality and the \(O(1/N)\) center rounding imply (3).

As a quick, weaker rate valid without analyzing the critical window, exponential physical-area mixing for Hölder functions and (2) give, for a fixed \(C^\alpha\) score \(f\), some \(\gamma_\alpha>0\), and all \(j\ge0\),
\[
 \left\|\int (f(F^j x)-\mu)P_{q_N(x)}dx\right\|_1
 \le C_f\big(N^{-1/2}+N^{\alpha/2}e^{-\gamma_\alpha j}\big).                 \tag{4}
\]
Here and below the trace norm is **unnormalized**. Dualize against \(D\), interpolate (2) in the scalar Hölder seminorm, and use the Markov-Gibbs two-point estimate. The sharper scale in (1) does not guess the spectral gap from (4).

## 2. Two uniform classical facts behind the prediction threshold

The mixing surface Anosov map has a primitive Markov coding \((\Sigma,\mathfrak m,\pi)\) onto \(F\), with a Gibbs probability projecting to area (geometric potential). All bounds below can be taken on the code: multiple boundary codings do not require a discontinuous partition choice on the torus. The requisite Markov partitions, normalized transfer and Gibbs CLT are classical; see [Bowen, *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*, Chapters 1, 3 and 4](https://link.springer.com/book/10.1007/BFb0081279). For the scalar CLT one can apply [Melbourne–Nicol, Theorem 1.3](https://arxiv.org/pdf/math/0606535v1#page=2) to this same mixing basic set, its geometric-area equilibrium, and the centered Hölder observable \(\phi-h\). Its positive literal variance is independently established in §5 below.

**Cylinder diameter and distortion.** There are \(C,\kappa>0\) such that, if \(\omega'\) matches \(\omega\) on \([-r,m]\), \(r,m\ge1,\ x=\pi\omega\), then
\[
       d(x,\pi\omega')\le C(e^{-S_m\phi(x)}+e^{-\kappa r}),\qquad
       |S_m\phi(x)-S_m\phi(\pi\omega')|\le C .                               \tag{5}
\]
For the distance splice the past of \(\omega\) with the future of \(\omega'\). Its projection \(z\) lies on the local unstable plaque of \(x\) and local stable plaque of \(\pi\omega'\). After \(m\) positive steps the first two points still share a local unstable plaque, since their past codes then match; after \(r\) negative steps the second pair still share a local stable plaque. On an unstable arc with terminal arclength bounded by a fixed small chart constant, at step \(i\le m\) its length is at most \(C e^{-\kappa(m-i)}\) times that terminal length, by uniform inverse contraction on \(E^u\). The Hölder variations of \(\phi\) summed over these lengths are bounded independently of \(m\); integrating the unstable derivative along the arc gives \(\ell([x,z])\le Ce^{-S_m\phi(x)}\). The stable leg has length \(\le Ce^{-\kappa r}\) by uniform contraction in the forward direction. The second assertion follows by the same two arc estimates: on the first leg sum endpoint Hölder differences backward from the final plaque, and on the second sum them forward from the initial local stable plaque. This is also the usual bounded Bowen variation. Uniform hyperbolicity gives two more useful constants \(C,\kappa>0\): \(S_j\phi-S_i\phi\ge \kappa(j-i)-C\) on each orbit, for \(j\ge i\).

**Uniform past/future separation even with long blocks.** For any bounded cylinder functions \(G,H\) with supports respectively ending at index \(m\) and starting at \(j-n\), \(j-n>m\),
\[
 |\mathfrak m(GH)-\mathfrak m(G)\mathfrak m(H)|
       \le C\theta^{j-n-m-1}\|G\|_\infty\|H\|_\infty,\qquad 0<\theta<1,       \tag{6}
\]
independent of either block length. To see the required uniformity, shift the first block to \([0,l-1]\) and take the normalized one-sided Hölder transfer \(\mathcal L\) with \(\mathcal L1=1\). Then \(\|\mathcal L^l G\|_{\mathrm{Höl}}\le C\|G\|_\infty\): for futures sharing \(s\ge1\) symbols the admissible \(l\)-prefixes are identical, \(G\) is constant on each of them, and corresponding normalized prefix weights have ratio between \(e^{-C\omega^s}\) and \(e^{C\omega^s}\), \(0<\omega<1\). This follows by summing the Hölder variations of the normalized one-step log weight along that prefix. For different initial symbols the sup bound suffices. Apply the primitive transfer spectral gap to the remaining \(j-n-m-1\) steps and test against bounded \(H\). Thus (6) does not pay an exponentially large Hölder norm for a long initial cylinder.

## 3. Revealed and erased subensembles at the critical clock

Let \(j=\lfloor j_0+t w_N\rfloor\), \(a=j_0^{1/4}\), \(\ell=\lfloor\sqrt a\rfloor\), \(m=j-\ell,\ n=\lfloor\ell/2\rfloor\), \(r=\lceil K\log N\rceil\) with \(\kappa K>2\). Choices for finitely many small \(N\) do not affect the limit. Take the union \(A\) of \([-r,m]\)-cylinders whose representative point satisfies \(S_m\phi\ge b_N+a\). Work with the ensemble on \(\Sigma\) via its projection. By (5), cylinder diameters **on \(A\)** are \(\le C(N^{-1/2}e^{-a}+N^{-2})\); this remains true for any point in the same cylinder. Since \(|S_j\phi-S_m\phi|\le\ell\|\phi\|_\infty\), \(A\) differs from \(\{S_j\phi\ge b_N+a\}\) only in a strip of width \(O(1+\ell)\) around that boundary. The Gibbs CLT and \(\sigma>0\) give
\[
 \mathfrak m(A)\longrightarrow\mathcal N(t),\qquad
 \mathfrak m\{|S_j\phi-b_N|\le 4a+O(\ell)\}\longrightarrow0.                \tag{7}
\]
Indeed \((b_N-jh)/(\sigma\sqrt j)\to-t\); continuity of the Gaussian law bounds even these moving, vanishing-width normalized strips. Here \(\tau\) is fixed first. The very small nonzero \(\sigma\) makes the asymptotic window potentially invisible at practical dimensions.

For each fixed bounded Borel score \(u\) on the physical torus we have the **operator estimate restricted to the erased ensemble**
\[
 \left\|\int_A [u(F^j x)-\langle u\rangle]P_{q_N(x)}\,d\mathfrak m\right\|_1
       \longrightarrow0 ,\qquad x=\pi\omega .                               \tag{8}
\]
Indeed by (2),(5), \({\bf1}_A g_D\circ\pi\) is uniformly \(o(1)\)-close to an \([-r,m]\)-cylinder function of norm \(\le1\), independently of \(D\). Approximate \(u\circ\pi\) by its conditional expectation on \([-n,n]\); these bounded functions converge in \(L^1(\mathfrak m)\) by finite-cylinder density. Stationarity controls the same error when shifted by arbitrary \(j\), without differentiating \(u\circ F^j\). Now (6) across the remaining \(\ell-n-1\to\infty\) steps gives uniform covariance convergence. Duality over Hermitian contractions proves (8). It implies \(\int_A(u\circ F^j)\,d\mathfrak m=\mathfrak m(A)\langle u\rangle+o(1)\) by \(D=I\).

For any *fixed finite* detector alphabet with fixed bounded Borel probability scores \(p_c\), apply (8) to each score and add the finitely many trace norms: the subnormalized classical-quantum state of the letter at \(j\) and the prepared system, restricted to \(A\), differs in trace norm by \(o(1)\) from the product of \((\langle p_c\rangle)_c\) and \(\int_A P\,d\mathfrak m\). This holds for arbitrary fixed bins as well as smooth scores. It is not a trace-distance bound uniform over growing alphabets or all partitions of a continuous target.

Clipping estimators to the closed range interval of \(f\) never increases squared risk. A finite or continuous-outcome POVM with clipped estimate \(y\) has bounded Hermitian moment \(B=\int y\,M(dy)\) and second moment \(C_2=\int y^2 M(dy)\), with \(C_2-2\mu B+\mu^2I=\int(y-\mu)^2M(dy)\ge0\). Let \(Y=f(F^j x)\). The loss on \(A\) is
\[
 \int_A {\mathbb E}[(y-Y)^2\mid x]
 =\int_A\{\operatorname{Tr}P(C_2-2\mu B+\mu^2 I)+(Y-\mu)^2
                  -2(Y-\mu)\operatorname{Tr}P(B-\mu I)\}.
\]
The cross term is \(o(1)\) uniformly over all decoders by (8), and the middle integral is \(\mathfrak m(A)V_f+o(1)\) by (8) at \(D=I\). Loss outside \(A\) is nonnegative. This proves the lower half of (1) without assuming that the estimator is a single projective measurement or that its scalar mean specifies its full loss.

## 4. A single physical measurement attains the upper half

Choose the covariant tent measurement (3); except with probability \(O(e^{-2d_N})\), uniformly in \(x\), its output \(y\) has \(d(x,y)\le e^{-b_N+d_N}\), with \(d_N=\sqrt a\). Roll out the classical orbit of \(y\); if any \(S_i\phi(y)\), \(0\le i\le j\), first reaches \(b_N-a\), predict the constant \(\mu\); otherwise predict \(f(F^j y)\). This rule is allowed no access to the true label. The instability potential is a known fixed model function; no real-time computation limit is part of the one-shot optimization.

Here is the tracking detail needed for the stopping rule. Up to and including the stop (or the final time in its absence), \(\max_{i\le t}S_i\phi(y)\le b_N-a+\|\phi\|_\infty\). Use local product to write \(z=W^u_{\rm loc}(y)\cap W^s_{\rm loc}(x)\). Both initial arc lengths are \(\le C d(x,y)\), by uniform transversality of the local stable and unstable curves (local graph slopes in fixed transverse cones). If the unstable leg first grew past a fixed small length at time \(i\le t\), its terminal length would still be bounded by that constant times \(\|DF\|_\infty\). Bounded distortion on this arc, as in (5), instead gives a terminal length \(\le C d(x,y)e^{S_i\phi(y)}\le C e^{d_N-a}=o(1)\), a contradiction. At every such \(i\), then, \(d(F^i y,F^i x)\le C e^{d_N-a}\). Also \(|S_i\phi(y)-S_i\phi(x)|\le C\) uniformly: along the unstable leg sum Hölder differences backward from the bounded final arc, along the stable one sum forward from its bounded initial arc. No uniform differentiability of the endpoint symbol is assumed.

If \(S_j\phi(x)\le b_N-3a\), all preceding sums along \(x\) are \(\le b_N-3a+C\) by uniform hyperbolicity in §2. Thus the rule cannot stop, and its prediction is correct up to the modulus of continuity of \(f\) at \(Ce^{d_N-a}\). If \(S_j\phi(x)\ge b_N+a\), failure to stop contradicts the preceding bounded-distortion comparison at \(j\); the output is \(\mu\). The remaining strip and the exceptional poor estimates have total probability \(o(1)\). By (7),(8), the risk on the latter, high-expansion set (which differs from \(A\) in measure by \(o(1)\)) is \(\mathfrak m(A)V_f+o(1)\). This proves the matching upper bound in (1).

Off the window, for \(\limsup j/j_0<1\), the actual sums \(S_j\phi(x)\le b_N-3a\) with probability tending to one by the ergodic theorem (bounded \(j\) is immediate), so the same decoder has vanishing risk. For \(\liminf j/j_0>1\), take a fixed small \(\epsilon>0\) and \(m=\lfloor(1+\epsilon) j_0\rfloor\) with \(j-m\to\infty\) at least linearly in \(j_0\). The selected \(A\) now has measure tending to one by the ergodic theorem. In (8) take \(n\to\infty\) with \(n< (j-m)/2\); the same proof gives cq decorrelation on the entire ensemble. Constant prediction then attains \(V_f\). Nonuniform statements for arbitrary bounded measurable \(f\) in (1) also follow by approximation with bounded continuous \(f'\): for *optimal* risks, \(|\sqrt{R(f)}-\sqrt{R(f')}|\le\|f-f'\|_{L^2(dx)}\) by the triangle inequality and stationarity. This does not justify simply evaluating an arbitrary discontinuous representative on the output grid.

## 5. The physical clock has a certified nonlinear displacement

Put \(h_*=\log(3+2\sqrt2)\). For the geometric pressure \(p_\tau(s)=P_F(-s\phi)\), \(-p'_\tau(1)=h,\ p''_\tau(1)=\sigma^2\); area is the equilibrium at \(s=1\). The inverse-map potential gives the same pressure: if \(d\) is the log sine of the bundle angle, area preservation gives \(\log J^u_F+\log J^s_F=d-d\circ F\); \(\log J^u_{F^{-1}}\circ F=-\log J^s_F\). The invariant measures and their entropies agree for \(F\) and \(F^{-1}\). Thus the [literal fixed-map pressure and variance jet, §5](physical_primitive_diagonal_phase_modulus_joint_20261208.md) applies, with
\[
 V_B= \frac{62\,677\,248\,488}{16\,000\,000}\,\frac{\pi^2}{2},\qquad
 p_\tau(s)=(1-s)h_*+(s^2-s)V_B \tau^2/2+O(\tau^3).
\]
On the established disk \(|\tau|\le10^{-19},\ |s-1|\le1/4\), \(|p_\tau(s)-(1-s)h_*|<.06\). Cauchy in \(s\) gives \(|p_\tau'(1)+h_*|\le.24\); Cauchy on the coupling disk bounds its order-three remainder by \(.24(10^{-61})^3/(1-10^{-61})<2.5\,10^{-184}\). The cited estimate for \(p_\tau''(1)\) yields
\[
 \left|h_*-h-V_B\tau^2/2\right|<2.5\,10^{-184},\qquad
 \left|\sigma^2-V_B\tau^2\right|<2.1\,10^{-183}.
\]
In particular \(h_*-h\approx9.66562\,10^{-157}>0\), \(\sigma^2\approx1.93312\,10^{-156}>0\), so the predictive center coefficient \(1/(2h)\) is strictly above the bare \(1/(2h_*)\). These numbers are not a practical crossover simulation; \(\sigma\sqrt{j_0}\) must become large before the asymptotic shape resolves an integer time step. At exactly zero coupling the geometric variance vanishes, and (1) does not assert that shape.

## 6. Why continuous area and spectral statistics must not be interchanged

There is even an exact bare-map counterexample to replacing continuous initial labels by discrete ones at arbitrarily late clocks. For the linear \(A=S^{-1}\) and any odd \(N\), take any positive multiple \(j\) of the order of \(A\bmod N\). Grid points then return exactly, so the grid values of \(\cos(2\pi q)\) are perfectly predictable from the full classical grid label. Yet for a continuous point uniform in any single nearest-grid square, the phase at time \(j\) is exactly uniform on the circle: the second component of \((A^j)^T(1,0)\) is a nonzero multiple of \(N\), hence the momentum coordinate already sweeps an integer number of turns across that square. At \(N=7,j=3\) the frequency is \((99,-140)\). This is an exact illustration at **zero** coupling, not a claim of exact grid recurrence for the nonlinear map. The theorem concerns the nonlinear continuous-label experiment and the true finite-dimensional preparations, without using any recurrence conjecture.

Ehrenfest-time spreading and fluctuation broadening have long been studied for other probes, for example [Aleiner–Larkin on trajectory divergence and spectral corrections](https://arxiv.org/abs/cond-mat/9610034) and [Tian–Kamenev–Larkin on weak dynamical localization](https://arxiv.org/abs/cond-mat/0412259). Our statement is the optimized one-copy squared-error profile, with an explicit admissible decoder, all-POVM converse, selected Gibbs subensemble, and certified fixed-coupling clock in this model. It is not a claim of priority for Lyapunov scaling or for the existence of classical stretching fluctuations.
