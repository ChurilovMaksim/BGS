# Local loss of phase information for native signed offset records

**Registry:** BGS-TRACE-2007. This note uses the analytic gaps of TRACE-1964/2002, not their finite test cases. Its new assertions are the total-variation (all readouts simultaneously) estimates (5), (9), and the native signed conditional consequence (10). The finite verification addresses constituent identities only.

## 1. Literal chronology and the observed relation

Use the unchanged fixed map, coupling and zero characteristic, $N=41^n$, and the physical traceless space $H=\{X\in M_N:\operatorname{Tr}X=0\}$, $D=N^2-1$. Write $Q=\operatorname{Ad} U_N|_H$. The physical offset projections $P_b$ retain $|x\rangle\langle x+b|$, $b\bmod N$, and reduce the scalar line and $H$. For a full-resolution word $v=(b_1,\ldots,b_k)$ in chronological order write $B_v=P_{b_k}Q\cdots P_{b_1}Q$, $B_\emptyset=I_H$. By summing the projections at the final clock and iterating, and likewise at the initial clock,
$$
  \sum_{|v|=k} B_v^*B_v=\sum_{|v|=k}B_vB_v^*=I_H,\qquad
  \sum_{|v|=k}\|B_v\|_2^2=D. \tag{1}
$$
Here and throughout $\|\cdot\|_2$ on matrices denotes unnormalized Hilbert--Schmidt norm. (1) also holds when each date uses an arbitrary fixed partition of its full residues into disjoint bins, the corresponding $P$ being the sum over that bin.

Choose two successive chronological arcs of equal length $d$ in a single genuine clock $m=2d+b_1+b_2$ with free seams $b_1,b_2\ge0$. At the same positions on these two arcs, choose one blind interval $I$ of $g\ge3$ columns, leaving $l$ preceding and $s$ succeeding dates, $d=l+g+s$. Let $M=N$, or $M=41^{\lceil(\log N)^\gamma/\log 41\rceil}$ with fixed $1/2<\gamma<1$. Eventually $M\mid N$ and $h=N/M$ is the arithmetic spacing. For $t\in I$ prescribe an arbitrary reduced difference $\alpha_t\bmod M$. Each blind column admits every pair of full offsets $x_t,y_t$ such that $x_t-y_t\equiv\alpha_t\bmod M$. In particular this is a coherent sum over $N^2/M$ full ordered label pairs per column, not one lift of a quotient word.

The full labels outside $I$ are read as two words $w=(p,s_1),v=(q,s_2)$, where $p,q$ have length $l$ and $s_1,s_2$ have length $s$. They index the two shores of an arbitrary complex matrix $F$ of readout weights. Define
$$
 L(F)=\|(|F_{w v}|)_{w,v}\|_{\ell^2\to\ell^2}. \tag{2}
$$
No stochastics, regularity, factorization or causal dependence of $F$ is required. A graph of any partial bijection between full exterior words, with arbitrary bounded weights of modulus at most one, has $L(F)\le1$. For a relation of maximum row/column degrees $\Delta_1,\Delta_2$ and weights of modulus at most one, $L(F)\le\sqrt{\Delta_1\Delta_2}$ by the Schur test. Thus an entire permutation graph can retain all $N^{d-g}$ exterior words, in an arbitrary order and with arbitrary relinking. Absolute values in (2) are essential for the variation conclusion.

## 2. A contraction inside the gap controls arbitrary outside word matrices

Put $V=Q\otimes Q$ and $R_\alpha=\sum_{x-y=\alpha\pmod M}P_x\otimes P_y$ on $H\otimes H$. The mixed-sign three-observation gap of [TRACE-1964](native_uniform_mixed_sign_affine_collective_calendar_gap.md) at $M=N$, respectively [TRACE-2002](native_explicit_stretched_log_signed_row_raw_congruence_deletion.md) at the stretched-log alphabet, gives, uniformly in consecutive targets,
$$
 \|R_{\alpha_3} V R_{\alpha_2} V R_{\alpha_1}\|\le1-\delta_N,\qquad
 \delta_N=c/\log^2N\;\;(M=N),\quad \delta_N=c M^{-10}\;\;(\text{stretched-log}). \tag{3}
