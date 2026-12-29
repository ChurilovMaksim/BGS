# Critical-moment native generator-phase transport from uniform all-energy spectral escape

**Scope.** Actual zero-character \(N=41^n\), \(U=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), in an exact orthonormal generator eigenbasis \(e_i\). The unconditional conclusion is a *relative* stability estimate for the actual unmarked local spectral counts and their factorial/canonical observables under small random generator phases, in terms of native microscopic occupancy at the **same order**. It compares genuine eigenphases, not paths with mark insertions or the independent full-circle phase replacement. Absolute transport under a bounded critical moment is conditional; a bounded native occupancy, the value \(8/3\), and Sine₂ are not established.

Let \(\sigma_i(J)=\langle e_i,\mathbf1_J(U)e_i\rangle\) and set
\[
 h_N=\sup_{i,J:\, |J|\le 10\pi/\sqrt N}\sigma_i(J).
\]
Here arcs have length in radians, and \(0<h_N\le1\). TRACE-1388, Theorem “all-energy generator arc escape”, implies \(h_N\to0\) **uniformly** over generator eigenstates and arc centers; this is stronger than an averaged row cap. A cover of the circle by \(O(\sqrt N)\) such arcs also gives \(h_N\ge c/\sqrt N\). No explicit upper rate for \(h_N\) is assumed.

Write \(V=e^{iD}U\), where \(D=\mathrm{diag}(d_i)\) is real in that basis. With \(b=b_N\ge0\), \(\epsilon=b/N\), assume
\[
    \max_i|d_i|\le\epsilon\quad\hbox{almost surely},\qquad
                  \mathbb E[d d^\top]\preceq\epsilon^2 I_N.           \tag{1}
\]
Independent centered bounded phases satisfy this, but full independence is unnecessary: uncorrelated bounded centered phases suffice. One may discard a common random scalar phase before (1) if comparing laws under a uniform common origin, translating that origin at the other endpoint accordingly. Below no recentering is used; (1) applies to the actual driving vector being compared.

Unfold the eigenphases to a circle of circumference \(N\); let \(n_j\) be the number of literal points in the unit bin \([j,j+1)\) and \(M_k(U)=N^{-1}\sum_j n_j^k\), with analogous notation for \(V\). Fix an integer \(k\ge2\). For a compactly supported Lipschitz \(F\) of \(k\) real variables, or a product of indicators of bounded intervals, let \(\mathcal T_F\) be the uniform-common-origin integral of its ordered, distinct-label factorial sum; each argument is periodically unfolded about the same origin. Ordinary label powers (tuples allowing repeats) are allowed too. With \(B=1+b\), define
\[
                         E_{k,N}=b B^{k-2/3}h_N^{1/3}.
\]
Whenever \(B^{3k+1}h_N\to0\), the following hold uniformly over (1):
\[
 \begin{split}
 \mathbb E|\mathcal T_F(V)-\mathcal T_F(U)|
     &\le C_F E_{k,N}\, M_k(U),                                      \tag{2}\\
 \mathbb E|\mathcal V_N(V)-\mathcal V_N(U)|
     &\le C_w E_{2,N}\, M_2(U)\qquad(k=2),                         \tag{3}
 \end{split}
\]
where \(\mathcal V_N=N^{-2}\sum_m w(m/N)|\operatorname{Tr}U^m|^2\) is the original canonical statistic. In (2) we bound even the common-origin mean absolute difference of the two random-origin tests under their natural coupling, not only the difference of the two integrated functionals. The factor \(E_{k,N}\to0\). For each fixed order there is a super-Planck phase amplitude \(b_N/N\), \(b_N\to\infty\), for which this holds. One sequence valid for **every** fixed order is \(b_N=\min\{\log(2+1/h_N),(\log N)^{1/4}\}\); smaller amplitudes work. This slow sequence need not exhaust the \(o(\sqrt{\log N})\) window of TRACE-1987/1995, which instead require an occupancy moment of some order \(p>k\) for absolute factorial transfer.

For every fixed \(k\) in this window, boundedness of \(M_k(U)\) and boundedness of \(\mathbb E M_k(V)\) are equivalent. Either one suffices for absolute \(o(1)\) in (2), and for (3) at \(k=2\). Only the critical \(k\)-th moment, not uniform integrability of its tails, is assumed for this implication; neither moment is established here. Moreover, even with no boundedness at all, the common-origin ordinary \(k\)-th count moment of length two at the two endpoints has expected absolute relative difference \(o(1)\), relative to its positive literal value. These claims are genuinely local consequences of the structure of the phase perturbation and uniform genuine row escape; they do not follow from a bound on global displacement moments alone.

