# The exact short-match transport profile and escape of the entire native Cartan transport flux

**Registry:** BGS-TRACE-1890. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Prospective TRACE-1890, necessary consequences of the unchanged literal weak-law target.** Here \(X_N\) is the true pinned one-body spectrum of \(U_N=e^{iN10^{-80}A_N}M_N\), zero characteristic, \(N=41^n\). Labels are always counted with multiplicity, and the sole physical randomization is the same uniform common spatial origin. The reference \(Y_N=M_N\) is the exact bare spectrum; the hypotheses in this note are conditional on weak convergence of \(X_N\) to Sine₂, which is not established. These necessary conditions address distinct parts of transport not visible even from divergence of mean unfolded \(W_1\) (TRACE-1884).

## 1. Conditional sharp minimal short-match profile

Let \(D=41/5\), \(T_n=N/D=5\cdot41^{n-1}\), and \(y_j=y_0+jD\) for \(0\le j<T_n\) on the unfolded circle of length \(N\). By the actual bare clock decomposition (TRACE-1458, TRACE-1867), every bare label is located at a tooth; its multiplicity is
\[
 m_j=8\big(1+\min(v_{41}(j),n-1)\big)+1_{\{j=0\}},\qquad v_{41}(0)=+\infty .
\]
This follows because the bare clocks have pitches \(D41^r\) for \(0\le r<n\), eight copies of each, plus one common-phase singleton. The common phase \(y_0\) is allowed to be moving with \(N\). Write \(G\) for the nonnegative integer geometric variable
\[
 \Pr(G=g)=40/41^{g+1},\qquad M_G=8(1+G),\qquad \mathbb E M_G=D.
\]
Let \(C_L\) be the length-\(L\) count of unit-intensity Sine₂. The symbol \(G\) here is a **reference sampling of the deterministic bare multiplicity frequencies**, independent of \(C_L\) in the formula, not a random relabeling of the actual spectrum.

For any radius \(R\ge0\), define
\[
 q_N(R)=\inf_{\text{all N-label matchings }Y_N\to X_N}
        \frac1N\#\{i:\operatorname{dist}_{\mathbb T_N}(y_i,x_i)>R\}.
\]
Suppose the full native random-origin laws converge weakly to Sine₂. Then
\[
 \boxed{\quad \liminf_{n\to\infty}q_N(R)\ \ge\
 Q(R):=\frac1D\mathbb E[(M_G-C_{2R})_+].\quad}              \tag{1}
\]
For \(0\le R\le D/2\), this is an **exact limit**, including at \(R=D/2\). For all \(g\ge0\) it yields the rational explicit lower bound
\[
 Q(R)\ge\frac{41^{-g}}{D}(8g+D-2R)_+ .                     \tag{2}
\]
In particular the conditional limiting minimum fraction of labels displaced more than 4.1 satisfies \(Q(D/2)\ge40/1681>.02379\), despite the neighborhoods of radius 4.1 covering the entire circle. For smaller \(R\), \(Q(R)\ge1-2R/D\). For every fixed finite \(R\), (2) is strictly positive by choosing \(g\) sufficiently large. Formula (1) is about an infimum separately at each radius, not a claim that one matching simultaneously optimizes all thresholds.

**Exact matching combinatorics.** For a fixed finite \(N\), let \(c_j(R)\) count true labels in the closed \(R\)-neighborhood of tooth \(y_j\). Short matches sourced from that tooth number at most \(\min(m_j,c_j(R))\), regardless of overlaps. Hence
\[
 q_N(R)\ge1-\frac1N\sum_j\min(m_j,c_j(R)).
\]
For \(0\le R<D/2\) the neighborhoods are disjoint, so independently match exactly that many pairs per tooth and then arbitrarily match the remaining labels. No conflicting use of a target is possible, and every remaining pair is long (otherwise it could increase the maximum already attained). This proves equality for these radii. At \(R=D/2\) half-open adjacent tooth cells give the matching lower construction; closed cells give the matching upper bound, and the tie issue is treated below.

**Transfer of bare-marked microscopic counts.** Fix an integer \(h\ge1\). For \(n\ge h+2\), the fractions of teeth with \(v_{41}(j)=g<h\) are exactly \(40/41^{g+1}\). The normalized total bare multiplicity in the remaining teeth is exactly
\[
 \frac1{T_n}\sum_{v_{41}(j)\ge h}m_j=(8h+D)41^{-h}.
\]
To see this, for each clock level \(r\) count divisibility by \(41^{\max(r,h)}\). Summing levels and adding \(1/T_n\) from the singleton gives the same geometric tail as the unbounded \(G\). Thus the error in the truncated matching success probability from the bad valuation set is uniformly at most \(D^{-1}(8h+D)41^{-h}\), regardless of native overcrowding.

