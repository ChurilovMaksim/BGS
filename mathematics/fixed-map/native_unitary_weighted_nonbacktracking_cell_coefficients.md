# Dimension-free weighted nonbacktracking cell coefficients for arbitrary unitary block matrices

**Registry:** BGS-TRACE-1490.

## Weighted nonbacktracking cell sums for a unitary block matrix {#bgs-1490-unitary-nb-weighted-nonbacktracking-cell-sums-for-a-unitary-block-matrix}

The nonbacktracking determinant reduction belongs to the weighted Ihara--Bass framework. For matrix-valued developments see C. Bordenave and B. Collins, *Eigenvalues of random lifts and polynomials of random permutation matrices*, Annals of Mathematics **190** (2019), 811--875, [DOI](https://doi.org/10.4007/annals.2019.190.3.3). For non-Boolean weighted matrices see T. d'Orsi and L. Trevisan, *A Ihara-Bass Formula for Non-Boolean Matrices and Strong Refutations of Random CSPs*, [arXiv:2204.10881](https://arxiv.org/abs/2204.10881). We use an explicit weighted edge factorization and derive cell-count-free norm estimates and the normalized proper-cycle coefficient law. No novelty is claimed for the underlying determinant factorization; see also [@BordenaveCollins2019Nonbacktracking; @DOrsiTrevisan2023IharaBass].

#### 1. Definitions and exact finite edge identity {#bgs-1490-unitary-nb-definitions-and-exact-finite-edge-identity}

Let $F:H_s\to H_u$ be a finite-dimensional **unitary**. Orthogonally decompose $H_u=\bigoplus_a H_a$, $H_s=\bigoplus_b K_b$ into any finite number of coordinate cells, and write $F_{ab}:K_b\to H_a$ for its blocks. Set $L=\|F\|$, $\rho=\max_{a,b}\|F_{ab}\|$, $C=F^*F$, $D_{\rm eff}=\operatorname{Tr}C=\sum_{ab}\|F_{ab}\|_2^2$ (unnormalized HS norms). The two spaces have common dimension D, L=1 and $D_{\rm eff}=D$ throughout.

Define the full properly colored alternating cycle sum by $$Z_\ell(F)=
 \sum_{\substack{a_i\ne a_{i+1},\,b_i\ne b_{i+1}\\1\le i\le\ell}}
 \operatorname{Tr}_{H_{a_1}}\!
 \left[F_{a_1 b_\ell}F_{a_\ell b_\ell}^*
        F_{a_\ell b_{\ell-1}}\cdots
        F_{a_2 b_1}F_{a_1 b_1}^*\right],$$ where subscripts i are cyclic. For $\ell=1$ set $Z_1=0$ (the cyclic inequality is impossible). Reversal conjugates the product, so the complete sum is real.

The vertex space is ${\cal V}=H_u\oplus H_s$. The directed edge space is $${\cal E}=\bigoplus_{a,b}(H_a^{x_{ab}}\oplus K_b^{y_{ab}}).$$ Here x denotes an incoming edge $b\to a$ carrying a vector at its head $H_a$; y denotes $a\to b$ carrying a vector at its head $K_b$. Its dimension is $(\#a+\#b)D$, potentially very large. Orthogonal edge spaces include zero blocks harmlessly. For a vertex vector $(g_a,h_b)$, put $$(S(g,h))^x_{ab}=F_{ab}h_b,\quad
 (S(g,h))^y_{ab}=F_{ab}^*g_a .$$ For an edge vector $(x,y)$, put $$(T(x,y))^u_a=\sum_b x_{ab},\qquad (T(x,y))^s_b=\sum_a y_{ab},
 \quad J(x,y)^x_{ab}=F_{ab}y_{ab},\quad
 J(x,y)^y_{ab}=F_{ab}^*x_{ab}.$$ Thus $J=J^*$ is the independent immediate backtrack on each undirected edge, and $\|J\|=\rho$. The transfer $B=ST-J$ performs the two-step alternating moves with no immediate return to the preceding cell: for example its y-output of edge ab' is $F_{ab'}^*\sum_{b\ne b'}x_{ab}$. Consequently $$\operatorname{Tr}B^{2\ell}=2 Z_\ell(F),
 \qquad                  \operatorname{Tr}B^{2\ell+1}=0.        \tag{1}$$ Indeed expanding the closed walk starting at x-edge $a_1b_\ell$ gives the displayed products and both cyclic inequalities at every step. The same walks started at y-edges have the same total trace by cyclicity, including the trace identity for rectangular factors. Odd walks cannot close on either type. There is no factorial or cell multiplicity beyond the explicit sums in $Z_\ell$.

For complex z with $|z|\rho<1$, the exact weighted Ihara--Bass/Sylvester identity is $$\det_{\cal E}(I-zB)=\det_{\cal E}(I+zJ)
                 \det_{\cal V}(I-zT(I+zJ)^{-1}S).              \tag{2}$$ This follows by factoring $I-zB=I+zJ-zST$ on the left by $I+zJ$, then applying $\det(I-XY)=\det(I-YX)$ to the rectangular E--V maps. All signs are as displayed.

#### 2. Dimension-free correction estimates {#bgs-1490-unitary-nb-dimension-free-correction-estimates}

Write $${\cal A}=TS=\begin{pmatrix}0&F\\F^*&0\end{pmatrix},\qquad
 {\cal D}=TJS=I_{\cal V}.$$ For $n\ge1$, the even higher term $TJ^{2n}S$ has off-diagonal blocks $F_{ab}(F_{ab}^*F_{ab})^{n}$ and their adjoints; the odd term $TJ^{2n+1}S$ has diagonal blocks $\sum_b(F_{ab}F_{ab}^*)^{n+1}$ and $\sum_a(F_{ab}^*F_{ab})^{n+1}$. The following op-norm bounds do not pay any number of cells: $$\|TJ^{2n}S\|\le L^2\rho^{2n-1},\qquad
 \|TJ^{2n+1}S\|\le L^2\rho^{2n}.                              \tag{3}$$ For the even bound, each row $[F_{ab}]_b$ has operator norm at most L. With $A_{ab}=F_{ab}^*F_{ab}$, $$\sum_a\Big\|\sum_b F_{ab} A_{ab}^{n}h_b\Big\|^2
 \le L^2\sum_{ab}\|A_{ab}^{n}h_b\|^2
 \le L^2\rho^{4n-2}\sum_{ab}\langle h_b,A_{ab}h_b\rangle
 \le L^4\rho^{4n-2}\|h\|^2 .$$ The lower off-diagonal block is the adjoint, so this is the full bound. The odd bound follows from $(F_{ab}F_{ab}^*)^{n+1}\le\rho^{2n}F_{ab}F_{ab}^*$ and the analogous source sum. The row and column squared sums are exact identities for unitary F.

More importantly, both terms also satisfy trace-norm bounds in terms of **effective HS mass**, not vertex dimension: $$\|TJ^{2n}S\|_1\le2D_{\rm eff}\rho^{2n-1},\qquad
 \|TJ^{2n+1}S\|_1\le2D_{\rm eff}\rho^{2n}.                    \tag{4}$$ For the even term use singular values $s^{2n+1}\le\rho^{2n-1}s^2$ on each block and triangle inequality over the two off-diagonal blocks; for the odd term use its positive diagonal trace. Thus $T$ itself, though potentially large, never costs an uncontrolled sum over cell labels.

Fix $r>0$ with $rL<1$. Since $\rho\le L$, on $|z|\le r$ the vertex matrix in (2) is $$M(z)=I-z{\cal A}+z^2{\cal D}+E(z),\qquad
 P_r=\frac{\rho r^3+\rho^2r^4}{1-(\rho r)^2}.$$ Using (3) and (4) and summing the even and odd geometric series separately gives $$\|E(z)\|\le L^2P_r,\qquad \|E(z)\|_1\le2D_{\rm eff}P_r.      \tag{5}$$ Here $\mathcal A$ is the self-adjoint involution with +1 and -1 each of multiplicity D (trace zero). The leading vertex matrix $M_0=I-z{\cal A}+z^2I$ has the two eigenvalues $1\mp z+z^2$. These quadratics have roots of modulus one, so $\|M_0(z)^{-1}\|\le(1-r)^{-2}$. Also $$\det M_0(z)=\det_{H_s}(I+z^2 C+z^4 C^2).                    \tag{6}$$ This is the product of $(1-zs_j+z^2s_j^2)(1+zs_j+z^2s_j^2)$; no logarithmic branch issue at zero.

Put $u_r=P_r/(1-rL)^2,\ \eta_r=L^2 u_r$, and assume $\eta_r<1$. Then $M(z)$ is invertible on the disk. Its analytic log relative to $M_0$, zero at z=0, obeys $$|\log\det M(z)-\log\det M_0(z)|
     \le 2D_{\rm eff}u_r\, f(\eta_r),\qquad
 f(\eta)=\frac{-\log(1-\eta)}{\eta},\quad f(0)=1.             \tag{7}$$ Indeed $X=M_0^{-1}E$ has operator norm at most $\eta_r$ and trace norm at most $2D_{\rm eff}u_r$. Sum the convergent trace-log series with $|\operatorname{Tr}X^k|\le\|X\|_1\|X\|^{k-1}$.

For the edge determinant, $\operatorname{Tr}J^{2n}=2\sum_{ab}\operatorname{Tr} A_{ab}^{n}\le2D_{\rm eff}\rho^{2n-2}$ and its odd traces vanish; the n=1 even trace is exactly $2D_{\rm eff}$. Thus $$\left|\log\det(I+zJ)+D_{\rm eff}z^2\right|
   \le D_{\rm eff}\frac{\rho^2r^4}{2(1-\rho^2r^2)}.           \tag{8}$$ The huge dimension of the directed edge space has completely disappeared in this estimate.

Combine (2), (6), (7), (8). With the logs zero at z=0, $$\begin{split}
 \left|\log\det(I-zB)+D_{\rm eff}z^2
      -\log\det(I+z^2 C+z^4 C^2)\right|
 &\le D_{\rm eff}\,\epsilon_r,\\
 \epsilon_r&=\frac{\rho^2r^4}{2(1-\rho^2r^2)}
                       +2u_r f(\eta_r).
\end{split}                                                    \tag{9}$$ All statements are actual finite-dimensional equalities or bounds.

#### 3. Exact normalized signed coefficient extraction {#bgs-1490-unitary-nb-exact-normalized-signed-coefficient-extraction}

Write $z^2=t$, and use $$\log\det(I+t C+t^2 C^2)
  =\log\det(I-t^3 C^3)-\log\det(I-t C).$$ The coefficient of $t^\ell$ here is $(1-3{\bf1}_{3\mid\ell})\operatorname{Tr} C^\ell/\ell$. Subtracting $D_{\rm eff}t$ cancels the $\ell=1$ coefficient. The Taylor coefficients of $\log\det(I-zB)$ near zero are $-\operatorname{Tr}B^n/n$; invertibility from (2),(7),(8) ensures analytic continuation of its log through the chosen disk even when the norm of B itself is large. By (1) the coefficient of $z^{2\ell}$ is $-Z_\ell(F)/\ell$. Cauchy's coefficient bound in (9) gives $$\boxed{\quad
 |Z_\ell(F)-(3{\bf1}_{3\mid\ell}-1)\operatorname{Tr}C^\ell|
          \le \ell\,r^{-2\ell}\epsilon_r D_{\rm eff},
       \quad \ell\ge2 .
 \quad}                                                        \tag{10}$$ For $\ell=1$, $Z_1=0$ exactly. No ambiguity of odd factors or normalizations.

A useful universal choice is $r=[3\max(1,L)]^{-1}$. Then $rL\le1/3$, $r\rho\le1/3$, and $\eta_r\le1/8$: substitute $Lr\le1/3,\,\rho\le L$ in its expression. The error has bound $\epsilon_r\le C \rho r^3$ with a fixed constant, because $\rho r\le1/3$. Consequently $$|Z_\ell(F)-(3{\bf1}_{3\mid\ell}-1)\operatorname{Tr}C^\ell|
      \le C_\ell\,\rho\,\max(1,L)^{2\ell-3}D_{\rm eff}.        \tag{11}$$ Consequently, for increasingly fine block partitions satisfying $\rho\to0$, this proves $$Z_\ell(F)/D\longrightarrow 3{\bf1}_{3\mid\ell}-1
 \quad(\ell\ge2\text{ fixed}).$$ At fixed r\<1, (10) is also uniform for growing $\ell$ as long as $\ell r^{-2\ell}\rho\to0$. For arbitrary unitary block size $\rho\le1$, r=1/3 gives $|Z_\ell|\le D(2+C\ell 9^\ell)$, which already pays no combinatorial cell entropy. It is not a vanishing bound.

The identities apply directly to any exact native finite quantum unitary U with two orthogonal partitions, e.g. rank-one partitions in the actual basis where the proven polynomial maximum entry bound holds for the relevant matrix. In this case $\rho\to0$. They do **not** identify this artificial alternating-cell cycle sum with the original trace power.

The cycle variable pattern itself gives a sharp obstruction to a naive unitary-cancellation proposal: at k=3 and fixed upper cycle, only the reverse three-cycle has no common adjacency, and its relative graph is one length-3 factor. Thus its unrestricted proper-cell integral for a true flat unitary is $+2D+o(D)$ in the unscaled notation. At k=4, only the reverse four-cycle has no common adjacency: a fixed-point-free even relative permutation must be a double transposition since a 4-cycle is odd; among the three double transpositions only the opposite pairing produces a lower 4-cycle (the other two yield fixed vertices in $\tau$). Its relative graph is two length-2 factors, hence the aggregate is $Z_2^2=D^2+o(D^2)$. These are not termwise or globally vanishing proper-cell partner sums even under exact unitarity.

**Scope.** The conclusion concerns alternating properly colored cell cycles of exact finite-dimensional unitaries. For a nonunitary rectangular connector, the first diagonal vertex correction is the pinching of its two Gram operators, not those full operators. The unitary coefficient comparison must not be transported directly to a partial chart kernel.
