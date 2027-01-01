# The full rotation-hidden heat distinguishability of every deterministic unitary source is governed by one Gaussian phase mixture

Fix any physical time $t>0$. For every odd $N$ and arbitrary deterministic spectrum $x$ of a unitary $N$-matrix (multiplicities allowed), write $P_N^x$ for the genuine full class law of $B_t x$, $Q_N$ for CUE and $P_N^0$ for the genuinely heated regular $N$-clock. Bars mean one independent uniform common output rotation. Let
$$
 \mu_j=e^{-jt/2}p_j(x)/\sqrt j,\quad v_j=1-e^{-jt},\quad
 \mathcal G_x={\rm Law}((\sqrt{v_j}G_j+\mu_j e^{ij\Theta})_{j\ge1}),
$$
where $p_j(x)={\rm Tr}(x^j)$, the $G_j$ are iid standard proper complex Gaussians and one uniform $\Theta$ is used for all coordinates. Set $\mathcal G_0$ to its centered clock prediction and $\mathcal G_H$ to the product of standard complex normals.

**Theorem.** Uniformly over every deterministic source in dimension $N$,
$$
\begin{split}
 \big|{\rm TV}(\bar P_N^x,Q_N)-{\rm TV}(\mathcal G_x,\mathcal G_H)\big|&\longrightarrow0,\\
 \big|{\rm TV}(\bar P_N^x,\bar P_N^0)-{\rm TV}(\mathcal G_x,\mathcal G_0)\big|&\longrightarrow0.
\end{split}\tag{1}
$$
The barred distances are precisely the least full TV distances obtainable by arbitrary input- and outcome-dependent common rotations of one or both spectra: following either strategy with a uniform common rotation gives the barred laws, and TV contracts. Thus (1) is a universal comparison of optimal whole-spectrum distinguishability from Haar and the actual heated clock, not a few-trace CLT. It applies at every fixed positive physical time, without an exponential trace-envelope assumption. It is not a two-source comparison where both arbitrary unknown sources have diverging signal, nor an approximation of every statistic in that regime.

More precisely set the fourth displacement energy $E_4(x,t)=\sum_{j\ge1}|\mu_j|^4$. For each fixed finite $M$, on $E_4\le M$ the full oriented experiments admit the same source-independent determinant-exact reference coupling as the [critical pressure moving experiment](../fundamental/critical_pressure_true_heat_full_moving_experiment.md): their genuine and dimensionwise Gaussian likelihoods have absolute $L^2$ difference $o(1)$, uniformly in sources. On any sequence with $E_4\to\infty$, both barred physical distances and both Gaussian distances in (1) tend to one. In the first branch $E_2=\sum|\mu_j|^2$ may diverge, and the shared-phase statistics can still be very far from Haar; no assertion of bounded fourth energy implying TV bounded away from one is made. Indeed a critical $|\mu_j|\sim1/\sqrt j$ gives an obstruction in precisely this branch. All quantities use the actual unheated trace input.

The companions [exact oriented heat energy](../fundamental/any_deterministic_source_exact_full_heat_separation_energy.md) and [common-phase Gaussian transition](general_common_phase_gaussian_pressure_transition.md) are complementary: divergent squared displacement is the full oriented separation criterion, whereas after erasing one common phase the actual Gaussian mixture, not that scalar squared energy, is required.

## 1. Bounded fourth energy permits the entire character comparison

Let $a=e^{t/2}>1$, $q=e^{-t}=a^{-2}$. The finite unnormalized trace cap $|p_j|\le N$ and $E_4\le M$ imply
$$
 |p_j|\le \min(N,M^{1/4}\sqrt j\,a^j).
