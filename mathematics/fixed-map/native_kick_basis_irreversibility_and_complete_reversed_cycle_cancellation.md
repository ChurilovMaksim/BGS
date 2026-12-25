# Actual kick-basis irreversibility and complete reversed-cycle cancellation

**Registry:** BGS-TRACE-1352.

## Kick-basis irreversibility and complete reversed-cycle cancellation {#sec:native-kick-basis-cooperon}

The fast mixing of the actual stochastic matrix is accompanied by a quantitative lack of reversibility. We can use this to sum and remove the entire reversed cyclic-word relation.

::: theorem
[]{#thm:native-basis-cooperon label="thm:native-basis-cooperon"} In the chosen exact kick-generator eigenbasis, with eigenvalues $a_i$ and $P_{ij}=|M'_{ij}|^2$, one has $$\label{eq:native-kick-irreversibility}
 \frac1N\sum_{ij}(a_i a_j^2-a_i^2a_j)P_{ij}
 \longrightarrow\frac9{50000000}>0,
 \qquad
 \liminf_N\frac1N\sum_{ij}|P_{ij}-P_{ji}|>0 .$$ In particular no row or column phase rephasing makes $M'$ symmetric for all sufficiently large $N$, and no antiunitary fixing $A_N$ reverses $M_N$ or $U_N(t)=e^{iNtA_N}M_N$, even up to a scalar, for any real $t$ at those $N$. Define $$R_{ij}=\sqrt{P_{ij}P_{ji}},\qquad B_{ij}=M'_{ij}\overline{M'_{ji}}.$$ Then for some fixed $c_*>0$ and sufficiently large $N$, $$\label{eq:native-kick-cooperon-gap}
 \|B\|_{2\to2}\le\|R\|_{2\to2}\le1-c_*/\log^2N.$$ The complete signed subtotal of cyclic reversed-word pairs, disjoint from the ordinary cyclic-rotation relation, is $o(1)$ uniformly for every integer $m\ge C(\log N)^3$ with fixed sufficiently large $C$, at the literal coupling and indeed at any real $t$. Its normalized canonical weighted subtotal tends to zero.
:::

::: proof
*Proof.* **Exact irreversible moment.** Use the ordinary midpoint covariance $M_N\operatorname{Op}(f)M_N^*=\operatorname{Op}(f\circ S)$ with the fixed $S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)$. Write the actual generator symbol as $$\begin{split}
 r(q)&=(1-\cos14\pi q)(1+\cos2\pi q),\quad b(q)=r(q+1/2),\\
 a(q)&=\cos14\pi q+r(q)/10+r(q)\sin2\pi q/100-1/10,\\
 g(q,p)&=a(q)+b(q)[-3\cos2\pi p/5+4\sin2\pi p/5]/100 .
 \end{split}$$ Let $c_v,d_v$ be Fourier coefficients of $g,g^2$, respectively. Their vertical support has widths one and two, and $c_0=0$. By $S^T(k,l)=(3k+2l,4k+3l)$, the only indices possibly contributing to either $$I_{12}=\int g(x)g(Sx)^2\,dx=\sum_v c_{-S^Tv}d_v,\qquad
 I_{21}=\int g(x)^2g(Sx)\,dx=\sum_v d_{-S^Tv}c_v$$ are $0,\pm(1,-1)$: the vertical conditions are respectively $|l|\le2$, $|4k+3l|\le1$ and $|l|\le1$, $|4k+3l|\le2$. The zero term vanishes.

Here is an exact rational coefficient certificate. The nonzero horizontal Fourier coefficients of $r$ are $r_0=1$, $r_{\pm1}=1/2$, $r_{\pm7}=-1/2$, $r_{\pm6}=r_{\pm8}=-1/4$. Then $b_k=(-1)^kr_k$ and the vertical frequency $-1$ multiplier is $\beta=(-3+4i)/1000$. Consequently $c_{1,-1}=c_{-1,-1}=\beta b_1=(3-4i)/2000$ and $d_{\pm1,-1}=2\beta(ab)_{\pm1}$. The formula $$a_k=\tfrac12(\delta_{k,7}+\delta_{k,-7})+r_k/10+
       (r_{k-1}-r_{k+1})/(200i)-\delta_{k,0}/10$$ gives $(ab)_1=-1/5-3i/1600$. Its only nonzero convolution summands, for $k=-7,-6,-5,1,2,7,8,9$, are respectively $$-9/80,\ -1/80+i/800,\ -i/3200,\ 1/20-i/200,\
 i/800,\ -9/80,\ -1/80+i/800,\ -i/3200.$$ By reality $(ab)_{-1}=\overline{(ab)_1}$, and hence $$d_{1,-1}=243/200000-1271i/800000,\qquad
 d_{-1,-1}=237/200000-1289i/800000 .$$ It follows that $$I_{12}=2\Re(c_{-1,-1}d_{1,-1})=-271/10^8,\qquad
 I_{21}=2\Re(d_{-1,-1}c_{1,-1})=-289/10^8 .$$ The fixed-symbol Weyl product calculus and exact bare covariance show $\operatorname{tr}_N(A_NM_NA_N^2M_N^*)=I_{12}+O(N^{-1})$ and $\operatorname{tr}_N(A_N^2M_NA_NM_N^*)=I_{21}+O(N^{-1})$. Their difference in the kick basis is exactly $N^{-1}\sum a_i a_j^2(P_{ij}-P_{ji})$, proving [\[eq:native-kick-irreversibility\]](#eq:native-kick-irreversibility){reference-type="eqref" reference="eq:native-kick-irreversibility"}, including the absolute bound by the uniform operator bound on $A_N$. Phase rephasing preserves $P$ so cannot make $M'$ symmetric.

If an antiunitary $\Theta$ fixes $A_N$ and reverses $M_N$ up to scalar, it maps the first real trace above to the second by cyclicity, a contradiction. If instead $\Theta U_N(t)\Theta^{-1}=zU_N(t)^*$, with $|z|=1$, then $\Theta K(t)\Theta^{-1}=K(t)^*$, $K(t)=e^{iNtA_N}$, and $\Theta M_N\Theta^{-1}=z K(t)M_N^*K(t)^*$. The same trace contradiction holds because $K(t)$ commutes with $A_N$. This is generator-preserving symmetry breaking, not a statement excluding arbitrary antiunitaries of an individual matrix in its own eigenbasis.

**Reversed-edge norm.** At $\zeta=1$ the all-phase observation gap [\[eq:native-hamiltonian-observation-log-gap\]](#eq:native-hamiltonian-observation-log-gap){reference-type="eqref" reference="eq:native-hamiltonian-observation-log-gap"} on centered diagonal matrices, together with the exact compression identity for $Q_N$, gives the real quadratic estimate $$\|y\|^2-\Re\langle y,Py\rangle
 \ge\frac{c^2}{2\log^2N}\|y\|^2,\qquad y\perp\mathbf1 .$$ Indeed twice the left side is the squared unitary defect, while the Hamiltonian commutator is zero. No normality of $P$ is needed.

The real symmetric matrix $R$ is substochastic by row-column Cauchy--Schwarz, so $\|R\|\le1$ and $I-R\succeq0$. For $u=N^{-1/2}\mathbf1$ put $$d_0=1-u^TRu=\frac1{2N}\sum_{ij}(\sqrt{P_{ij}}-\sqrt{P_{ji}})^2 .$$ Cauchy--Schwarz applied to $P_{ij}-P_{ji}$ as a difference of squares and $\sum P_{ij}=N$ give $N^{-1}\sum|P_{ij}-P_{ji}|\le 2\sqrt{2d_0}$. Thus [\[eq:native-kick-irreversibility\]](#eq:native-kick-irreversibility){reference-type="eqref" reference="eq:native-kick-irreversibility"} implies $d_0\ge\delta_0>0$ uniformly for large $N$. For any nonnegative real unit $x=\alpha u+y$, $y\perp u$, $\alpha\ge0$, the entrywise inequality $R_{ij}\le(P_{ij}+P_{ji})/2$ yields $$1-x^TRx\ge1-\Re x^TPx\ge c^2\|y\|^2/(2\log^2N).$$ If $\|y\|\ge\eta=\min(1/2,\sqrt{\delta_0}/8)$ this is the required log-square deficit. Otherwise the positive square root of $I-R$ and $\|I-R\|\le2$ yield $$\sqrt{1-x^TRx}\ge\alpha\sqrt{\delta_0}-\sqrt2\|y\|
 \ge\sqrt{1-\eta^2}\sqrt{\delta_0}-\sqrt2\eta
 \ge\tfrac12\sqrt{\delta_0}.$$ For arbitrary complex $v$, $|v^*Rv|$ and $|v^*Bv|$ are bounded by $|v|^TR|v|$; both matrices are Hermitian. This proves [\[eq:native-kick-cooperon-gap\]](#eq:native-kick-cooperon-gap){reference-type="eqref" reference="eq:native-kick-cooperon-gap"} in operator norm.

**Complete reversed cyclic relation.** Use cyclic indices $i\bmod m$. For an ordered word $\mathbf j$, write its weight $W_{\mathbf j}=\prod_i M'_{j_i,j_{i+1}}$, least cyclic period $d(\mathbf j)\mid m$, and reversal $\mathbf j_i^{\rm rev}=j_{-i}$. Reversed cyclic partners have identical occupation, hence their common-coupling phases cancel for every real $t$. There are precisely $d(\mathbf j)$ distinct reversed cyclic partners, irrespective of repeated formal shifts. Their full signed sum, including possible overlap with the ordinary cyclic relation, is $$\mathcal R_N(m)=\sum_{\mathbf j}d(\mathbf j)
     W_{\mathbf j}\overline{W_{\mathbf j^{\rm rev}}}
 =\sum_{\mathbf j}d(\mathbf j)\prod_i B_{j_i,j_{i+1}} .$$ Replacing $d(\mathbf j)$ by $m$ gives $m\operatorname{Tr}B^m$, of modulus at most $mN(1-c_*/\log^2N)^m$. The correction for repetitions uses the uniform kick-basis maximum $\rho_N=\max P_{ij}\to0$ established above. In particular $R_{ij}\le\rho_N$ and $\operatorname{Tr}R^d\le N$. For each proper divisor $d\mid m$ the sum of absolute reversed-products over words of period dividing $d$ is the sum of $d$-word $R$-products to power $m/d$, bounded by $\rho_N^{m-d}\operatorname{Tr}R^d\le N\rho_N^{m/2}$. The total $d$-to-$m$ correction is at most $m^2N\rho_N^{m/2}$.

The overlap with ordinary cyclic pairs occurs exactly for a word invariant under some reflection $j_i=j_{s-i}$ on the cycle. For fixed $s\bmod m$ the invariant vertex labels form a quotient path. In odd length there is one fixed vertex and one midpoint edge; in even length there are either two fixed vertices or two midpoint edges. Each nonfixed edge occurs in an opposite-directed pair along the quotient path, giving $P_{ab}P_{ba}$. There are at least $(m-2)/2$ such pairs. A midpoint edge has its endpoints exchanged by the reflection, so equal labels give a loop factor $P_{aa}\le1$. Bound one factor in each paired edge by $\rho_N$; summing the remaining path product over free quotient labels gives $N$ by row stochasticity. The total overlap, over at most $m$ reflections and $m$ partners per word, is nonnegative and at most $m^2N\rho_N^{(m-2)/2}$.

For all large $N$, $\rho_N\le1/2$. Each of these three error bounds is $o(1)$ uniformly for integers $m\ge C(\log N)^3$ with sufficiently large fixed $C$. Subtracting the overlap proves the distinct reversed-cycle deletion, with no signed-pair overcount. The normalized canonical weighted subtotal is $o(1)$, since the fixed Heisenberg band has $O(N)$ clocks, bounded weights and normalization $N^{-2}$. ◻
:::

This direct finite-matrix Cooperon estimate does not assume random independent phases. Its relation to the symmetry-breaking mass in the quantum-graph stationary-phase analysis of Gnutzmann--Altland (2005, Sections IV B--C) is structural. Their metric graphs use directed-bond structure and phase averaging; the all-correlation theorem of Pluhař--Weidenmüller (2014) uses simple connected metric graphs, incommensurate lengths, a finite Perron gap and an exclusion of special bound states. Those hypotheses are not inferred for the present dense odd-dimensional kick-basis matrix or the literal unaveraged phase. In the present exact word expansion the ordinary cyclic diagonal tends to $4$ and the distinct reversed cyclic part tends to zero; the other noncyclic, nonreversed signed terms remain to be evaluated.