Fix a particular \(g<h\). Its teeth are the disjoint union of 40 residue classes \(j=41^g a\bmod 41^{g+1}\), \(1\le a\le40\). Each class is the set of starts with a fixed spacing \(D41^{g+1}\), an integer number of spacings fitting the exact circumference for all \(n\ge g+2\). The already proved bounded-pitch uniform phase-conditioning theorem TRACE-1550 (stationary Sine₂ is mixing under every nonzero translation) states that weak convergence under a uniform continuous origin implies weak convergence also at every prescribed lattice offset, including these moving offsets, for this fixed pitch. This is crucial: replacing these exact discrete samples by an ordinary continuous average by fiat would not give the result. The bounded observable \(\min(8(g+1),C_{[-R,R]})\) converges in expectation, since Sine₂ almost surely avoids the deterministic endpoints. The same holds for half-open intervals. At \(R=D/2\) the possible discrepancy from boundary labels is bounded by the fixed multiplicity times the indicator that there is an atom at an endpoint, whose probability tends to zero by the same convergence (the closed set of point measures with an atom at a prescribed location has zero Sine probability). At \(R=0\) use the singleton endpoint count itself; the bounded test has limit zero.

Sum over the finitely many residues and \(g<h\), then send \(h\to\infty\) using the uniform tail bound. This proves convergence of the matching success sum to \(D^{-1}\sum_{g\ge0}\Pr(G=g)\mathbb E\min(8(g+1),C_{2R})\), for both endpoint conventions. Since \(\mathbb EM_G=D\), its complement is (1), with the exact half-pitch assertion by squeezing. Independence in this expression is simply the invariant limiting reference law shared by every finite bare residue class. No native count UI or moment convergence for unbounded functions was needed.

Finally, on \(G\ge g\), the mean multiplicity conditional on this event is \(8g+D\) by the geometric memoryless law. The other count has mean \(2R\). Jensen's inequality for the positive part (or just its nonnegative linear bound) yields (2). The explicit half-pitch value uses \(g=1\). As one consequence any sequence of native label matchings must have a positive limiting lower fraction of shifts exceeding each fixed \(R\); in particular not even \(d_i\to0\) in label probability is compatible with the target. For large \(R\) this quantitative lower profile alone does not force the diverging first moment; the next theorem does considerably more.

## 2. Escape of the whole signed transport primitive, not merely divergence of its first moment

Let \(f_X(t),f_Y(t)\) be periodic distributional primitives of \(\sum_{x\in X_N}\delta_x-dt\) and \(\sum_{y\in Y_N}\delta_y-dt\); their additive constants are arbitrary. Put \(F_N=f_X-f_Y\). Under full native weak Sine₂,
\[
 \boxed{\qquad
 \lim_{n\to\infty}\ \sup_{c\in\mathbb R}
       \Pr_T(|F_N(T)-c|\le R)=0
 \quad\text{for every fixed }R<\infty .
 \qquad}                                                   \tag{3}
\]
Equivalently **no moving centering** makes even a fixed positive fraction of the signed transport primitive fit in any fixed bounded interval. This is stronger than failure of tightness and stronger than divergence of all mean-absolute costs. It uses no uniform count moments beyond distributional weak convergence. It still holds if instead the full common-origin law of any sequence of mixtures of unitaries at rank distance at most a fixed \(p\) from \(U_N\) tends to Sine₂: then count differences from the true native pin are at most \(p\), so the proof below merely changes one threshold by \(p\).

Recall from TRACE-1884 the exact bare resonance
\[
 L_j=D41^j,\qquad
 \mathbb E_T|C_Y((T,T+L_j])-L_j|=16/41\quad(n\ge j+2).       \tag{4}
\]
The centered count at any difference length \(L_j-L_i>0\), evaluated at the origin shifted by \(L_i\), is the difference of the two centered counts at the same origin. Thus its absolute first moment is at most \(32/41\), uniformly whenever you fix \(i<j\) before \(n\to\infty\). No independence of bare phases is used.

For Sine₂ at length \(b\), variance \(\sigma_b^2=\pi^{-2}\log b+O(1)\) as \(b\to\infty\) (TRACE-1884, or the direct square-sinc integral). The count, by its Fredholm probability generating function, is a sum of independent Bernoulli variables with interval-compression eigenvalues \(\lambda_i\). Hence its characteristic function satisfies
\[
 |\chi_b(t)|=\prod_i\sqrt{1-4\lambda_i(1-\lambda_i)\sin^2(t/2)}
      \le e^{-2\sigma_b^2\sin^2(t/2)}.
\]
Fourier inversion for this integer-valued count and \(\sin(|t|/2)\ge |t|/\pi\) on \([-\pi,\pi]\) give the **uniform point anti-concentration**
\[
 \sup_{k\in\mathbb Z}\Pr(C_b=k)
 \le\frac{\sqrt\pi}{2\sqrt2\,\sigma_b}\le\frac1{\sigma_b}.     \tag{5}
\]
This estimate is valid also for the count shifted by any real center; the infinite product is justified by \(\sum\lambda_i=b<\infty\). It avoids any unproved local central limit theorem.