$$
For $J=\lceil 4t^{-1}\log N\rceil$ the sum of $|\mu_j|^2$ over $j>J$ is $O(N^{-2})$, while the sum up to $J$ is at most $\sqrt{JM}$. Consequently the positive rational-character Wick/Mehler diagonal of the companion,
$$
 M_r=\sum_{\alpha,\beta}r^{D}|R_{\alpha\beta}(p,\bar p)|^2
   =\prod_{j\ge1}(1-r^{2j})^{-1}
     \exp\left(\sum_{j\ge1}\frac{2r^j|p_j|^2}{j(1+r^j)}\right),\quad D=|\alpha|+|\beta|,
$$
has
$$
\begin{split}
 \log M_{q\exp(2/\log N)}&=O_{M,t}(\sqrt{\log N}+1),\\
 \log M_{a^{-1}}&=O_{M,t}(N/\sqrt{\log N}),\\
 \log M_{q\exp(2\delta t)}&=O_{M,t}(N^{4\delta}(1+\log N)^2)
\end{split}\tag{2}
$$
for every fixed $0<\delta<1/10$. For the first bound $r^j/q^j$ is bounded up to $J$, and the $N^2$ tail remains geometrically negligible since $r<1$. For the second split at $J_0=\lfloor(\log N-\frac12\log\log N)/\log a\rfloor$: below $J_0$ sum $M^{1/2}a^j$, and above sum $N^2 a^{-j}/j$; each has the stated bound. For the third, below the same cutoff sum the geometric $M^{1/2}a^{4\delta j}$ and above sum $N^2 r^j/j$; the weaker stated logarithmic factor suffices. Product normalizers are bounded because the radii stay uniformly below one.

At every fixed $0<\eta<\log(a)/4$ the elementary symmetric coefficients have the same uniform long-column estimate $|e_h(p)|\le \exp(\eta h+o(N))$: the log of the absolute generating determinant on $|z|=e^{-\eta}$ is at most $\sum e^{-\eta j}|p_j|/j=o(N)$ by the deterministic cap and dominated convergence, uniformly in the source since for each fixed $j$ its upper bound divided by $N$ tends to zero.

For precision we give the degree argument rather than assuming a source-uniform endpoint theorem under an inapplicable constant cap. The exact character of middle-weight $m$ and edges $\alpha,\beta$ is $\det^m R_{\alpha\beta}$, with Casimir
$$
 c\ge(m+b)^2+(D/N)^2+\max(D/2,D-D^2/N,(1-\ell/N)D),
$$
where $b=(|\alpha|-|\beta|)/N$, $\ell=\max(\ell(\alpha),\ell(\beta))$. These are the exact median/linear-gap bounds in the companion. Put $K=\lfloor\log^3N\rfloor$. For $K<D\le N/\log^2N$, tilt to $r=q\exp(2/\log N)$ and sum (2); the true squared coefficient tail is $\le\exp(-c\log^2 N)$. For $D>N/\log^2N$ and short height $\ell<\delta N$, tilt to $q\exp(2\delta t)$; its exponential gain beats the third bound of (2). For macroscopic height $\ell\ge\delta N$, remove the first column by the proven mixed Bernstein identity
$$
 R_{\alpha\beta}=\sum_{\nu,\omega}(-1)^{u+w}e_{\ell+u-w}(p)R_{\nu\omega},
$$
where $\alpha^-/\nu,\beta/\omega$ are horizontal strips of sizes $u,w$ (interchange edges if the longest is in $\beta$). The second bound of (2) and the coefficient estimate above give
$$
 |R_{\alpha\beta}|^2\le a^D\exp[-(\log a-2\eta)\ell+o(N)+O(\sqrt{D+1})].
$$
The exact Casimir residual $(D/N)^2$ kills the partition count for $D>N^{3/2}$; the factor $e^{-tD/2}$ cancels $a^D$. Summing the other region $D\le N^{3/2}$ costs only $\exp(o(N))$. The middle integer $m$ sums boundedly with its Gaussian factor. Hence macroscopic-height mass is exponentially small. The dimensionwise OU model's tail $D>K$ follows directly from the first bound of (2). On $D\le K$ discard $|m|>\log N$ at exponential-in-$\log^2N$ cost. The retained character squared norm at this time is $N^{o(1)}$, so the multiplier replacement error $O((K+\log N)^2/N)$ times its norm tends to zero.

