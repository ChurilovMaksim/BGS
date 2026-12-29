# Near-half-entropy Weyl uncertainty at true Heisenberg and arbitrarily late clocks, without trajectory averaging

Let \(U=U_N\) be the actual zero-twist fixed-\(\tau=10^{-80}\) propagator at odd \(N\ge3\), and take **one completely deterministic, possibly nonperiodic** chronological history
\[
 Y_0=I,\qquad Y_{t+1}=W_{b_t}U Y_t
\]
with arbitrary two-coordinate indigenous Weyl labels. In particular set every \(b_t=0\) for the actual unmarked powers. No averaging of the labels, phases or maps occurs. Use the genuine uniform short forward-word estimate: there exist system constants \(C,A,c>0\) with
\[
 \max_v|\operatorname{tr}_N(W_v^* S_j)|
       \le C e^{Aj}/N\quad(1\le j\le c\log N)                       \tag{1}
\]
for each genuine \(j\)-date forward subword with arbitrary inserted Weyls, where \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). This is the deterministic cubic-packet forward theorem (exact source 6eadee879a6d8694e857eea1db533ce7abba89076bed6e5730225c1f2dd83a88); the proof below does **not** apply long-time Egorov to \(Y_t\). Earlier TRACE1792 concerns algebraic escape of individual conjugated Weyls rather than the following simultaneous quantitative sparsity claim at arbitrary late dates.

In the Hilbert space of matrices with \(\langle B,C\rangle=N^{-1}\operatorname{Tr}(B^*C)\), let \(e_{t,v}=W_v^*Y_t\), all unit vectors. For any positive trace-one density \(\rho\) on this \(N^2\)-dimensional space put \(p_{t,v}=\langle e_{t,v},\rho e_{t,v}\rangle\). At every date \(\sum_vp_{t,v}=1\). For a pure test \(B\) with normalized HS norm one,
\(p_{t,v}=|\operatorname{tr}_N(B^*W_v^*Y_t)|^2\); the physical operator's ordinary Weyl distribution is \(B=I\). Let \(s_k(t)\) be the sum of the **largest \(k\)** values \(p_{t,v}\) at that individual date.

**Uniform late-window inequality.** Let \(I\) be *any* interval of at most \(L\le c\log N\) consecutive dates anywhere in the history. Whatever label subsets \(S_t\) are selected at the dates, even after inspecting the whole history and \(\rho\), write \(K=\sum_{t\in I}|S_t|\), \(\delta=C e^{AL}/N\). Then
\[
             \sum_{t\in I}\sum_{v\in S_t}p_{t,v}
                       \ \le\ 1+\delta\max(K-1,0).                  \tag{2}
\]
The synthesis map for **all** these labelled possibilities obeys the corresponding two-sided Gram estimate in (4) below. In particular
\[
               \sum_{t\in I}s_k(t)\le 1+\delta Lk.                  \tag{3}
\]
This is one bound on all selected labels jointly; no factor \(N^2\) arises from passing from a fixed label to the maximizing one. The state \(\rho\) is common to the dates, but (2) holds simultaneously for every such state.

**Heisenberg-scale consequence.** Choose any \(L=L_N\to\infty\), \(L=o(\log N)\), fixed \(A_1>A+1\), and \(k=\lfloor Ne^{-A_1L}\rfloor=N^{1-o(1)}\). On **every** interval of \(B\ge L\) consecutive dates, at Heisenberg size or arbitrarily later,
\[
  \frac1B\sum_t s_k(t)\le (1+o(1))\frac{\lceil B/L\rceil}{B}=O(1/L).
\]
Consequently on all but an \(O(L^{-1/2})\) fraction of those dates, the best \(k=N^{1-o(1)}\) Weyl coefficients collect at most \(L^{-1/2}=o(1)\) of the physical mass, and
\[
                     H(p_t)\ge (1-o(1))\log N .
\]
This is at least half the maximal entropy \(2\log N\), for the *actual* positive forward trajectory on density-one dates of each late interval, not a phase-annealed statement. An explicit choice is \(L=\lfloor\sqrt{\log N}\rfloor\). For any fixed \(\varepsilon>0\) one may instead take \(k=\lfloor N^{1-\varepsilon}\rfloor\) and sufficiently small \(L\asymp_\varepsilon\log N\). For any \(\eta>0\) there cannot be two dates with a Weyl coefficient of squared overlap \(>1/2+\eta\) in such a single \(L\)-window once \(N\) is large. Nothing asserts a particular Heisenberg date is nonexceptional.

## 1. The underlying near-orthogonal trajectory frames and their operational form