$$
Take a fixed smaller $0<c\le1$ if necessary and $N$ sufficiently large. Coordinate signs here are $(+,-)$, because the two physical offsets are subtracted; both factors evolve by $Q$, not $Q$ and $\bar Q$. On traceless tapes both sign classes are singletons; neither admits a derangement invariant. Thus (3) is a full-space, not merely complementary, bound even at zero difference.

We may replace each $R_{\alpha_t}$ by *any fixed coordinate subprojection* $E_t\le R_{\alpha_t}$, with no count of its full-residue labels. To see the quantitative nested bound, for $x$ a unit vector in the first nested range put $z=E_2 Vx$, $e_1=\|(I-E_2)Vx\|$, $e_2=\|(I-E_3)Vz\|$. The nested squared loss is $e_1^2+e_2^2$. The loss for the larger triple on the same initial vector is at most $e_1^2+(e_1+e_2)^2\le3(e_1^2+e_2^2)$, since $\|R_2 Vx-z\|\le e_1$ and the remaining propagation is unitary. By (3) it is at least $1-(1-\delta_N)^2\ge\delta_N$. Therefore the nested norm is at most $\sqrt{1-\delta_N/3}\le1-\delta_N/6$. Overlap successive triples at their shared idempotent terminal/initial projection. This yields
$$
 T_I=E_g V\cdots E_1 V,\qquad
 \|T_I\|\le \epsilon_g:=(1-\delta_N/6)^{\lfloor(g-1)/2\rfloor}. \tag{4}
$$
With no nesting the factor $1/6$ can be omitted. This proof is a loss inequality for orthogonal projections, not a monotonicity assertion for general signed histories.

Let $A_{wv}$ be the coherent signed scalar of the *one original chronology on $H$*, restricted to the two readout words and the joint blind predicates $E_t$. All common positions, free seams and individual full blind labels have been summed before taking absolute values. Then
$$
 \boxed{\quad \sum_{w,v}|F_{wv}|\,|A_{wv}|\le D^2 L(F)\,\epsilon_g .\quad} \tag{5}
$$
Indeed, the one-copy identity $\operatorname{Tr}(B_2B_1)=\operatorname{Tr}[\mathrm{Swap}(B_1\otimes B_2)]$ folds the two arcs over each other, not into a product of traces. Absorbing the free $Q$ powers into the unitary boundary $C=\mathrm{Swap}(Q^{b_1}\otimes Q^{b_2})$ with the corresponding cyclic order, the exact expression is
$$
 A_{wv}=\operatorname{Tr}\big[C (B_{s_1}\otimes B_{s_2})
                                  T_I (B_p\otimes B_q)\big].
$$
The trace-ideal Cauchy--Schwarz inequality and (4) give
$|A_{wv}|\le\epsilon_g t_w t_v$, where $t_{(p,s_1)}=\|B_p\|_2\|B_{s_1}\|_2$. Formula (1) gives $\|t\|_{\ell^2}^2=D^2$ even for empty exterior portions. Now sum against the entrywise absolute matrix and use its *operator norm*, not its number of entries. This proves (5). In particular (5) controls total variation on the bins of any prescribed partial bijection, not just the signed sum aggregated on that graph. Outside the gap the two words may have completely different arrangements in the two arcs. This estimate does not require the readout relation at the measured locations to give any three-date gap itself.

