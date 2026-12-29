# Sharp Abel energy from an arbitrary harmonic prefix, and the native static determinant

**Registry:** BGS-TRACE-1846. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

Let $N\ge2$ angles $x_a\in\mathbb R/\mathbb Z$ be given, $p_m=\sum_{a=1}^N e(mx_a)$, $e(t)=e^{2\pi i t}$. For $1\le K\le N$ integer and fixed $\theta>0$ define
\[
 P_K=\sum_{1\le m<K}|p_m|^2/m,\qquad E_\theta=\sum_{m\ge1}e^{-\theta m/N}|p_m|^2/m.
\]
All assertions before the final section hold for arbitrary angles, including multiplicity. There exist absolute constants in the elementary bounds below and constants allowed to depend on $\theta$ in the following estimates:
\[
 c_\theta(N+P_K)\le E_\theta\le P_K+C_\theta\log(1+N/K)(N^2/K+P_K).\tag{1}
\]
The price for missing frequencies is sharp, even under simplicity and a perfectly vanishing prefix:
\[
 \sup_{\substack{x_a\text{ all distinct}\\p_1=\cdots=p_{K-1}=0}} E_\theta
 \asymp_\theta (N^2/K)\log(1+N/K),\qquad 1\le K\le N.\tag{2}
\]
In particular, for **every** fixed $0<\beta\le1$, with $K=\lceil\beta N\rceil$,
\[
 E_\theta\asymp_{\beta,\theta}N+\sum_{1\le m<\beta N}|p_m|^2/m .\tag{3}
\]
The constants are independent of the angles and $N$. Thus bounded normalized energy is equivalent to an order-$N$ prefix terminating at any fixed positive fraction of Heisenberg time. One cannot replace that fraction by a vanishing fraction using only the prefix: even exact zeros permit the factor $(N/K)\log(1+N/K)$ after division by $N$. The latter comparison is not a counterexample for the literal fixed kick or its exact generally nonzero low traces.

## Positive lower floor and control of the unobserved harmonic tail

Use the nonnegative Fejér kernel $F_J(t)=J^{-1}|\sum_{l=0}^{J-1}e(lt)|^2=\sum_{|m|<J}(1-|m|/J)e(mt)$. With $J=2N$, positivity and the $N$ diagonal terms show
\[
 N^2+2\sum_{1\le m<2N}(1-m/(2N))|p_m|^2\ge 2N^2.
\]
The preceding inequality gives an unweighted positive-frequency sum at least $N^2/2$. On these frequencies $e^{-\theta m/N}/m\ge e^{-2\theta}/(2N)$, hence $E_\theta\ge e^{-2\theta}N/4$. Also $E_\theta\ge e^{-\theta}P_K$, since $m<K\le N$. Summing these two lower bounds with weight $1/2$ gives the first inequality of (1). In particular the unweighted Abel logarithm of the full adjoint has a universal positive order-$N$ floor, without simplicity or gap assumptions.

Partition the circle into $K$ equal half-open cells, with occupancies $n_t$, and set $Q_K=\sum_t n_t^2$. If $K\ge8$, put $J=\lfloor K/4\rfloor\ge K/8$. For points in the same cell, $J\|x_a-x_b\|_{\mathbb T}\le1/4$ and $F_J(x_a-x_b)\ge (4/\pi^2)J$ (include the value at zero by continuity). All other pairs contribute nonnegatively. Consequently
\[
 Q_K\le {C\over J}\left[N^2+2\sum_{1\le m<J}|p_m|^2\right]
 \le C(N^2/K+P_K).\tag{4}
\]
For $K<8$ the same follows from $Q_K\le N^2$ by increasing the absolute constant.

For *every* integer starting frequency $M$, choose $b=M+\lfloor K/2\rfloor$. On $M\le m<M+K$ the window $(1-|m-b|/(2K))_+$ is $\ge1/2$. Doubling it majorizes the unweighted sum. The full weighted frequency sum equals the quadratic form with kernel $e(b(x_a-x_l))F_{2K}(x_a-x_l)$. The frequency-side sum is real nonnegative, so the pair-side triangle inequality bounds it using the absolute kernel; the modulation has unit modulus. This avoids any assumption of positivity of the modulated point-pair kernel. Since $F_{2K}(u)\le C K/(1+K^2\|u\|_{\mathbb T}^2)$, one obtains
\[
 \sum_{M\le m<M+K}|p_m|^2\le C K\sum_{t,s}{n_t n_s\over 1+d_K(t,s)^2}\le C K Q_K.\tag{5}
\]
Here $d_K$ is cyclic distance between cell indices; the actual scaled point distance is at least $(d_K-1)_+$, and the kernel has uniformly bounded row sums. The last inequality follows from $2n_t n_s\le n_t^2+n_s^2$. This works at *all* carrier frequencies, without any condition on phase or near collisions.