The identical source-independent reference coupling from the critical moving experiment works: the first $K$ traces of Haar couple exactly to their Gaussian values except with probability $\le e^{-N^{1/2}}$ by Johansson--Lambert, *Multivariate normal approximation for traces of random unitary matrices*, Proposition 1.2 (arXiv:2002.01879); independent determinant resampling shifts each charge block by phase $O(K/N)$. Summing the $O(K\log N)$ charge blocks against the retained coefficient norm $N^{o(1)}$ costs $o(1)$. Gaussian fourth-moment/hypercontractive loss $3^{O(K)}$ and the stable fourth moments of Haar (weighted degrees at most $4K<N$) are negligible against the exceptional probability. The resulting two conditional reference kernels are independent of $x$ and compare the true and Gaussian entire laws in both directions. Project the finite retained degree block to total physical charge zero ($mN+h=0$) and model charge zero ($m=0,h=0$), which agree because $D\le K<N$; use contractivity for the tails. This establishes the promised full oriented and barred likelihood comparison on $E_4\le M$, uniformly. The clock satisfies $E_4=o(1)$ since only multiples of $N$ have nonzero trace. Applying the same reference coupling to both sources proves both TV comparisons in (1) on this branch, since TV of two densities is half their $L^1$ difference norm.

## 2. A strong low-mode coupling at bounded maximum damped amplitudes, without a heat envelope

Use $J=\lceil 4t^{-1}\log N\rceil$. Suppose along the sequence $\sup_j|\mu_j|\le A<\infty$. Let
$$
 \phi_j(u)=e^{-j(t-u)/2}p_j(B_u x),\quad \phi_j(0)=\sqrt j\,\mu_j,\qquad 0\le u\le t .
$$
The exact matrix Itô trace dynamics, with the normalized physical metric $N{\rm Re\,Tr}(X^*Y)$, is
$$
 d\phi_j=-\frac{j}{2N}\sum_{a=1}^{j-1}\phi_a\phi_{j-a}\,du+dM_j.
$$
Its complex brackets are
$$
\begin{split}
 d[M_j,\bar M_k]&=\frac{jk}{N}e^{-\min(j,k)(t-u)}\phi_{j-k}(u)\,du &&(j\ne k),\\
 d[M_j,\bar M_j]&=j^2e^{-j(t-u)}\,du,\qquad
 d[M_j,M_k]=-\frac{jk}{N}\phi_{j+k}(u)\,du,
\end{split}
$$
where the negative index means complex conjugation. In particular the real and imaginary martingale maxima up to $t$ obey Gaussian upper tails with variance proxy $\int_0^t j^2e^{-j(t-u)}du\le j$. This follows from the real exponential martingale, bounding each real bracket by the conjugate bracket, with no conditional Gaussian assertion.

For $1\le j\le2J$ stop at the first time any $|\phi_j|$ exceeds $2B_N$, with $B_N=A\sqrt{2J}+(1+\log N)^2$. The probability of a stopping time at most $t$ tends to zero faster than any power: on the event all $2J$ martingale suprema are $\le B_N/4$ (true up to a superpolynomial error), the integrated drift before stopping is bounded by $C_tJ^2B_N^2/N=o(1)$, and the initial absolute values are $\le A\sqrt{2J}$. Continuity forbids reaching the threshold.

Take the first $J$ martingales $M_j/\sqrt j$ as a real vector in $\mathbb R^{2J}$. Extend it after the stopping time with independent Gaussian increments having deterministic bracket rate $A_0(u)$, the diagonal matrix with both real components at mode $j$ equal to $j e^{-j(t-u)}/2$. On the stopped region every entry of its actual bracket rate $A(u)-A_0(u)$ is $O(J B_N/N)$ using the preceding formulas for the differences and sums (all index sums are $\le2J$). After stopping this difference is zero. Matrices $A,A_0$ are positive semidefinite. The deterministic operator-norm bound $\|A-A_0\|_{\rm op}\le2J$ times the maximum absolute entry is $O(J^2 B_N/N)$. An elementary positive-matrix square-root bound suffices:
$$
 \|\sqrt A-\sqrt{A_0}\|_F^2\le 2J\,\|A-A_0\|_{\rm op}.
