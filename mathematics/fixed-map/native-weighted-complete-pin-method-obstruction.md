# Positive marked complete-channel no-gain at growing degree, and native orbit-cluster entropy

**Companion to BGS-TRACE-1797.** All nonnegative marks growing-degree no-gain; geometric collision-to-pin optimization and actual same-deck sparse-calendar cyclic innovation entropy obstruction. Not arbitrary signed marks or lower bound on actual matrix distance.

**Theorem.** For any finite family of actual compatible return unitaries $V_x\in U(N)$ (any clock, any physical strength), any nonnegative normalized marks $p_x$ with a designated pin $p_*>0$, and any positive balanced degree $r$, let
\[
 \Phi=\sum_x p_x\,\operatorname{Ad}(V_x^{\otimes r}),\qquad
 \Pi=\int_{U(N)}\operatorname{Ad}(V^{\otimes r})\,dV,\qquad
 a=a_{N,r}=\operatorname{Tr}\Pi .
\]
The complete superoperator trace norm is unnormalized. For any correct upper bound $E\ge\|\Phi-\Pi\|_1$, the numerical pin upper bound produced by trace duality and atom positivity,
\[
 |\operatorname{Tr}V_*|^2\le B:=((a+E)/p_*)^{1/r},
\]
necessarily satisfies
\[
 \boxed{B\ge N\,a_{N,r}^{1/(2r)}.}                         \tag{1}
\]
Hence along $N\to\infty$ and $r=r_N\to\infty$, the numerical certificate $B/N\ge\sqrt{\min(r,N)/e}$ diverges. **No nonnegative weighting of this complete-channel trace-norm estimate gives an $O(N)$ numerical pinned intensity upper bound at growing degree**. This includes arbitrary marks concentrated on a cluster, not just uniform sampling. It does not rule out fixed degree with advantageous marks, actual scalar estimates, or a more informative nonlinear operator readout.

*Proof.* The actual balanced representation is unitary and fixes Haar invariants pointwise. Thus $\Phi-\Pi$ acts by zero on the invariant space, and contracts on its orthogonal complement. Its singular values lie in $[0,1]$, giving
\[
 E\ge\|\Phi-\Pi\|_1\ge\|\Phi-\Pi\|_{\rm HS}^2
  =\sum_{x,y}p_xp_y|\operatorname{Tr}(V_x^*V_y)|^{2r}-a
  \ge N^{2r}\sum_x p_x^2-a .
\]
Every pair contributes nonnegatively. Consequently $a+E\ge\max(a,N^{2r}p_*^2)$. Dividing by $p_*>0$ and applying the geometric-mean lower bound to the maximum proves (1).

For $r\le N$, Schur–Weyl gives $a=r!$ exactly, so the ratio in (1) is at least $(r/e)^{1/2}$ by the elementary factorial bound. For $r>N$, the sequence $a_{N,r}^{1/r}=(\mathbb E_{\rm Haar}|\operatorname{Tr}V|^{2r})^{1/r}$ is nondecreasing by the probability-space $L^p$ inequality. Evaluating at degree $N$ yields $(N/e)^{1/2}$ as the lower ratio in (1). Thus all growing degrees, including degrees much larger than $N^2$, are excluded. The same proof holds without a bound on the number of mark atoms.

If exactly $\Delta\ge2$ atoms are permitted (zero weights allowed), the minimal possible order-two collision-to-pin ratio is
\[
 \min_{p} {\sum_xp_x^2\over p_*}={2\over\sqrt\Delta+1}.
                                                              \tag{2}
\]
Indeed for fixed pin weight $p=p_*$, Cauchy–Schwarz minimizes the other squares at equal weights $(1-p)/(\Delta-1)$. The ratio becomes $(\Delta p+p^{-1}-2)/(\Delta-1)$, minimized by $p=\Delta^{-1/2}$ from arithmetic-geometric mean or differentiation. Equality is attained by these weights. Uniform weights have ratio one, so (2) quantifies the *possible* entropy gain in this particular frame term, while (1) proves that no choice makes the combined Haar-rank and frame terms sufficient at growing degree. This formula does not assert that the actual off-diagonal frame potential also reaches its diagonal lower bound. At $\Delta=1$ the ratio is one, also the continuous value of (2).

The finite frame-potential identity is classical (see the already used Gross–Audenaert–Eisert and Roberts–Yoshida attribution in F11); the new conclusion is the optimization over the actual *designated pin weight* in the trace-duality bound. No claim is made that the generic frame-potential identity itself is new.

## Native orbit-cluster entropy and the limitation of geometric locking