For full-resolution readouts the same assertion, with a factor at most $16$, survives exact selection that the *full* blocks are nonzero and distinct up to sign. Use inclusion--exclusion on four entirety-of-record events: first block zero, second zero, two blocks equal, two blocks negatives. On each intersection, within the blind interval these are additional full-coordinate projections below the same $R_{\alpha_t}$; outside it they are exact restrictions to a subset of the readout graph. A nonnegative matrix entrywise dominated by $|F|$ has $\ell^2$ operator norm at most $L(F)$, by the variational bound with absolute vectors. Apply (5) to each intersection, then triangle for the fixed 16 terms, allowing empty, identical, or incompatible intersections. No independence of equality events is assumed. The common scalar sector of the single original End trace is supported only on the unique full identically zero record (including both arcs); it is excluded by this selection. Without this selection it must be counted separately with its actual weight and cannot be called exponentially small.

Consequently, on a positive compact Heisenberg band, provided $g\delta_N/(\log N+\log^+ L(F))\to\infty$ uniformly at the chosen clocks, the full nonzero sign-distinct native raw signed score on this relation is $O_A(N^{-A})$ per clock for all fixed $A>0$. With $L(F)\le1$ one may take $g\gg\log^3N$ at full resolution, or $g\gg M^{10}\log N$ at stretched-log resolution; both permit $g=o(d)$ at $d\asymp N$. No placement averaging is used. This is not a summation over individual negligible centers: a permutation graph can already contain $N^{d-g}$ distinct full exterior word pairs (and $v=2w$ gives all $M^{d-g}$ reduced differences since $N$ is odd), and $F$ may be chosen to exploit the observed signs. On the other hand (5) does not give a dimension-free estimate for the all-ones matrix on *fine readouts* by discarding absolute values. Nor does it cover removal of the blind comparison entirely. In particular it does not determine $V_N$, its signed $-4/3$ compensation, or the all-orders fixed-pin law.

## 3. Loss of raw phase quadrature despite full-variation norm one

There is a second, explicitly measure-level phenomenon on one arc, distinct from the one-copy folded observable above. Use the same alphabet $M$ at *all* dates, put $\mathsf P_a=\sum_{b\equiv a\bmod M}P_b$ on $H$, $A_a=\mathsf P_a Q$, and for a reduced word $z$ define $B_z=A_{z_k}\cdots A_{z_1}$. These coarsely *summed amplitudes* are not a coarsening of squared probabilities. Define the actual traceless cyclic amplitude $Z^\circ(z)=\operatorname{Tr}_H B_z$. In the full End trace this subtracts precisely the scalar indicator of the all-zero reduced word. Rotating a cyclic clock past the blind interval costs nothing in the ordinary trace. Write $v$ for the remaining $d-g$ chronological reduced labels, starting immediately after the gap. Over the hidden $g$ labels $u$, set
$$
 P(v)=\sum_u |Z^\circ(v,u)|^2,\qquad S(v)=\sum_u (Z^\circ(v,u))^2,\qquad
 \beta(v)=D^{-1}\operatorname{Tr}(B_v^*B_v).
 \tag{6}
$$
$\beta$ is a probability law by (1), the sequential projective readout from the maximally mixed traceless state. The fully deterministic $P$ is not defined by this law. With the same $\epsilon_g$ as in (4),
$$
 \boxed{\qquad \sum_v |P(v)-\beta(v)|\le D^2\epsilon_g,\qquad
                 \sum_v |S(v)|\le D^2\epsilon_g.\qquad}                    \tag{7}
$$
For the ordinary signed square, the hidden transfer is exactly $T_-=\sum_a A_a\otimes A_a=R_0(Q\otimes Q)$, so (3) applies on all traceless tensors. For the absolute square it is $T_+=\sum_a A_a\otimes\bar A_a$. In the original matrix-unit model conjugating the second shore by the linear index-transpose intertwiner takes $\bar Q$ to $Q$ and $\overline{\mathsf P_a}$ to $\mathsf P_{-a}$, preserving $H$. Thus it is the $(+,+)$ zero-total mixed-arithmetic row in those coordinates, not the blind signed-difference row. Its fixed traceless invariant has rank $!2=1$ by [TRACE-1943](native_raw_collective_column_zero_reduction.md), [TRACE-1964](native_uniform_mixed_sign_affine_collective_calendar_gap.md) and [TRACE-2002](native_explicit_stretched_log_signed_row_raw_congruence_deletion.md). Before intertwining, the vector on this line is exactly $\Omega=D^{-1/2}\operatorname{vec}(I_H)$: both sums in (1) fix its left and right stationary conditions. The complement reduces the transfer and its norm over $g$ clocks is at most $\epsilon_g$. Thus
$$
 \|T_-^g\|\le\epsilon_g,\qquad
 \|T_+^g-|\Omega\rangle\langle\Omega|\|\le\epsilon_g.                     \tag{8}