$$
Indeed, for positive matrices the square root is operator monotone by the integral $\sqrt T=\pi^{-1}\int_0^\infty T(T+sI)^{-1}s^{-1/2}ds$: scalar verification and diagonalization give the identity, and inverse order of $T+sI$ gives monotonicity of the integrand. If $\epsilon=\|A-A_0\|_{\rm op}$, then $A\le A_0+\epsilon I$ and conversely; diagonalizing the latter right-hand matrices yields $\sqrt A\le\sqrt{A_0}+\sqrt\epsilon I$ and the converse bound. The squared Frobenius estimate follows in dimension $2J$. On an enlarged probability space a vector continuous martingale with absolutely continuous bracket $A(u)du$ admits the representation $dM^{\rm norm}=\sqrt A\,dW$ by a standard Brownian motion $W$: use the predictable Moore--Penrose inverse on its supported range and fill the orthogonal kernel with independent Brownian increments, apply Lévy's characterization to the resulting identity bracket, then the stochastic integral of the residual has zero bracket. This explicit construction accommodates small or zero eigenvalues without inverse norm estimates.

Therefore $M^0=\int_0^t\sqrt{A_0(u)}dW$ has independent proper complex Gaussian coordinates of variances $v_j$, and Itô isometry on the actual coupled martingales gives
$$
 \mathbb E\|M^{\rm norm}(t)-M^0\|_{\mathbb R^{2J}}^2\le C_t J^3B_N/N=o(1).\tag{3}
$$
In fact the total is $O((1+\log N)^5/N)$. On no-stop, the square-root-scaled sum of drifts has Euclidean norm $O_t(J^{5/2}B_N^2/N)$. It follows that the genuine first $J$ terminal normalized traces couple to
$$
 Z_j=\mu_j+\sqrt{v_j}G_j,\qquad
 \|(p_j(B_t x)/\sqrt j)_{j\le J}-Z\|=O_P((1+\log N)^C/\sqrt N)
$$
for a fixed absolute exponent $C$, and $\|Z\|=O_P(\sqrt J)$ by the bounded source amplitudes and the Gaussian second moment. The stopped event can be discarded in this probability assertion. No projective or full TV conclusion is drawn from vector distance alone; it will be used with the specific radial statistic below.

## 3. Divergent fourth energy yields invariant separation

First suppose $\sup_j|\mu_j|\le A$ uniformly and $E_4\to\infty$. All the fourth-energy tail beyond $J$ is $o(1)$ by $N^4e^{-2tJ}$; hence $S=\sum_{j\le J}|\mu_j|^4\to\infty$. The single rotation-invariant real statistic
$$
 T(w)=\sum_{j\le J}|\mu_j|^2(|w_j|^2-v_j)
$$
has mean $S$ and variance at most $(1+2A^2)S$ under the Gaussian planted law; under the centered clock Gaussian it has mean zero and variance at most $S$, and under $\mathcal G_H$ mean bounded by $A^2/(e^t-1)$ and variance exactly $S$. The same mean and variance conclusions for the Haar vector follow from the exact stable Haar trace moments, since all weighted degrees in the terms and their products are at most $4J<N$. Each normalized modulus ignores the common angle. Chebyshev at $S/2$ gives separation tending to one. The coupling (3) transfers the native statement because the difference of the quadratic statistics of the actual and coupled vector is at most $A^2\|w-Z\|(\|w\|+\|Z\|)=o_P(1)$. For the heated clock use its already established full Gaussian likelihood comparison, or its bounded $L^2(Q_N)$ density (it itself is an exponentially bounded trace family at every strict positive heat time). Hence the two true and the two Gaussian rotationally optimal gaps tend to one.