Apply (5) with $M=jK$, $j\ge1$. On this block the Abel weight is at most $e^{-\theta jK/N}/(jK)$. Thus the entire tail is at most
\[
 C Q_K\sum_{j\ge1}e^{-\theta jK/N}/j=-C Q_K\log(1-e^{-\theta K/N})
 \le C_\theta Q_K\log(1+N/K).
\]
The last comparison follows, for $0<t=K/N\le1$, from $1-e^{-\theta t}\ge (1-e^{-\theta})t$ and $\log(1+1/t)\ge\log2$. Equations (4) and (5) prove (1). Taking $K=\lceil\beta N\rceil$ gives $m<K$ exactly when the integer $m<\beta N$; then $N^2/K\le N/\beta$ and $\log(1+N/K)\le\log(1+1/\beta)$. This proves (3) including its strict cutoff. The fine-bin UI consequence of a bounded prefix follows from the separate dyadic overcrowding theorem; no converse from UI is implied.

## Sharp zero-prefix simple comparators for all $N,K$

Write $N=qK+s$, $0\le s<K$. If $q=1$, take the simple $N$-clock. Its low traces vanish and $E_\theta=-N\log(1-e^{-\theta})$, comparable to the claimed order since $N/K<2$ (also covers $K=N$).

If $q\ge2$, take the union of $q-1$ rotated regular $K$-clocks and one rotated regular $(K+s)$-clock. Choose all rotations in the interval $(0,1/(100N))$ of circle units, avoiding the finitely many coincident angles sequentially; this makes all points distinct. Every $p_m$ vanishes for $1\le m<K$. For $m=jK$, $1\le j\le q$, each contributing component clock has coefficient equal to its size times $e(m\alpha)$ for its own rotation $\alpha$. Since $m\le N$, all these vectors have real part at least half their size; even accidental multiples of $K+s$ can only help this bound. Hence $|p_{jK}|\ge(q-1)K/2\ge N/6$. Summing these terms gives
\[
 E_\theta\ge {e^{-\theta}N^2\over36K}\sum_{j=1}^q1/j\ge c_\theta(N^2/K)\log(1+N/K).
\]
Together with (1), this proves (2). The bound is compatible with macroscopic equidistribution whenever $K\to\infty$: each component clock has discrepancy $O(1/K)$ and so does their convex mixture. A common rotation can enforce any prescribed determinant without changing the vanished traces or this energy. No simple finite clock produces exact zero energy; the floor term above is essential.

## Native consequence and exact provenance boundary

At the real carrier $\eta=1$ (zero carrier angle) on the $N=41^n$ tower, let $\mathcal Q=\operatorname{Ad} U$, $Q=\mathcal Q|_{I^\perp}$, and $W$ be the native unitary **static** exterior from TRACE-1548 (not the broad hard monitor). For $r=e^{-\theta/N}$ the full determinant is positive real, since eigenvalue differences pair conjugately and real unit eigenvalues contribute positive factors. Absolute convergence gives $E_\theta=-\log\det(I-r\mathcal Q)$. From TRACE-1548 (6), (9) on the real radius, and its bound for $\log|\det(I-A)|$, uniformly for each fixed $\theta>0$,
\[
 -\log|\det(I-rW)|=E_\theta+O_\theta(N/\log N)
 =E_\theta\big(1+O_\theta(1/\log N)\big).\tag{6}
\]
Indeed $\det(I-r\mathcal Q)=(1-r)\det(I-rQ)$, $F(r)=\det(I-A)\det(I-rW)/\det(I-rQ)$, $\log|F(r)|=O_\theta(N/\log N)$, and $|\log|\det(I-A)||=O(N^{1-\epsilon})$. The rank-one scalar costs only $O_\theta(\log N)$. The multiplicative statement and eventual positivity of the **negative log modulus** on the left follow from the universal floor, not from positivity of a generic exterior trace series. At this specific real carrier, one may additionally drop the modulus: the antiunitary involution $X\mapsto X^*$ commutes with $\operatorname{Ad}U$, its centered diagonal splitting, the inverse $(I-A)^{-1}$ and hence $W=D+C(I-A)^{-1}B$. Thus nonreal eigenvalues of unitary $W$ occur in conjugate pairs with equal multiplicity, and the factors $1-r$ and $1+r$ from its real eigenvalues are positive. No such assertion is used at a rotated carrier.

Consequently the finite static exterior determinant is a *necessary and sufficient* positive test for a bounded normalized prefix at any fixed fraction $\beta>0$ up to Heisenberg time, simultaneously for every fixed $\theta>0$. It is a **sufficient**, not necessary, test for Palm UI, and there is no assertion of the missing native $O(N)$ estimate, of its constant, or of a full BGS limit. Fejér kernels, frequency-window large-sieve estimates and the log series are standard; the native consequence specifically uses TRACE-1548. The equal-clock comparators establish the sharp deterioration, not any lower bound for the true native dynamics beyond the universal order-$N$ floor.