We now specialize to the genuine same-deck affine fibre of the native cat in F11 at integer clock $m\ge1$. Let $R_0=T^T$, $\lambda=3+2\sqrt2$, $H=\log\lambda$, and
\[
 \mathcal F_h=\{x\in\mathbb T^2:(R_0^m-I)x=h/N\pmod{\mathbb Z^2}\}.
\]
Each fibre has exactly $\Delta_m=\lambda^m+\lambda^{-m}-2$ points. For a fixed genuine reference $x_*\in\mathcal F_h$ and another point $x$, the difference $y=x-x_*$ belongs to $\mathrm{Fix}(R_0^m)$ exactly. Choose centered representatives $y_j\in[-1/2,1/2)^2$ of $R_0^jy$, $0\le j<m$, extended periodically. Define $n_j=y_{j+1}-R_0y_j\in\mathbb Z^2$. Then $\|n_j\|_\infty\le(1+\|R_0\|_\infty)/2=4$, so there are at most 81 possible innovations including zero, independent of $N,m,h$. Each cyclic array of innovations determines at most one $y_0$, because iteration gives
\[
 (I-R_0^m)y_0=\sum_{j=0}^{m-1}R_0^{m-1-j}n_j
\]
and the matrix on the left is invertible over $\mathbb R$. For fixed $0<\delta<1/8$, a zero innovation is forced whenever both $\|y_j\|_\infty,\|y_{j+1}\|_\infty\le\delta$, since then $\|n_j\|_\infty\le8\delta<1$.

It follows that the number of members of the genuine same-deck fibre that differ from $x_*$ by more than $\delta$ at at most $\ell$ dates is bounded by
\[
 K_{m,\ell}\le\sum_{j=0}^{\min(2\ell,m)}{m\choose j}80^j.      \tag{3}
\]
The count is independent of the reference and the deck. For $\ell=o(m)$, $\log K_{m,\ell}=o(m)$: use $\binom mj\le(em/j)^j$ and monotonicity of $j\log(80em/j)$ for $0<j\le m$, with the case $\ell=0$ giving $K=1$. At Heisenberg $m\asymp N$, any such cluster has uniform-fibre mass at most $\exp(-Hm+o(N))$. Thus even if every return in this cluster were proved to have pin-sized positive intensity, the entropy gain in the linear-degree positive moment method is at most $o(N)$: the remaining factor is at least $Hm-o(N)$, not $o(N)$. This is a rigorous upper count for the actual native grid, not a surrogate distribution or an asserted exact cardinality.

There is also a direct all-strength exclusion for the ordinary Duhamel *sufficient locking test*. In the true full-cover same-deck variable, F11 §1 telescopes real unitary factors to
\[
 \|B_m(x)W_{Jh}-B_m(x_*)W_{Jh}\|
 \le C|\beta|\sum_{j=0}^{m-1}\|y_j\|_\infty .
\]
Every nontrivial $y$ has some separated date with $\|y_j\|_\infty>\delta$ by the $\ell=0$ case of (3). Therefore for fixed physical $\tau>0$, $\beta=N\tau\to\infty$, the test $|\beta|\sum_j\|y_j\|_\infty=o(1)$ permits only the reference itself, eventually. For a reference with trace $O(\sqrt N)$, an operator-norm certificate $\|V-W\|=O(N^{-1/2})$ suffices for a trace difference $O(\sqrt N)$, since $|\operatorname{Tr}V-\operatorname{Tr}W|\le N\|V-W\|$. A certificate $o(N^{-1/2})$ suffices for a squared-intensity difference $o(N)$. These are sufficient requirements on this particular Duhamel upper-certificate route, not necessary conditions for actual scalar trace or intensity agreement. This test's failure is **not** a lower bound on the actual matrix difference: long noncommutative products can exhibit cancellations, and no global impossibility of native pin locking is claimed. In the triangular weak corridor F11 allows genuine polynomial-mesh clusters and a central-word reduction, but at fixed $\tau$ this derivative certificate cannot supply exponentially many matched returns.

For comparison, earlier F11's two-ended radius $\kappa\lambda^{-m/2}$ has at most $C(1+\kappa)^2$ actual same-deck points by uniform compatible mesh separation, and the changing middle word has length $O(\log(\kappa)+\log N)$ if its discarded tail is made inverse-power small. For subexponential $\kappa=e^{o(m)}$, this likewise yields only subexponential mass gain. The general cyclic innovation estimate (3) does not assume a single middle excursion or proximity at the initial date; it permits arbitrary sparse exceptional calendars. For a family defined by this separation-calendar budget, an exponential-scale cardinality gain along a subsequence requires a positive density of allowed separated dates along that subsequence; this is not sufficient. Alternatively, a different readout using actual noncommutative cancellation would have to be established. Neither follows from near-identity outer-word locking or a geometric derivative upper estimate alone.

This companion uses the actual same-closing-deck orbit geometry; it does not identify all physical characteristics in an initial twist neighborhood with one deck. The general weighting obstruction (1) is independent of that restriction.