It remains to consider $\max_j|\mu_j|\to\infty$. The maximum exists since $|p_j|\le N$; any maximizing $k$ eventually satisfies $k\le J$ by this same cap. Let $B=\sqrt k\max_j|\mu_j|=|\phi_k(0)|$; then all initial $|\phi_j(0)|$ for $j\le k$ are at most $B$, and $B/N\le e^{-kt/2}$. Stop these first $k$ processes at $2(B+(1+\log N)^2)$. The drift of each is bounded before stopping by $C_t k^2(B+(1+\log N)^2)^2/N$. On any subsequence with $k\to\infty$, or bounded $k$ and $B/N\to0$, this bound divided by $B$ tends to zero:
$$
 C_t k^2 B/N + C_t k^2 (1+\log N)^4/(NB)=o(1),
$$
using $k\le J$, $B\ge1$ eventually and when $k\to\infty$ the observed exponential bound on $B/N$. The same maximum-of-martingales Gaussian tail bound ensures the no-stop event has probability tending to one: use a threshold of $(1+\log N)^2/4$, even if the growing $B$ is much larger. At the selected mode the terminal martingale itself is $O_P(\sqrt k)$, hence $o_P(B)$ from the diverging normalized amplitude. Thus the normalized modulus exceeds $\max_j|\mu_j|/2$ with probability tending to one. Haar's second moment is one for $k<N$, and the heated clock has uniformly bounded $L^2(Q_N)$ likelihood, so the same event has probability tending to zero under both. The Gaussian counterpart is immediate from its bounded-variance independent noise. Notice that selection uses the largest normalized damped amplitude, so it remains valid at growing modes.

In the remaining subsequence with bounded $k$ and $B/N$ bounded away from zero choose a further subsequence where the finitely many $p_j(x)/N$, $1\le j\le k$, have limits, and choose the first nonzero among them, say $j_0$. These normalized traces have triangular drift $-j z_j/2-j\sum_{a<j}z_a z_{j-a}/2$ and martingale bracket rate $O_t(j^2/N^2)$, where $z_j=p_j/N$. Since all variables are bounded by one, direct triangular induction and the vanishing martingale give the deterministic limiting system on $[0,t]$. Earlier modes are identically zero, and $z_{j_0}(t)=e^{-j_0t/2}z_{j_0}(0)\ne0$. Its modulus separates the true law from Haar and heated clock against any rotations; the Gaussian law also separates by the diverging selected normalized amplitude. Thus every subsequence of diverging $E_4$ has a further subsequence either with bounded maximum amplitude (first argument), or with maximum tending to infinity (second and third arguments); all four distances converge to one on the full sequence.

## 4. Uniform conclusion, and exact limitation

For any sequence of dimensions and deterministic inputs, every subsequence has a further subsequence with $E_4$ bounded or tending to infinity. In the bounded branch the same reference coupling gives asymptotic equality of both physical and Gaussian distances from the corresponding fixed reference. In the divergent branch all distances tend to one. If the supremum of either absolute difference in (1) failed to tend to zero, a deterministic violating sequence would contradict this subsequence dichotomy. This establishes uniformity over every odd-dimensional deterministic source at the fixed time. The proof does not deliver a uniform rate for completely arbitrary sources, or a full comparison experiment between two simultaneously escaping arbitrary sources. It neither introduces random perturbations into the original deterministic BGS law nor recovers unheated local statistics. Its novelty relative to the critical moving theorem is removal of the fixed exponential envelope for the optimal full distinguishability problem by the fourth-energy dichotomy; the Gaussian law has exactly one common unknown angle throughout.

**Primary mathematical inputs.** Exact rational-character and first-column formulas, Casimir estimates and growing Haar--Gaussian coupling are verified in the cited critical moving-experiment proof (Johansson--Lambert Prop. 1.2, arXiv:2002.01879). The positive-matrix square-root estimate and martingale representation are proved explicitly above. None of these inputs is claimed novel.