At each fixed \(t\), the \(e_{t,v}\) form an orthonormal basis by Weyl trace and right multiplication by a unitary. If \(s>t\), cyclicity of trace gives *exactly*, up to the raw Weyl product phase,
\[
  |\langle e_{t,v},e_{s,w}\rangle|
    =|\operatorname{tr}_N(W_v W_w^* Y_sY_t^*)|
    =|\operatorname{tr}_N(W_{v-w} S_{s-t})|,
 \qquad S_{s-t}=(W_{b_{s-1}}U)\cdots(W_{b_t}U).
\]
Here the entire long common right history cancels **before** the short-time estimate is invoked. Thus distinct dates within \(I\) have every cross entry bounded by \(\delta\), uniformly even for a nonstationary schedule. At fixed date distinct labels have zero overlap. For the column map \(J\) sending the standard orthonormal vectors indexed by \((t,v)\), \(v\in S_t\), to these unit vectors, the Hermitian Gram has
\[
               \|J^*J-I\|_{\rm op}\le \delta\max(K-1,0).           \tag{4}
\]
This follows from its row-sum bound, or by \(2|a_i a_j|\le |a_i|^2+|a_j|^2\) in the off-diagonal quadratic form. For \(K=0\) all claims are vacuous. Now \(\sum_{t,v} p_{t,v}=\operatorname{Tr}(\rho JJ^*)\le\|J^*J\|\) on the selected set, proving (2); selecting top \(k\) proves (3). For a bank of at most \(D_N\) candidate density tests from which the test itself may vary after seeing each date, just add the uniform budgets, giving \(D_N(1+\delta Lk)\); the same density-one conclusion of vanishing captured mass remains if \(D_N=o(L)\), using a correspondingly adjusted Markov threshold. This does not allow an unbounded table of date-dependent tests for free.

Partition a long interval into at most \(\lceil B/L\rceil\) blocks. For the above \(k,L\), \(\delta Lk=o(1)\), giving the asserted average and Markov bound. Outside the top \(k\), every individual probability is at most \(1/k\); thus the entropy contribution from those labels is at least \((1-s_k(t))\log k\). For \(B=I\) as test operator this also says that at those dates the least squared error of approximating **the unitary itself** in normalized HS norm by any arbitrary linear combination of at most \(k\) Weyls is \(1-s_k(t)=1-o(1)\), by orthogonal projection. It is not a bound for one specified trace at every date or an evaluation of the canonical pair statistic.

There is an operationally coherent statement in dimension \(N^2\). The vectors \(e_{t,v}\) are precisely the normalized vectorizations obtained on a single maximally entangled input after applying \(W_v^*Y_t\) on its physical side (take a fixed vectorization convention). If \(\alpha=\delta(K-1)<1\), the polar isometry \(\widetilde J=J(J^*J)^{-1/2}\) satisfies
\[
    \|J-\widetilde J\|\le\alpha/(1+\sqrt{1-\alpha}).
\]
It follows from the singular values in \([\sqrt{1-\alpha},\sqrt{1+\alpha}]\). The same one fixed measurement in this polar frame therefore distinguishes all the specified \((t,v)\) possibilities with worst-case error at most \(\|J-\widetilde J\|^2\), and arbitrary coherent superpositions have the corresponding synthesis norm error. The map \(J\) describes the actual channel Choi vectors; the isometry is a comparison/measurement, not an edited forward propagator. This is a labelled **operator-space** code on a late block, distinct from wandering isometries inside the original one-state Hilbert space or powers of a fixed periodic monodromy.

## 2. Why the exponent one cannot be improved for all detectors using only the short forward premise

There is a sharp conventional counterexample even with the *same* raw Weyl bases and the bare hyperbolic cat chronology. This is not a counterexample to stronger future statements about the **kicked** map or about its particular test \(B=I\). Put \(N=41^n\) and replace \(U\) by its bare \(M\). Any marked bare \(j\)-word equals a scalar times \(W_aM^j\). The squared trace of a Weyl times \(M^j\) is at most \(|\ker(C^j-I\bmod N)|\) by the exact adjoint fixed-label character sum; this is at most \(|\det_{\mathbb Z}(C^j-I)|\le C e^{Aj}\) by integral Smith normal form. Thus (1) holds, uniformly over all labels and all bare forward subwords.

Choose \(r^2=2\bmod N\), possible since \(17^2=2\bmod41\) and its derivative \(34\) is a unit (lift the quadratic one digit at a time). The primitive Lagrangian line \(\Lambda=\langle(r,1)\rangle\) of size \(N\) is invariant under \(C=(3,4;2,3)\), since \(C(r,1)=(2r+3)(r,1)\), with \(2r+3\) invertible (its norm in the quadratic algebra is one). Raw Weyls multiply on this line with trivial cocycle. Consequently \(P=N^{-1}\sum_{v\in\Lambda}W_v\) is an orthogonal projection of trace one; bare covariance gives \(M P M^*=P\). The test matrix \(B=\sqrt N P\) has normalized HS norm one. On the unmarked bare trajectory \(Y_t=M^t\) the unique state of that line is a bare eigenvector, and
\[
        |\operatorname{tr}_N(B^*W_v^*M^t)|^2
                         =N^{-1}\mathbf1_{v\in\Lambda}
\]
for every \(t\), since \(\operatorname{Tr}(P W_v^*)=\mathbf1_{v\in\Lambda}\). Its entropy equals exactly \(\log N\) at all dates despite the same short-time premise. Thus improving the generic half-entropy or replacing \(N^{1-o(1)}\) by a uniformly larger power of \(N\) requires genuine new input beyond (1) plus the Weyl/forward frame structure. No lower bound on \(\sum_{v\in S}p_{t,v}\) for the literal kicked map is inferred from this bare example.