## 1. Old spectral localization with rank-sensitive second moment

Fix an integer \(1\le K\le\sqrt N/2\). Let \(P_j\) be the *fixed literal* spectral projection onto all original bins of cyclic index distance at most \(K\) from \(j\). Write \(R_j=\operatorname{Tr}P_j=\sum_{d(j,l)\le K}n_l\). Its angular arc has length at most \(10\pi/\sqrt N\), so \((P_j)_{ii}\le h_N\). In this basis the real positive semidefinite Gram \(G_{i\ell}=|(P_j)_{i\ell}|^2\) is the Hilbert–Schmidt Gram of the positive rank-at-most-one matrices \(P_j|e_i\rangle\langle e_i|P_j\). Thus
\[
 \mathbb E\|P_jDP_j\|_{\rm HS}^2
  =\operatorname{Tr}(G\,\mathbb E[d d^\top])
  \le\epsilon^2\operatorname{Tr}G
  =\epsilon^2\sum_i (P_j)_{ii}^2
  \le\epsilon^2 h_N R_j .                                         \tag{4}
\]
All norms here use the ordinary unnormalized matrix trace. The expectation is **only of a matrix compressed by a deterministic projector**. No statistical independence of moving eigenvectors is used.

Use the analytic family \(U_s=e^{isD}U\), \(0\le s\le1\). The local Hermitian logarithm/ordered-branch argument of TRACE-1953 yields absolutely continuous real lifted eigenangle branches, including degeneracies, with velocities represented a.e. by eigenvalues of the Hermitian compression of \(D\) to the current equal-eigenvalue blocks. Therefore \(|\theta'_a|\le\epsilon\), so an eigenphase started in bin \(j\) lies at angular distance at most \((\pi+b)/N\) from that bin's center \(\xi_j\) throughout the path. At a differentiability point choose orthonormal vectors for the velocities in each degenerate block, assigning them to the designated branches, and let \(Y\) project onto the span belonging to the labels started in bin \(j\). Its rank is \(n_j\). These choices are only for a pointwise inequality. For every \(x\in\mathrm{ran}(Y)\),
\[
 \|(U-\xi_j)x\|\le(\|U-U_s\|+(\pi+b)/N)\|x\|\le C B\|x\|/N .
\]
Here \(\xi_j\) denotes the unit complex phase at the center. Outside the old spectral arc of \(P_j\) the chord to \(\xi_j\) is \(\ge c K/N\), since \(K\le \sqrt N/2\). Thus \(\|(I-P_j)Y\|\le C B/K\). This is an operator bound on the whole moving span, not an individual-vector estimate followed by a rank-losing summation.

The compression error \(\|Y D Y-Y P_jD P_jY\|\le2\epsilon\|(I-P_j)Y\|\) is an operator-norm bound, whereas \(\sum_{a\in j}|\langle x_a,P_jDP_jx_a\rangle|\le \sqrt{n_j}\|P_jDP_j\|_{\rm HS}\) by orthonormality and Cauchy–Schwarz. Therefore
\[
 \sum_{a\in j}|\theta'_a(s)|\le
     \sqrt{n_j}\|P_jDP_j\|_{\rm HS}+C\epsilon n_j B/K .
\]
Integrate along the same lifted matching, and put \(Z_j=\sum_{a\in j}|\delta_a|\) for unfolded displacements \(\delta_a=N(\theta_a(1)-\theta_a(0))/(2\pi)\). Taking expectations and using (4) gives
\[
 \mathbb E Z_j\le C b\big[\sqrt{h_N n_j R_j}+ (B/K)n_j\big],
                      \qquad \max_a|\delta_a|\le b/(2\pi).          \tag{5}
\]
One can avoid any measurable choice issue: all subsequent inequalities for the measurable spectral statistics hold for each realization using the RHS of the deterministic velocity estimate, before taking expectations, and use only the deterministic old \(P_j,n_j\). No measurable inner basis at a crossing is needed.

## 2. Local factorials and canonical pair: no shift/occupancy independence

Let \(m_j=\sum_{d(j,l)\le C_F B} n_l\), rounding the radius upward, sufficient to contain all partners for a tuple touching an original label in bin \(j\). Indeed telescope a test by changing one label coordinate at a time; whenever either evaluated term is nonzero, its arguments all lie in a fixed bounded support box about a common origin, so the partner labels had original distance at most a fixed support diameter plus \(2\max|\delta_a|\). For a Lipschitz test, the integral of each changed term's absolute difference over the origin is at most \(C_F |\delta_a|\): its integrand is bounded by the Lipschitz constant times \(|\delta_a|\), and the union of the two possible origin supports for that coordinate has bounded length, regardless of the shift. The same bound holds for interval products by the translated interval symmetric difference of length at most \(2|\delta_a|\). Periodization does not affect these bounds for large \(N\). Counting the ordered choices of the other \(k-1\) labels by \(m_j^{k-1}\), irrespective of repetitions or correlations, gives the deterministic upper bound
\[
                   C_F N^{-1}\sum_j Z_j m_j^{k-1}.                \tag{6}
\]
On normalized cyclic counting measure, Young's convolution inequality gives \(\|m\|_k\le C_F B\|n\|_k\), \(\|R\|_k\le(2K+1)\|n\|_k\). Hölder gives \(\|\sqrt{nR}\|_k\le\sqrt{\|n\|_k\|R\|_k}\). Combine (5)–(6):
\[
 \mathbb E|\mathcal T_F(V)-\mathcal T_F(U)|
 \le C_F M_k(U)\, b B^{k-1}
                   \big[\sqrt{K h_N}+B/K\big].                  \tag{7}
\]
For \(B^{3k+1}h_N\to0\) choose \(K=\lceil(B^2/h_N)^{1/3}\rceil\). This is \(\le\sqrt N/2\) eventually: \(h_N\ge c/\sqrt N\) and \(B=o(h_N^{-1/(3k+1)})\) give \(K\ll N^{1/6+1/(3(3k+1))}\). Then both bracket terms are \(O((B h_N)^{1/3})\), proving (2).

To compare the canonical pair functional write it as \(N^{-1}\sum_{a,c} K_N(x_a-x_c)\) with \(K_N(x)=N^{-1}\sum_m w(m/N)e^{2\pi i mx/N}\). For the stated tent-squared weight, \(|K_N'(x)|\le C(1+d(x,N\mathbb Z))^{-2}\): apply the trivial bound and two finite summations by parts to the sampled continuous compactly supported \(t w(t)\) with derivative of bounded variation (its sum of absolute second sample differences is \(O(N^{-1})\)). During the linear interpolation of two final unfolded displacements a pair from bins \(j,l\) moves in difference by at most \(2\max|\delta_a|\), so the entire derivative is bounded by \(C W_B(j-l)\) for \(W_B(q)=(1+(d(q,0)-C B)_+)^{-2}\) on cyclic indices; \(\|W_B\|_{\ell^1({\rm unnormalized})}\le C B\). Sum the pair derivative and exchange the two labels to get the deterministic bound \(C N^{-1}\sum_j Z_j (W_B*n)_j\). Applying (5) and the very same Hölder/Young argument at \(k=2\) proves (3). No positivity of this signed Fourier kernel is used, and no inferred value of the statistic is claimed.

## 3. Either endpoint at the critical exponent, even without tail uniform integrability

Put \(C_k(X)=N^{-1}\int_0^N n_X([t,t+2))^k\,dt\). For each \(t\in[j-1,j)\) the window contains the whole unit bin \(j\), and meets at most three unit bins. Therefore
\[
                M_k(X)\le C_k(X)\le 3^k M_k(X)
\]
for every configuration. Apply (7) to the *ordinary* label-power version with \(k\) copies of the interval of length two:
\[
   \mathbb E|C_k(V)-C_k(U)|\le C_k' E_{k,N} M_k(U)
                               \le o(1) C_k(U).                   \tag{8}
\]
Thus \(\mathbb E C_k(V)/C_k(U)\to1\), even without bounding either numerator or denominator; \(C_k(U)>0\). If the noisy endpoint supplies a bounded \(\mathbb E M_k(V)\), absorb the RHS of (8) into the literal value to bound \(M_k(U)\). The converse follows directly from (8). This avoids conditioning on a noisy source whose spectral projector would depend on its phases. Apply (2)–(3) with the resulting bounded literal moment. No stronger \(p>k\) count moment is needed on either endpoint for this slow native window.

**Nonconverse and boundary.** Global small displacement moments, even at all fixed orders, do not imply (7) for arbitrary matchings: the critical-cluster construction in TRACE-1980/1987 moves a rare cluster of large kth factorial weight despite small global displacement. Here (4) is conditional on a specific old spectral band, uniformly in its location; (5) couples its cost to the actual number of native labels in that band and its neighbors. This is precisely what the generic counterexample lacks. The argument does not estimate \(h_N\) at an explicit rate or give an order-one actual return/occupancy bound. For arbitrary large independent full-circle phases the interlacing factorial estimate for the washed ensemble does not apply to the shrinking phases in (1). For a single literal smooth coupling perturbation, its common phase-driving vector need not have the second-moment operator bound (1); no such parameter statement follows automatically. No independent priority claim for the matrix or convolution inequalities is made.
