# Integer multiclock separation and absence of central reflection

**Registry:** BGS-TRACE-1300.

## Arithmetic multiclock separation and absence of central reflection {#sec:native-multiclock-profile-rigidity}

Here the literal map and conventions are unchanged, and the tensor degree $k$ is fixed. The assertions concern independently imposed integer-linear Floquet clock constraints; the generic near-zero total charge alone does not supply them.

#### The actual geometric measure has no nontrivial translation or reflection at any center.

Write $m_v=\int e(v\cdot z)\,d\mu(z)$, $\mu=h_*m_{\rm area}$, in the actual source Fourier convention. The audited uniform first-response theorem bounds its linear response error by $10^{-129}$, uniformly at all nonzero integer v at the literal $\tau=10^{-80}$. The exact ordinary Fourier replay gives:

-   $c_{1,0}=(200-20i)/4000$; the $S^T$-orbit of $(1,0)$ is a singleton in the source strip $|l|\le1$ (first nontrivial images $(3,\pm4)$, further second magnitudes increasing).

-   $c_{0,1}=(-12-16i)/4000$, the previously verified singleton orbit.

-   The $(7,0)$ orbit is the maximizing singleton, response numerator $176400$ in the Gaussian integer normalization.

Because $\widehat b(k,l)=(\pi/\sqrt2)(2k^2-l^2)c_{kl}$, the actual response gives $$\begin{split}
 m_{(1,0)}&=-\tau\frac{\pi}{4000\sqrt2}(400+40i)+O(10^{-129}),\\
 m_{(0,1)}&=\tau\frac{\pi}{4000\sqrt2}(-12+16i)+O(10^{-129}),\\
 m_{(7,0)}&=-\tau\frac{\pi}{4000\sqrt2}(176400)+O(10^{-129}).
 \end{split}$$ The source signs are immaterial under simultaneous conjugation. The first two coefficients are nonzero, so invariance under translation by any $s\in\mathbb T^2$ would require $e(s_1)=e(s_2)=1$. Thus $s=0$.

Invariance under the reflection $z\mapsto s-z$ at any center $s$ would instead require $m_v=e(v\cdot s)\overline m_v$. Comparing $v=(1,0)$ and $v=(7,0)$ requires $$\frac{m_{(7,0)}}{\overline m_{(7,0)}}=
 \left(\frac{m_{(1,0)}}{\overline m_{(1,0)}}\right)^7 .$$ The first ratio is within $10^{-48}$ of 1 and the second within $10^{-48}$ of $\rho=(10+i)/(10-i)$, by the displayed responses and the triangle inequality for ratios with nonzero denominator. But $|\rho^7-1|>1$: its numerator before division by $(10-i)^7$ is $2i(7\cdot10^6-35\cdot10^4+21\cdot10^2-1)=2i\cdot6652099$, with denominator modulus $101^{7/2}<11\cdot10^6$. Raising unit ratios to the seventh power magnifies their error by at most seven. This is impossible. Hence $\mu$ has no central reflection at any center, not merely half-grid centers.

#### Integer clock profiles extract holonomies supported on each exponent class.

For each fixed integer vector $a=(a_1,\ldots,a_{2k})$, define the tensor clock $Q_a$ by $U^{a_j}$ on outgoing leg $j$ and $\overline U^{a_j}$ on incoming leg $j$ (negative powers allowed). A full common clock corresponds to the all-ones vector. Suppose $X$ is unit, its elementary collective winding defects are at most $\epsilon$, and its clock quasimode defects for a finite list of fixed integer profiles $a^{(1)},\ldots,a^{(s)}$ are $r_i=\|(Q_{a^{(i)}}-\zeta_i)X\|$, $|\zeta_i|=1$. Let $b=\epsilon+\sum r_i+N^{-\beta}$, with $\beta>0$ sufficiently small for finitely many fixed actual holonomy multiplication estimates. The following extraction uses only actual fixed windings, regardless of the clock phases.

