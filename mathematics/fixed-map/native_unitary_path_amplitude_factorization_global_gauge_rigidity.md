# Actual unitary cyclic-path factorization global gauge rigidity

**Registry:** BGS-TRACE-1379.

## Rigidity of factorizable cyclic amplitude tensors {#sec:native-word-factorization-rigidity}

The preceding amplitude comparison made an extremely small perturbation of all word coefficients on one occupation class. Its omission of the common unitary step factorization is essential. We now prove an actual inverse stability theorem for that factorization, using the established uniform stochastic singular gap and polynomial entry maximum.

::: theorem
[]{#thm:native-factorization-global-rigidity label="thm:native-factorization-global-rigidity"} Let $M=M'_N$ be the actual generator-eigenbasis unitary, $P_{ij}=|M_{ij}|^2$, with $\|P|_{\mathbf1^\perp}\|\le\rho<1$ and $p_N=\max P_{ij}\le C N^{-c_0}$. Let $V$ be any $N$-dimensional unitary, without an assumed stochastic gap. For $m\in[aN,bN]$ define rooted cyclic amplitude vectors $$W(M)_{\mathbf i}=\prod_{t\bmod m} M_{i_t i_{t+1}},
 \qquad
 W(V)_{\mathbf i}=\prod_{t\bmod m} V_{i_t i_{t+1}} .$$ Suppose $\inf_{|\omega|=1}\|W(M)-\omega W(V)\|_{\ell^2}\le\eta$ for sufficiently small fixed $\eta\le\eta_0$, possibly shrinking with $N$. Then for fixed $q<1,C>0$ there exist a diagonal unitary $D$ and $|\zeta|=1$ such that $$\|V-\bar\zeta D^*MD\|_{2,N}
       \le C\sqrt{\frac{(\eta+Nq^m)\log N}{m}},
 \qquad \|T\|_{2,N}=N^{-1/2}\|T\|_{\rm HS}.$$ If $\eta=o(1/\log N)$, the bistochastic matrix $(|V_{ij}|^2)$ automatically has a uniform centered singular gap for all sufficiently large $N$, and the estimate strengthens to $$\label{eq:native-factorization-rigidity-sharp}
             \|V-\bar\zeta D^*MD\|_{2,N}
                     \le C\sqrt{\frac{\eta^2+Nq_1^m}{m}}$$ with fixed $q_1<1$. The stronger estimate also holds if $V$'s centered stochastic gap is known beforehand, without the additional shrinking assumption.

In the stronger regime, for any unitary diagonal phase matrix $Z$ and every $n\ge1$, $$\left|\,|\operatorname{Tr}(ZV)^n|^2-
                |\operatorname{Tr}(ZM)^n|^2\,\right|
          \le C N^2 n\sqrt{\frac{\eta^2+Nq_1^m}{m}}.$$ In particular superpolynomial closeness of two actual factorizable amplitude tensors at just one Heisenberg clock forces superpolynomial closeness of the squared coherent traces at all clocks on positive Heisenberg bands, uniformly in the common diagonal kick.
:::

::: proof
*Proof.* Write $K=M\odot\overline V$ for the entrywise product. Its absolute row and column sums are at most one by Cauchy--Schwarz and row/column unitarity, so $\|K\|\le1$. Exact cyclic expansion gives $$\langle W(V),W(M)\rangle=\operatorname{Tr}K^m,\qquad
 \|W(M)\|^2=\operatorname{Tr}P^m.$$ The amplitude overlap assumption and the actual centered gap yield $$|\operatorname{Tr}K^m|\ge
 \operatorname{Tr}P^m-\eta\|W(M)\|
 \ge1-C(\eta+N\rho^m)\ge1/2 .$$ Thus $K$ has an eigenvalue $\lambda$ with $d=1-|\lambda|\le C\log N/m$, by the algebraic trace identity. Choose an ordinary Euclidean unit eigenvector $x$.

#### 1. Exact intertwining defect.

Project the vector of entries $M_{ij}x_j$ in each row onto the unit row $V_{ij}$. Its projection coefficient is $(Kx)_i=\lambda x_i$, so the row projection identities give $$\label{eq:factorization-row-defect}
 \|M\operatorname{diag}x-\lambda\operatorname{diag}x\,V\|_{\rm HS}^2
                      =1-|\lambda|^2,\qquad
                  P|x|^2\ge|\lambda|^2|x|^2
                    \quad\text{entrywise}.$$ For the probability vector $u=|x|^2$ it follows that $\|(P-I)u\|_1\le2(1-|\lambda|^2)$. On the centered space the $\ell^1$ resolvent of $P$ has norm at most $C\log N$: its Neumann series uses $\|P_c^h\|_{1\to1}\le\min(2,\sqrt N\rho^h)$ for $h\ge1$, and the sum is $O(\log N)$. Hence $$\|u-N^{-1}\mathbf1\|_1\le C d\log N,\qquad
 \||x|-N^{-1/2}\mathbf1\|_2^2\le C d\log N,$$ using $(\sqrt s-\sqrt t)^2\le|s-t|$. Put $D=\operatorname{diag}(x_i/|x_i|)$, using arbitrary unit values at zero coordinates, and $\zeta=\lambda/|\lambda|$. Replacing $\operatorname{diag}x$ by $D/\sqrt N$ in [\[eq:factorization-row-defect\]](#eq:factorization-row-defect){reference-type="eqref" reference="eq:factorization-row-defect"} costs at most the last Euclidean norm on each side by unitarity. Replacing $\lambda$ by $\zeta$ costs $d$. Therefore $$\label{eq:factorization-initial-gauge}
                 E_N:=\|V-\bar\zeta D^*MD\|_{2,N}
                             \le C\sqrt{d\log N}.$$

#### 2. Isolating the true mixed eigenvalue.

The Schur product of $M$ with the conjugate of $\bar\zeta D^*MD$ is exactly $\zeta DPD^*$. The actual entry cap gives $$\|K-\zeta DPD^*\|
       \le\sqrt{Np_N}\,E_N
       \le C\sqrt{Np_N d\log N}
       =O(\sqrt{p_N}\log N)=o(1)$$ at the first bound $d=O(\log N/m)$ and $m\asymp N$. The reference $\zeta DPD^*$ has one simple scalar eigenvalue $\zeta$ and a reducing centered block of norm at most $\rho<1$. Choose disjoint contours around $\zeta$ and $|z|\le q$ with fixed $\rho<q<1$. Their resolvents for the reference are uniformly bounded by the scalar and centered Neumann estimates. The just-established $o(1)$ perturbation preserves invertibility on the contours throughout linear homotopy, and Riesz projection ranks preserve the eigenvalue counts. Thus $K$ has exactly one eigenvalue near $\zeta$, necessarily our chosen $\lambda$, and all other eigenvalues in $|z|\le q$. In particular $$\operatorname{Tr}K^m=\lambda^m+O(Nq^m).$$ The mixed overlap lower bound implies $|\lambda|^m\ge1-C(\eta+Nq^m)$, increasing $q$ to include $\rho$ if needed. Taking logarithms gives $d\le C(\eta+Nq^m)/m$. Substitution into [\[eq:factorization-initial-gauge\]](#eq:factorization-initial-gauge){reference-type="eqref" reference="eq:factorization-initial-gauge"} proves the first estimate, without any stochastic assumption on $V$.

#### 3. Quadratic overlap and elimination of the logarithmic loss.

If $\eta=o(1/\log N)$, the first estimate and $m\asymp N$ imply that the ordinary HS distance to $V_0=\bar\zeta D^*MD$ is $o(1)$. For $P'=|V|^2$, the entrywise square difference gives $$\|P'-P\|\le
   2\sqrt{p_N}\|V-V_0\|_{\rm HS}+\|V-V_0\|_{\rm HS}^2=o(1),$$ so $P'$ also has a fixed centered stochastic gap, since both matrices are bistochastic. With this conclusion, or if the $P'$ gap is supplied initially, its cyclic amplitude norm is $\|W(V)\|^2=\operatorname{Tr}(P')^m=1+O(N\rho_2^m)$ for fixed $\rho_2<1$. The phase-optimized polarized overlap therefore gives $$|\operatorname{Tr}K^m|
 \ge(\|W(M)\|^2+\|W(V)\|^2-\eta^2)/2
 =1-\eta^2/2+O(N\max(\rho,\rho_2)^m).$$ Using the isolated eigenvalue gives $d\le C(\eta^2+Nq_1^m)/m$ with fixed enlarged $q_1<1$.

The two stochastic gaps now remove the logarithm in the gauge estimate. For the nonnegative Euclidean unit vector $y=|x|$ and $e=N^{-1/2}\mathbf1$, entrywise AM--GM gives $$|Kx|\le R y,\qquad R=(P+P')/2.$$ The bistochastic $R$ has uniform centered norm at most a fixed $\rho'_2<1$. Consequently $$|\lambda|^2\le\|Ry\|^2
  \le|\langle e,y\rangle|^2+(\rho'_2)^2(1-|\langle e,y\rangle|^2).$$ Hence $\|y-e\|_2^2=2(1-\langle e,y\rangle)\le C d$, and the same diagonal replacement in [\[eq:factorization-row-defect\]](#eq:factorization-row-defect){reference-type="eqref" reference="eq:factorization-row-defect"} gives $E_N\le C\sqrt d$. This proves [\[eq:native-factorization-rigidity-sharp\]](#eq:native-factorization-rigidity-sharp){reference-type="eqref" reference="eq:native-factorization-rigidity-sharp"}. When the second gap is given initially, the improved gauge bound already at $d=O(\log N/m)$ suffices for the same Riesz isolation, so the argument does not then need $\eta=o(1/\log N)$.

For a unitary diagonal $Z$, $ZD=DZ$, and the two matrices $ZV,\bar\zeta D^*ZMD$ are unitary at normalized HS distance $E_N$. Telescoping powers costs at most $nE_N$ in that norm, so their normalized traces differ by at most $nE_N$. After rescaling by $N$ and using the ordinary trace bound $N$ for each, the difference of squared moduli is at most $2N^2 nE_N$. The common phase and conjugation do not affect this squared trace. This gives the final assertion. ◻
:::

The preceding tiny nonnative perturbation of the word tensor, which changed the literal squared trace by order $N$, cannot therefore be realized by another unitary step $V$ at that clock, even if $V$ is not required beforehand to have a stochastic gap. This proves the importance of the exact matrix-product factorization. It does not assert that closeness of scalar dephased data implies the assumed amplitude-vector overlap; those quadratic measurements are substantially weaker than the hypothesis here.
