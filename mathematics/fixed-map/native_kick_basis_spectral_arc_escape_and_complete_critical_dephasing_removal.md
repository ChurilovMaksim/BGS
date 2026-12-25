# Actual kick-basis spectral arc escape and complete critical dephasing removal

**Registry:** BGS-TRACE-1356.

## Kick-basis spectral-arc escape and the critical conditional dephasing response {#sec:native-A-dephasing}

Let $A_N\psi_i=a_i\psi_i$, $U_N(t)=e^{iNtA_N}M_N$, and take a fixed small compact real parameter interval $\mathcal T$ in the connected structural-stability neighborhood of the cat, containing the literal coupling. The classical maps $F_t=\kappa_tL$ are analytic area-preserving Anosov maps, with homology $L$ and area-ergodic positive powers.

::: theorem
[]{#thm:native-A-spectral-arc-escape label="thm:native-A-spectral-arc-escape"} For each compact set $K$ of regular classical generator energies and each sequence $\delta_N\downarrow0$, $$\sup_{\substack{a_{i,N}\in K,\ t\in\mathcal T\\ |I|\le\delta_N}}
                     \|\mathbf1_I(U_N(t))\psi_i\|^2\longrightarrow0,$$ where $I$ runs over circle arcs. For any sequence of positive integers $H_N\to\infty$ and any consecutive block $I_N$ of $H_N$ integer clocks, define $$\overline P_N(t,I_N)_{ij}
        =H_N^{-1}\sum_{m\in I_N}|\langle\psi_i,U_N(t)^m\psi_j\rangle|^2 .$$ This matrix is doubly stochastic, and uniformly in the block start and in $t$, $$\operatorname{Tr}\overline P_N=o(N),\qquad
                  \|\overline P_N\|_{\rm HS}^2=o(N).$$ These are temporal average assertions, not uniform pointwise high-clock estimates.
:::

::: proof
*Proof.* First, any $F_t$-invariant probability has only atomic mass on a regular $a$-level circle. Indeed its nonatomic part is invariant. If that part gave positive mass to a circle $C$, recurrence would give an integer $j>0$ with positive nonatomic mass of $C\cap F_t^{-j}C$, hence infinitely many intersections. Both are compact embedded analytic circles. Local analytic graph uniqueness at an accumulating intersection, and analytic continuation along the connected circle, would imply $F_t^jC=C$. If $C$ is essential, its nonzero integral homology class would have to be preserved up to sign by $L^j$, impossible for the hyperbolic cat. If $C$ is contractible, it bounds a disk. The diffeomorphism preserves that disk, rather than its topologically distinct complementary component, contradicting ergodicity of $F_t^j$ because the disk has area strictly between zero and one.

Suppose arc escape failed. Extract sequences with $a_{i,N}\to E\in K$, $t_N\to t_*\in\mathcal T$, and normalized arc projections $\varphi_N=\mathbf1_{I_N}(U_N(t_N))\psi_i/\|\mathbf1_{I_N}(U_N(t_N))\psi_i\|$ whose overlaps with $\psi_i$ stay away from zero. If $\zeta_N$ is the center phase of the arc, then $\|(U_N(t_N)-\zeta_N)\varphi_N\|=o(1)$. Extract coherent semiclassical limits $\mu_A,\mu_F$ of these vectors. By the exact $A_N$-eigenstate equation, fixed-symbol product calculus and fixed-time Egorov, $\mu_A$ is supported on $a=E$ and invariant under the Hamiltonian flow of $a$. That flow has no stationary point on a regular level; hence $\mu_A$ has no atoms, since an invariant positive atom would yield infinitely many distinct points of equal positive mass. The approximate phase relation for $\varphi_N$, and fixed-step Egorov uniformly in the fixed compact parameter interval, give $F_{t_*}$-invariance of $\mu_F$.

The regular level consists of finitely many compact analytic circles. The first measure is atomless on them and the second has only atomic mass there by the initial argument. They are therefore mutually singular. Given $\epsilon>0$, take a compact set of $\mu_A$-mass at least $1-\epsilon$ lying outside a $\mu_A$-null set and having zero $\mu_F$-mass. Choose a smooth real cutoff $0\le f\le1$ equal to one near that compact set and supported in a neighborhood of $\mu_F$-mass below $\epsilon$. Split the inner product using the selfadjoint $\operatorname{Op}_N(f)$. Cauchy--Schwarz and the fixed Weyl product comparison of squared vector norms bound the limsup of its modulus by $$\left(\int(1-f)^2d\mu_A\right)^{1/2}
                   +\left(\int f^2d\mu_F\right)^{1/2}
      \le2\sqrt\epsilon .$$ This contradicts its positive lower bound; subsequential compactness proves the claimed uniformity.

For the average over clock blocks let $\sigma_i$ denote the $U_N(t)$-spectral probability of $\psi_i$. In a Floquet eigenbasis the coefficients of the cross spectral amplitude $\langle\psi_i,U_N(t)^m\psi_j\rangle$ have absolute mass at most one, and in any spectral arc $J$ their absolute mass is at most $\sqrt{\sigma_i(J)\sigma_j(J)}\le\sqrt{\sigma_i(J)}$, by Cauchy--Schwarz. Majorize the indicator of any $H$-clock block by a fixed multiple of positive Fejér triangular weights of order $C H$, centered at an integer midpoint. The resulting angular kernel divided by $H$ is bounded in modulus by $C'(1+H^2d(\theta,\phi)^2)^{-1}$, including its translation phase. Expand the squared amplitude, partition the inner spectral variable about each outer angle into distance shells of width $1/H$, and use their summable kernel envelope. The result is $$\overline P_N(t,I_N)_{ij}
              \le C\sqrt{\sup_{|J|\le C/H_N}\sigma_i(J)} .$$ By the first conclusion, good rows with $a_{i,N}\in K$ have uniformly vanishing maximum entry. The kick-energy empirical law converges to the absolutely continuous $a_*m$, which charges no critical value. Choose $K$ with arbitrarily small limiting complementary energy mass and null boundary. On each good row the sum of squared entries is at most its maximum, since the row sums to one; on each remaining row it is at most one. Averaging over rows and letting the omitted energy fraction tend to zero proves the Hilbert--Schmidt assertion. The same maximum bound on the good diagonal entries proves the trace assertion, uniformly also in the block start. ◻
:::

::: remark
The regular-energy restriction suffices for the averaged conclusions and the literal coupling. There is a further full-row result outside at most a countable exceptional set of fixed parameters. On singular generator levels, regular nonclosed analytic arc components carry no Hamiltonian-invariant probability mass, by recurrence along their nonvanishing interval flows. The other regular components are closed circles. The critical vertical circles have atomless generator eigenstate limits by the rescaled rail analysis, and the preceding invariant-circle argument applies to them as well. Potential common atoms of generator and Floquet measures can then occur only at isolated generator critical points periodic under $F_t$. For each such point $z$ and each $j>0$, the analytic equality $F_t^jz=z$ is not an identity in $t$: at $t=0$ its $p$-coordinate is $\alpha_0/(2\pi)$ or that plus $1/2$, irrational since the corresponding unit scalar $(-3+4i)/5$ is not an algebraic integer, whereas periodic points of the hyperbolic integer cat are rational. The parameter zero set is discrete for each $z,j$, hence their union is countable. Away from that set the same mutual-singularity proof yields uniform arc escape even over critical generator energies. We do not assert that the literal coupling avoids this countable set; none of the aggregate conclusions needs that assertion.
:::

::: theorem
[]{#thm:native-complete-critical-A-dephasing label="thm:native-complete-critical-A-dephasing"} Let $D_A$ be the exact matrix Hilbert--Schmidt projection onto diagonals in the generator eigenbasis, $Q_N(t)=\operatorname{Ad}U_N(t)$, and $J_A(t)=D_AQ_N(t)$. For bounded nonnegative canonical weights $w_m$ supported in a fixed positive Heisenberg band define $$V_N(t)=N^{-2}\sum_m w_m\operatorname{Tr}Q_N(t)^m,\qquad
 G_N^A(t,\gamma)=N^{-2}\sum_m w_m
                      \operatorname{Tr}(Q_N(t)+(\gamma/N)J_A(t))^m.$$ Then $$G_N^A(t,\gamma)=V_N(t)+o(1)$$ uniformly for $t\in\mathcal T$ and bounded complex $\gamma$. Every complete nonzero-marker coefficient vanishes at critical strength. This is an exact weak conditional dephasing readout, not an evaluation of the surviving no-marker term.
:::

::: proof
*Proof.* Write $P(h)_{ij}=|\langle\psi_i,U_N(t)^h\psi_j\rangle|^2$. On the diagonal space $D_AQ_N(t)^hD_A$ is exactly $P(h)$. A chronological word of $Q_N(t)$'s and $k\ge1$ markers $J_A(t)$, with successive cyclic distances $h_1,\ldots,h_k\ge1$ between marker dates summing to $m$, has ordinary matrix-space trace $$\operatorname{Tr}(P(h_1)\cdots P(h_k)).$$ This follows by cyclicity and exact diagonal restriction. The trace is nonnegative and at most $N$, since the factors are stochastic contractions on the $N$-dimensional diagonal space. Let $C_{m,k}$ be the sum over all $\binom mk$ choices of dates. Distinguishing one marker gives $k$ choices per schedule; equivalently choose its clock label ($m$ choices) and a positive ordered gap composition. Thus $$C_{m,k}=\frac{m}{k}
            \sum_{\substack{h_1,\ldots,h_k\ge1\\\sum h_i=m}}
                   \operatorname{Tr}(P(h_1)\cdots P(h_k)).$$ This is exact even for repeated periodic schedules.

Write $w_m\le W$, $m\le bN$, $M=\lfloor bN\rfloor$. By nonnegativity the complete coefficient of $\gamma^k$ is bounded as $$\begin{split}
 A_{N,k}&=N^{-2-k}\sum_m w_mC_{m,k}\\
 &\le \frac{Wb}{kN^{k+1}}
          \sum_{1\le h_1,\ldots,h_k\le M}\operatorname{Tr}(P(h_1)\cdots P(h_k))
   =\frac{Wb(M/N)^k}{kN}
                   \operatorname{Tr}\big(\overline P_N(t,[1,M])^k\big).
 \end{split}$$ The total-gap constraint was dropped only in this complete nonnegative window sum. For $k=1$ the averaged trace is $o(N)$ by Theorem [\[thm:native-A-spectral-arc-escape\]](#thm:native-A-spectral-arc-escape){reference-type="ref" reference="thm:native-A-spectral-arc-escape"}. For every fixed $k\ge2$, stochastic contraction and Schatten Hölder bound the trace by $\|\overline P_N(t,[1,M])\|_{\rm HS}^2=o(N)$. Thus every fixed nonzero coefficient tends uniformly to zero. For all $k$, independently, the rank-$N$ stochastic trace bound and $\binom mk\le(bN)^k/k!$ give $A_{N,k}\le C_b b^k/k!$. Remove the uniform Poisson tail on any bounded $\gamma$-set and pass to the limit in the remaining finitely many coefficients. This proves the statement. ◻
:::

Here the mark is an exact physical conditional dephasing after the true adjoint step. If $w=(1+\gamma/N)^{-1}$, the map $wQ+(1-w)J_A$ has the exact compensating factor $(1+\gamma/N)^m$. At full dephasing its trace powers reduce to the mixing kick-basis transition powers, but the bounded critical result does not extrapolate from that regime or evaluate $V_N(t)$.

### Slowly growing compensated marker strength

The preceding conclusion has a quantitative version in terms of the temporal transition average itself. Let $M=\lfloor bN\rfloor$, $\overline P(t)=M^{-1}\sum_{h=1}^M P(h)$ and define $$\epsilon_N=\sup_{t\in\mathcal T}N^{-1}
     \max\{\operatorname{Tr}\overline P(t),\|\overline P(t)\|_{\rm HS}^2\} .$$ The spectral-arc escape theorem gives $\epsilon_N\to0$; stochasticity also gives $\epsilon_N\ge N^{-1}$. In the notation of Theorem [\[thm:native-complete-critical-A-dephasing\]](#thm:native-complete-critical-A-dephasing){reference-type="ref" reference="thm:native-complete-critical-A-dephasing"}, put $x=b|\gamma|$. There exists a fixed $C$ such that $$\label{eq:native-growing-A-marker-bound}
 |G_N^A(t,\gamma)-V_N(t)|\le C\epsilon_Nxe^x$$ for every complex $\gamma$, uniformly in $t\in\mathcal T$. In particular, for every fixed $0<\eta<1$, the complete compensated response remains $V_N(t)+o(1)$ uniformly on the growing disks $$|\gamma|\le (1-\eta)b^{-1}\log(1/\epsilon_N).$$ This is a growing-strength statement controlled by the actual transition average; it does not assert an explicit rate for $\epsilon_N$, and cannot be used to replace the literal statistic by fully dephased dynamics.

::: proof
*Proof.* Retain the exact positive cyclic gap composition expression for the coefficients $A_{N,k}$. Its $k=1$ bound is $A_{N,1}\le Wb^2\epsilon_N$. For $k\ge2$ drop the total-gap constraint on the first two gaps only, keeping $h_1,h_2\le M$ and $h_3+\cdots+h_k\le M$ (the empty tuple is allowed when $k=2$). The underlying traces are nonnegative, so extending the sum increases it. For each fixed remaining tuple, sum the first two factors exactly to $M^2\overline P(t)^2$. The remaining product $B=P(h_3)\cdots P(h_k)$ is a stochastic contraction (the identity for $k=2$), and $$0\le \operatorname{Tr}(\overline P(t)^2B)
 \le\|\overline P(t)^2\|_1\|B\|
 \le\|\overline P(t)\|_{\rm HS}^2\le N\epsilon_N.$$ There are $\binom{M}{k-2}\le M^{k-2}/(k-2)!$ admissible remaining tuples. Including the same factor $Wb/(kN^{k+1})$ from the cyclic composition bound, we obtain $$A_{N,k}\le\frac{Wb M^k\epsilon_N}{kN^k(k-2)!}
 \le W b^{k+1}\epsilon_N\frac{k-1}{k!}.$$ Thus absolute summation, with the $k=1$ estimate, gives a fixed multiple of $\epsilon_N\sum_{k\ge1} kx^k/k!=\epsilon_N xe^x$, proving [\[eq:native-growing-A-marker-bound\]](#eq:native-growing-A-marker-bound){reference-type="eqref" reference="eq:native-growing-A-marker-bound"}. On the displayed growing disks the right side is $O(\epsilon_N^\eta[1+\log(1/\epsilon_N)])=o(1)$. ◻
:::