$$
The two marginals in (6) are traces of $T_-^g(B_v\otimes B_v)$ and $T_+^g(B_v\otimes\bar B_v)$ respectively. The $\Omega$ term is precisely $\beta(v)$. In both errors the sum of the testing trace norms is at most $\sum_v\|B_v\|_1^2\le D\sum_v\|B_v\|_2^2=D^2$, which proves (7) with no alphabet, word count or maximum-likelihood factor.

At $g=d$, (7) gives $P_{\rm tot}=\sum_z |Z^\circ(z)|^2=1+O(D^2\epsilon_d)$. The complete signed measure on all $d$ labels, $S_{\rm full}(z)=(Z^\circ(z))^2$, has counting $\ell^1$ norm equal to $P_{\rm tot}$, hence tending to 1 whenever $D^2\epsilon_d\to0$. In particular this condition holds on the stated Heisenberg band. By contrast, after forgetting the consecutive gap, if $P_{\rm tot}>0$,
$$
 \|S\|_{\ell^1}\le D^2\epsilon_g,\qquad
 \|P/P_{\rm tot}-\beta\|_{\ell^1}\le
            (D^2\epsilon_g+D^2\epsilon_d)/P_{\rm tot}.                    \tag{9}
$$
When $D^2\epsilon_g\to0$, the bounds imply $P_{\rm tot}\to1$ (since $g\le d$), and strengthen a small global signed sum into a small variation for every bounded exterior readout test of nearly the whole trajectory. In particular under the probability $\mu(z)=|Z^\circ(z)|^2/P_{\rm tot}$, assigning phase arbitrarily at zero-amplitude labels (which have no mass), one has
$$
  \mathbb E_\mu\big|\mathbb E_\mu[e^{2i\arg Z^\circ}\mid v]\big|
       =\|S\|_{\ell^1}/P_{\rm tot}\le D^2\epsilon_g/P_{\rm tot}.
 \tag{10}
$$
The real and imaginary conditional energy difference and twice their conditional cross term are the real and imaginary parts of this phase statistic. The conclusion persists on coarser functions of the observed word by the tower property. The conditional estimate stated in (10) is in mean. Vanishing of one Fourier harmonic is not convergence to the uniform circle law. At full readout ($g=0$), the norm of the signed measure is the positive mass itself, so no assertion uniform down to zero blind time is possible. There is also no arbitrary unmonitored upper bound for the unweighted one-copy trace in this proof.

**Dependencies and verification scope.** The actual full-resolution mixed-gap input is TRACE-1964; the stretched-log row input, its sign-specific invariants and uniform triples are TRACE-2002. The exact chronological swap/restriction to traceless tapes and the rank-one invariant are explained in TRACE-1911/1943 and TRACE-1934. TRACE-1934 estimates complete signed and positive square totals at full resolution; it does not already bound the variation of near-complete record marginals, and (5) is a one-copy nonlinear-readout graph result, not a moment comparison with Haar. The new proof consists of (1), the nested loss and folded two-sided Hilbert--Schmidt bound, the graph census, and the rank-one versus zero hidden-interval transfer with the unconditional trace-norm budget. Only finite component algebra is asserted for the accompanying test and Lean kernel, not formalization of the native analytic hypotheses or the asymptotic argument.
