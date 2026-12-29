# Direct scar-class excision from the literal pinned scalar and all origin-unfolded factorial tests

This corollary assumes only the quantum level-two theorem (3) of `native_mixed_quantum_entropy_and_level_two_scar_count.md`, exact SHA `25eaf079d144f85d0da7fc1446e4ddd8467d59a989086071d5da87844a7f008f`. No independent-phase or mark average. Fix tensor degree $k$ and a closed family $C$ of Husimi probability measures of physical $k$-leg states. Put $D_C=\inf_{\nu\in C,\,G_*\nu=\nu}(\int\Phi\,d\nu-h_{\rm KS}(\nu))$. Take any orthonormal bank of actual tensor quasimodes as in (3), writing $J_C(N)$ for those with their Husimi measures in $C$. For arbitrary complex test coefficients, even depending adversarially on the entire spectrum and on the basis, with $|a_{v,N}|\le C_0/N$, one has for every fixed $\epsilon>0$
$$
 \sum_{v\in J_C(N)}|a_{v,N}|
 \le C_0 N^{k-1-2D_C/\Lambda+\epsilon}
$$
for all sufficiently large $N$ (if $D_C=+\infty$ the hit set is eventually empty). This follows by multiplying (3) by the per-mode cap, no signed cancellation. Thus all closed classes with $D_C>(k-1)\Lambda/2$ are negligible with a power saving, uniformly over such tests. A union reaching the threshold need not enjoy any chosen common power.

For $k=2$, diagonalize the *actual* $U_N$, and write its eigenvalues $e^{i\theta_j}$. The summand belonging to $v_j\otimes\bar v_l$ in the literal pinned scalar is
$$
 a_{jl,N}=N^{-2}\sum_{m\ge1} w(m/N)e^{im(\theta_j-\theta_l)}.
$$
Without using anything about phases, its absolute value is at most $N^{-2}\sum |w(m/N)|\le C_w/N$ by compact support. Thus (not only on $41^n$) deleting *all* actual pairs in a prescribed closed class $D_C>\Lambda/2$ changes $V_N$ by a power-saving error even after taking absolute values **before** the pair sum. One can choose any orthonormal gap eigenbasis inside each repeated gap with its associated coefficient, which is constant on that eigenspace; the truncated result then refers to the chosen basis. This is stronger than pointwise pure-state exclusion, whose two-leg defect threshold is $\Lambda$: the entire interval $\Lambda/2<D_C\le\Lambda$ is covered. It does not imply nonemptiness of any particular exceptional window for this map.

For the project's all-order factorial test choose any fixed admissible Schwartz profile $b$ and set $P_{b,N}(x)=\sum_{a\in\mathbb Z}|b(x+Na)|$. For $N\ge1$, $\sup_xP_{b,N}(x)\le M_b<\infty$ and a period integral equals $\|b\|_1$. With unfolded origin uniform on a length-$N$ circle, the absolute contribution of each fixed tuple of distinct eigenvalue labels to the product-profile test is at most
$$
 \frac1N\int_0^N\prod_{j=1}^k P_{b,N}(x_j-y)\,dy
  \le\frac{\|b\|_1 M_b^{k-1}}{N}.
$$
The distinct-label product eigenvectors are an orthonormal subbank, so the same power-saving removal holds without claiming that their positions in the weak limit are Poisson or Sine. If the point process convention also allows a tuple to use different period translates of the *same* label, this paragraph only asserts the indicated distinct-underlying-label sum; the total test remains unchanged modulo a rapidly decreasing periodization error for fixed Schwartz $b$. Indeed for two distinct translates separated by $Nh$, $\int |b(x)b(x+Nh)|dx$ decays faster than any power of $N|h|$; other factors are bounded by $M_b$, and there are at most $N^k$ label choices.

Most gap eigenstates can have product-area semiclassical measure, giving $D_C=0$, so no estimate of the undecorated signed complement, or of $V_N-8/3$, follows. In particular this excision is not an implicit proof that the residual generic quantum states pair like Haar.