Fix an integer \(M\ge2\) and \(M\) distinct resonance shifts \(t_j=L_{J+j}\), \(0\le j<M\), where \(J\) will be chosen large but fixed before \(n\to\infty\). For each pair \(i<j\), set \(b_{ij}=t_j-t_i\). The event \(|F_N(T+t_j)-F_N(T+t_i)|\le2R\) implies either the bare centered count over this interval has modulus \(>A\), or the perturbed native centered count has modulus at most \(2R+A+p\), where \(p=0\) in the native-only case. This uses the rank-budget interlacing from TRACE-1884. Average over the mixture if present with the same T. Markov's inequality, (4), fixed-window weak convergence and (5) imply
\[
 \limsup_{n\to\infty}\Pr(|F_N(T+t_j)-F_N(T+t_i)|\le2R)
 \le\frac{32}{41A}+\frac{4R+2A+2p+2}{\sigma_{b_{ij}}}.      \tag{6}
\]
For any tolerance \(\epsilon>0\), choose a sufficiently large fixed \(A\), then a sufficiently large fixed \(J\) so every pair-specific bound is below \(\epsilon\). There is no simultaneous growing-window inference: the number of shifts and all their lengths are now fixed.

For arbitrary, possibly moving \(c=c_N\), let \(S(T)\) be the number of these \(M\) shifted values of \(F_N\) lying in \([c-R,c+R]\), and \(p_N(c)\) the unshifted interval probability. Stationary integration in \(T\) gives \(\mathbb ES=Mp_N(c)\). The joint event for each pair of values implies the event in (6). Thus, uniformly in \(c\), Jensen yields
\[
 (Mp_N(c))^2\le\mathbb ES^2\le Mp_N(c)+M(M-1)\epsilon_N,
\]
where \(\limsup_N\epsilon_N\le\epsilon\) and \(\epsilon_N\) is independent of \(c\). In particular
\[
 \limsup_N\sup_c p_N(c)\le1/M+\sqrt\epsilon .
\]
We may make \(\epsilon\) arbitrarily small for each fixed \(M\), then \(M\) arbitrarily large; this proves (3). The proof provides finite bounded count diagnostics if a positive concentration mass were observed at arbitrarily large levels: choose these finitely many test lengths and (6) must fail for at least one pair. This is about full local spectral weak law, not just the canonical scalar.

## 3. Geometric consequence for EVERY actual transport matching: typical long-path crossings diverge

For any mass-preserving matching, draw each oriented shortest circle arc from bare to true label (choose either sign on a tie); let \(J_N(t)\) be the signed number of matching arcs passing \(t\), and \(B_N(t)\) the unsigned number. With half-open arc conventions the distributional derivative is \(J_N'=\sum_{y\in Y_N}\delta_y-\sum_{x\in X_N}\delta_x=-F_N'\). Therefore \(J_N=-F_N+c\) exactly for some additive constant, possibly depending arbitrarily on the matching. Since \(B_N\ge|J_N|\), (3) implies \(B_N(T)\to+\infty\) in probability for **every** sequence of matching choices, uniformly over them. This is not a statement that each individual displacement must diverge.

More strongly, for every fixed \(R_0<\infty\), let \(B_N^{>R_0}(t)\) count just the arcs of length \(>R_0\). The short arcs crossing \(t\) must source at a bare label within \(R_0\) of \(t\); hence
\[
 B_N^{\le R_0}(t)\le C_Y([t-R_0,t+R_0]),
 \quad \mathbb E_T B_N^{\le R_0}(T)\le 2R_0 .
\]
This family is uniformly tight by Markov, even without any independence across arcs. For any fixed \(K,H\), \(\Pr(B_N^{>R_0}\le K)\le\Pr(B_N\le K+H)+2R_0/H\). First send \(N\to\infty\) using (3), then \(H\to\infty\). Thus typical crossing number of even the long arcs diverges in probability, for every fixed cutoff.

This rules out an explanation of the full weak law by a transport whose long corrections intersect only boundedly many labels at a typical spatial origin. It allows heavy-tailed label displacements and does not claim that no growing sublogarithmic transport cutoff (TRACE-1867) can work. Actual unconditional bounds on (3) or on these long-path counts are NOT supplied here; their failure on an infinite subsequence would now be a concrete bounded-observable obstruction to native weak Sine₂.
