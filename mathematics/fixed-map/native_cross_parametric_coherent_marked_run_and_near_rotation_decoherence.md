# Coherent cross-parametric marked decoherence at separated couplings

**Registry:** BGS-TRACE-1365.

## Cross-parametric coherent matching-run and near-rotation decoherence {#sec:native-cross-parametric-marked-decoherence}

The deterministic twisted Markov estimates control exact signed pairs with matching structure when their common coupling parameters differ. This concerns coherent paired partial sums with arbitrary free tails, not just incoherent path probabilities.

::: theorem
[]{#thm:native-cross-parametric-marked-decoherence label="thm:native-cross-parametric-marked-decoherence"} For two arbitrary real common couplings $t_1,t_0$ put $\lambda=N(t_1-t_0)$, $|\lambda|\le\tau N$, and $Q_{1,0}:X\mapsto U_N(t_1)XU_N(t_0)^*$. In the exact rectangular trace $\operatorname{Tr}_{HS}Q_{1,0}^m=\operatorname{Tr}U_N(t_1)^m\overline{\operatorname{Tr}U_N(t_0)^m}$, $m\in[aN,bN]$, the following hold.

1.  For $\lambda\ne0$ and integer $H<m$ with $H\min(\lambda^2,1)\ge C_D\log N$, the complete once-counted signed union of pairs with a matching run of at least $H$ positions at a prescribed relative cyclic alignment is $O_D(N^{-D})$. All unmatched tails and occupations are unrestricted. This is uniform in the real common center of the two couplings, and any relative alignment.

2.  Fix $\lambda_*>0$ and $\lambda_*\le|\lambda|\le\tau N$. With $p_N=\max_{ij}P_{ij}\to0$, choose $$J=\left\lfloor c_* m\log(1/p_N)/\log N\right\rfloor$$ for sufficiently small fixed $c_*>0$. The complete once-counted all-offset union of ordered pairs with some cyclic alignment differing in at most $J$ labels has signed subtotal $O_D(N^{-D})$. It includes the ordinary cyclic rotations and distinct near-rotation pairs.

At identical couplings, the corresponding fixed-alignment long-run subtotal is instead $1+O_D(N^{-D})$ and the once-counted Hamming subtotal $m+O_D(N^{-D})$.
:::

::: proof
*Proof.* The exact diagonal projection $D=D_A$ gives the rectangular compression $DQ_{1,0}D=T_N(\lambda)=\operatorname{diag}(e^{i\lambda a_i})P$ on the diagonal matrices, because the two diagonal kick phases combine to their difference. Equation [\[eq:native-energy-twisted-two-step\]](#eq:native-energy-twisted-two-step){reference-type="eqref" reference="eq:native-energy-twisted-two-step"} and the uniform actual scalar separation give $$\label{eq:native-cross-parametric-compression-bound}
 \|T_N(\lambda)^2\|\le e^{-c\min(\lambda^2,1)}
 \qquad (|\lambda|\le\tau N).$$ Here the scalar line need not be invariant under the rectangular evolution; the norm bound applies to the entire diagonal compression.

For the first claim, equality at each position is exactly insertion of $D$ there. Use the exact Boolean run-union polynomial [\[eq:native-long-run-union-polynomial\]](#eq:native-long-run-union-polynomial){reference-type="eqref" reference="eq:native-long-run-union-polynomial"}. Its grouping into proper covered subsets with $k$ contiguous components has coefficients of modulus at most one, at most $m^{2k}$ such subsets, and full-cover coefficient of modulus at most $H$. Each component of length $\ell\ge H$ contributes a compression $T_N(\lambda)^{\ell-1}$, while all unrestricted $Q_{1,0}$ factors are unitary. Thus the proper masks' full trace absolute sum is at most $$N^2\sum_{k\ge1}
 \left[m^2 e^{-c\lfloor(H-1)/2\rfloor\min(\lambda^2,1)}\right]^k
 =O_D(N^{-D})$$ by sufficiently large fixed $C_D$. The full-cover mask costs at most $HN^2 e^{-c\lfloor m/2\rfloor\min(\lambda^2,1)}$, similarly negligible. There is no scalar contribution to add back in this rectangular estimate. Rotating only the second rooted word preserves its weight, including the physical parameter, and permutes the marked pairs bijectively; hence the same bound holds at every fixed alignment. No once-counting of intersections across different alignments has been used.

For the second claim set $F(z)=(D+z(I-D))Q_{1,0}$. Its exact full trace polynomial at $m$ has coefficient of $z^j$ equal to the signed sum of pairs with exactly $j$ unequal labels in this alignment. All $F(z)$ are contractions for $|z|\le1$. At $z=0$, first application puts any vector in the full diagonal range, and the next two give the compression, so $\|F(0)^3\|\le\|T_N(\lambda)^2\|\le\rho_*<1$ uniformly in $\lambda_*\le|\lambda|\le\tau N$. Choose the fixed radius $r=(1-\rho_*)/6$. A three-step contraction telescope gives $\|F(z)^3\|\le\rho_*+3r=(1+\rho_*)/2=q_*<1$ on $|z|\le r$. By coefficient Cauchy, the full signed sum of $j\le J$ unmatched positions has modulus at most $$N^2(1-r)^{-1}r^{-J}q_*^{\lfloor m/3\rfloor}.$$ This is exponentially small when $J$ is a sufficiently small fixed density times $m$, as here since $p_N\ge1/N$. Again no invariant scalar term needs subtracting.

The all-offset once-counting is controlled by the same absolute ambiguity estimate as in the equal-coupling Hamming theorem. A source counted under two distinct alignments agrees with a nontrivial cyclic shift of itself except at most $2J$ positions. The equality graph after dropping these constraints has at most $m/2+2J$ components, so at least $m/2-2J$ positions are forced from earlier ones. Under squared closed-path weights their mass is at most $mN2^m p_N^{m/2-2J}$ by the chronological Markov bound and union over shifts and missing positions. Each Hamming relation has row and column degree at most $2^mN^J$, and either word's squared weight sum is $\operatorname{Tr}P^m\le N$, unaffected by the real phases. Cauchy--Schwarz and summation over $m$ alignments bound the absolute multiple-count correction by an expression with logarithm at most $$\begin{aligned}
 &O(\log N)+\tfrac32m\log2+J\log N-(m/4-J)\log(1/p_N)\\
 &\qquad\le O(\log N)+\tfrac32m\log2-(1/4-2c_*)m\log(1/p_N).
\end{aligned}$$ It is smaller than every inverse power for small fixed $c_*$ and $p_N\to0$. Summing the single-alignment signed bounds and removing this ambiguity proves the once-counted estimate. ◻
:::

The first result controls coupling differences even as small as order $N^{-3/2+\delta}$ with fixed $0<\delta<1/2$ if a matching length of order $N^{1-2\delta}\log N$ is used; for $\lambda$ bounded away from zero logarithmic matching length suffices. This is a genuine deterministic parametric decoherence estimate for selected coherent sectors. It does not recover the unrestricted literal trace by letting the coupling difference vanish. Indeed the simple deterministic stability estimate $$\|U_N(t+\Delta)-U_N(t)\|\le N|\Delta|\|A_N\|,\qquad
 \|U_N(t+\Delta)^m-U_N(t)^m\|\le C N^2|\Delta| \quad(m\asymp N)$$ does not provide microscopic eigenphase stability under shifts as large as the indicated parametric decoherence scale. Stability of eigenangles to $o(N^{-1})$ by this estimate on the one-step unitary requires $\Delta=o(N^{-2})$. Thus averaging at those distinct-coupling scales and replacing the result by the literal equal-coupling value are different operations. At $\lambda=0$ the diagonal compression restores its scalar mode, so neither a separated-parameter estimate nor its holomorphic representation authorizes such a continuation to the unmarked canonical statistic.