For a single profile a and a chosen occurring value a0, let $$P(Z)=\prod_{b'\ne a_0,\ b'\ {\rm occurring}}(Z-B^{b'})
        =\sum_{t=0}^{d} C_t Z^t .$$ Here the coefficients are integral 2-by-2 matrices commuting with B (integer powers of the unimodular B, and their products/sums); an empty product is I. The variable commutes with the coefficients, and evaluation at any $B^{a_j}$ is unambiguous. For each fixed integer l, form the product over t of $Q_a^t R_{C_t l}Q_a^{-t}$, where $R_v$ is the full collective loop. Its defect on X is $O_{a,l}(b)$: the elementary windings generate every fixed integer winding by actual fixed-loop multiplicativity and inverse comparison, and the conjugated defect gains at most $2t r$ by the quasimode triangle. Exact covariance on each leg replaces its winding by $B^{t a_j} C_t l$; multiply the finitely many actual loops and use subcritical multiplicativity. The resulting product acts on leg j by winding $P(B^{a_j})l$ up to operator error $O(N^{-\beta})$. On every leg outside the exponent class $A=\{j:a_j=a_0\}$ this winding is zero, so that action is identity. On A the integer matrix $P(B^{a_0})$ is invertible over the reals: B is diagonalizable with distinct positive eigenvalues $\lambda,\lambda^{-1}$, and $a_0\ne b'$ makes both eigenvalues of $B^{a_0}-B^{b'}$ nonzero. Its image includes $M\mathbb Z^2$ for $M=|\det P(B^{a_0})|$ by the integer adjugate. Thus for every fixed $w\in M\mathbb Z^2$, the loop supported precisely on A has defect $\le C_{a,w}b$.

For several fixed profiles iterate the same construction on a previously extracted class A using its extracted sublattice $M\mathbb Z^2$. The coefficients $C_t$ are integral matrices and preserve this sublattice, so each factor is available with the already obtained bound. The new image contains $M|\det P(B^{a_0})|\mathbb Z^2$ on the intersection. Inductively every nonempty class of the **full exponent profile** $$(a_j^{(1)},\ldots,a_j^{(s)})$$ has independent actual holonomy defects bounded by $C_{w}b$ for all fixed $w$ in a finite-index square sublattice $M_A\mathbb Z^2$. Unlike the earlier subsets-only extraction, there is no assumption that the clock exponents are 0 or 1. No uniformity is claimed in the chosen integers or their number.

#### Pair and singleton class consequences with the common-clock quasimode.

Include the full common clock among the given profiles, or separately assume its quasimode residual $r_{\rm all}$ and add it to b. Assume additionally the common polynomial frame RMS defect $d$ tends to zero. Then every one-leg Husimi marginal tends to actual area. For a fixed profile class A, its extracted loop invariances give in the classical limit $$\sum_{j\in A}\epsilon_j h(z_j)\in \tfrac1{M_A}\mathbb Z^2/\mathbb Z^2,$$ by the principal characters at the two fixed windings $M_A e_1,M_A e_2$. Here $\epsilon_j$ denotes the outgoing/incoming sign, not the defect variable $\epsilon$. The class total lies in a finite torsion group preserved by L; some fixed power of L is identity on that group. The common-clock quasimode makes the limiting measure invariant under the common $F$, hence under that power. On every positive torsion component, normalized restrictions have all marginals dominated by area and invariant under a fixed positive power of F, which is ergodic by mixing. Thus every such marginal is area.

A singleton class is impossible (its conjugacy coordinate would be finite). A class consisting of two same-sign endpoints is impossible by §1's absence of every reflection, as their two conjugacy coordinates would sum to the same fixed torsion s. A class consisting of one outgoing and one incoming endpoint has classical pair equality because the fixed conjugacy difference is a translation symmetry of $\mu$, hence zero by §1. All these statements give a uniform positive obstruction $d+\epsilon+\sum_i r_i+r_{\rm all}\ge c$ whenever a singleton or same-sign pair class occurs, by compactness and contradiction, for the fixed profiles. No numerical onset is claimed.

For an opposite-sign pair class there is also the already audited quantitative **quantum** norm conclusion. Its extracted $M_A w$ invariance and fixed-loop multiplicativity imply $\|((R_v^A)^{M_A}-I)X\|\le C b$ for the two nonzero-mean anchor v's. Apply the finite roots-of-unity filter argument of the subset-clock intersection theorem, with $M_A$ in place of $2^s$ (its proof only uses a fixed finite M and $B^t=I\bmod M$). The common Q clock is a containing clock acting by one U on all endpoints, so its spectator eigenphase fibre argument applies unchanged. It yields $$\|((I-P_{\rm sc,A})\otimes I)X\|
       \le C_P\{(\log N)^2 b+(\log N)d+(\log N)^{-P}\},$$ for every fixed P, using the actual arbitrary-phase spectator-stable scalar one-copy gap. If every profile class is of size at most two, the only possible near-invariant configurations are exactly the opposite-sign pairs, and iterating their mutually commuting scalar projections gives norm closeness to the corresponding single place-permutation state with the sum of these bounds.

#### Scope.

The generic common near-total-charge condition has all endpoint profiles equal. Additional independent clock constraints are necessary in this argument and have not been derived from that generic condition or from collective holonomy alone. It supplies a general arithmetic-geometric obstruction mechanism for families with several integer phase relations and includes arbitrary clock exponents but does not solve the full Heisenberg-scale BGS limit.
