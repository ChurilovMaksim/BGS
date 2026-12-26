# Polynomial short-loop flatness and actual high-tensor slow modes of native short bridges

**Status.** The short-real-leaf flatness estimate and the high-sector bridge upper bound below are unconditional for the literal fixed map, using the specified earlier native operator identities. They give a genuine limitation of extracting a Heisenberg-sufficient positive bridge gap from a too-short free word segment. They do **not** preclude a larger-clock bridge gap, do not evaluate the non-adjoint two-color moment at that larger scale, and do not give a pinned BGS counterexample. Registry: BGS-TRACE-1565.

## 1. Physical inputs and normalized short holonomies

Fix the literal $N=41^n$, $\tau=10^{-80}$ family, dual toral automorphism $B$, and $\lambda=3+2\sqrt2$. Work on the real cover in the exact fractional Weyl charts. Common scalar factors of the projective one-step map are immaterial; choose the standard unwrapped normalized form
$$V(x)=K_x M_N,\qquad K_x=\exp(iN\tau G(x)),$$
where $G(x)$ is the genuine finite Fourier Hamiltonian in these charts. Its coefficients are the fixed literal coefficients times translation characters in $x/N$ (allowing the one fixed convention-dependent linear change of the dual variable). In particular $G(x)$ is Hermitian for real $x$ and has fixed finite Weyl support. All real derivatives considered below are on this cover before quotienting by the dual lattice.

Use the homogeneous operator commutator seminorm $\mathfrak d(A)=p_1\|[W_{e_1},A]\|+p_2\|[W_{e_2},A]\|$ with the adapted fixed positive Perron weights from TRACE-1290. Let
$$\Lambda=\lambda^{1+10^{-70}},\qquad
b_\tau=\log\lambda/\log\Lambda=(1+10^{-70})^{-1}>1/2.$$
To distinguish the holonomy notation $W_l$ from elementary physical Weyls below, write $T_a$ for physical Weyls in proofs. Thus the elementary operators in $\mathfrak d$ are $T_{e_1},T_{e_2}$.

The pinned source dependencies on main `91d25a6b39052faefd2650cfec09c28cf475b730` are:

1. [TRACE-1290, smooth-Weyl subsection §6, equations (13)--(20), and the all-twist extension](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_uniform_near_peripheral_holonomy_bounds_and_obstructions.md). We use the exact unwrapped Weyl telescope, homogeneous adapted seminorm growth under the bare map and all translated kicks, and the relative-kick commutator Duhamel equation. The same source §3 gives the exact normalized stable-factor recurrence and the uniform geometric true holonomy tails on the real cover. In particular with $P_j(x)=V(B^{j-1}x)\cdots V(x)$, for a real stable displacement $b$ the normalized finite stable holonomy is $P_j(x+b)^*P_j(x)$. Its unitary limit differs from this finite product by at most $C\tau |b|\lambda^{-j}$. The negative-time unstable statement is identical. These normalized charts are not arbitrary global trivializations.
2. [TRACE-1522, §1: exact individual leaf composition and covariance](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_full_bloch_holonomy_group_prime_power_monodromy.md). The true homoclinic loop is $W_l=S_l^*U_l$ for stable real displacement $P_s^Bl$ and unstable real displacement $-P_u^Bl$, with equal physical endpoint modulo the dual lattice.
3. [TRACE-1249 §§2--3: true Markov charts and future gauge](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_exact_quantum_modulus_pressure_zero_bloch_transfer.md), with the uniform finite true-unitary representative approximants of TRACE-1290, used in the two-color bridge comparison below.
4. [TRACE-1298: exact collective permutation invariant spaces](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_all_fixed_degree_stationary_gap_and_independent_pair_clock_rigidity.md), used only for the multiplicities of trivial and adjoint isotypic sectors.

All chart transports and the one-copy leaf holonomies in physical fibres are denoted by $S_b(x),U_c(x)$ for real stable $b$ and real unstable $c$. Their normalized matrices on the real fractional cover are denoted by $\widehat S_b(x),\widehat U_c(x)$. Any Weyl central factors introduced by the choice of projective lifts disappear in the balanced actions. Operator inequalities for normalized matrices below use these standard coherent fractional charts.

### Theorem 1 (power-small base variation and bounded local rectangle curvature)

For every fixed bound on the real displacements $b,c$ and on the base increment $p$, the true normalized stable and unstable holonomies, uniformly over real base lift $x$, satisfy
$$
\|\widehat S_b(x+p)-\widehat S_b(x)\|_{\rm op}
\le C |b|(1+|p|)N^{-b_\tau},
$$
and similarly for $\widehat U_c$ with $|c|$ in place of $|b|$. In addition
$$\mathfrak d(\widehat S_b(x))\le C|b|N^{-b_\tau},\qquad
\mathfrak d(\widehat U_c(x))\le C|c|N^{-b_\tau}.$$
Consequently in each fixed balanced degree $r$ the two physical leaf paths around a bounded rectangle differ by a power-small operator error:
$$
\boxed{\
\left\|\rho_r(S_b(x+c)U_c(x))-
\rho_r(U_c(x+b)S_b(x))\right\|_{\rm op}
\le C_r N^{-(2b_\tau-1)} .
\ }$$
Both products depart at the same physical base point and arrive at the same physical endpoint. Here $\rho_r$ on a fibre transport denotes its balanced action between the corresponding tensor fibres. This is a fixed bounded real rectangle estimate, not a uniform flatness assertion for macroscopic growing-winding rectangles.

**Proof.** We give the derivative argument explicitly because a dimension-independent log-Lipschitz bound alone is insufficient for the claimed smallness.

In the following bounds $x,d,p$ are dual coordinates; the associated translation of the finite Hamiltonian is in $x/N$. Fixed Fourier support and (13) of TRACE-1290 give
$$
\begin{split}
\|\partial_p G(x)\|&\le C|p|/N,&
\mathfrak d(\partial_p G(x))&\le C|p|/N^2,\\
\|\partial_p(G(x)-G(x+d))\|&\le C|p||d|/N^2,\qquad
\|[G(x)-G(x+d),A]\|&\le C|d|\mathfrak d(A)/N.
\end{split}$$
For example the mixed bound is the product of the exact derivative multiplier $O(|p|/N)$ and the translation-character difference $O(|d|/N)$ on each fixed Fourier term. These inequalities are uniform over all real base lifts. There is no finite-symbol approximation of the exponential.

Write $K_{x,s}=\exp(iNsG(x))$ and let $L_{x,s}(p)=-i(\partial_pK_{x,s})K_{x,s}^*$ be its arrival-frame Hermitian logarithmic derivative. The exact Duhamel derivative formula, with homogeneous seminorm growth (15) applied to $\partial_p G$, gives
$$\|L_{x,s}(p)\|\le C |s||p|,\qquad
\mathfrak d(L_{x,s}(p))\le C|s||p|/N$$
for $|s|\le\tau$ (uniform fixed constants). Now let $Y_s=K_{x+d,s}^*K_{x,s}$ and $D_s=K_{x,s}^*(G(x)-G(x+d))K_{x,s}$. Then
$$\partial_s Y_s=iN Y_s D_s.$$
Differentiating $D_s$ in base direction $p$ gives inside a unitary conjugate the direct derivative of $G(x)-G(x+d)$ and, up to sign, its commutator with $iL_{x,s}(p)$. Therefore the preceding four Fourier inequalities yield
$$\|\partial_p D_s\|\le C |p||d|/N^2$$
(the commutator term is bounded by $C|d|\mathfrak d(L_{x,s}(p))/N$). Differentiating the exact right-ordered equation for $Y_s$ and removing its unitary homogeneous propagator now gives
$$\boxed{\quad
\|\partial_p(K_{x+d}^*K_x)\|\le C\tau |p||d|/N.
\quad}$$
Here $d$ is held fixed in this base derivative. Multiplying by the fixed bare matrices does not change the norm estimate.

For the chronological word $P_j(x)=V(B^{j-1}x)\cdots V(x)$ put $L_j(x;p)=-i(\partial_pP_j(x))P_j(x)^*$. The arrival logarithmic derivative of its $k$th local factor has seminorm at most $C|B^k p|/N$, and the subsequent chronological conjugations amplify the seminorm by at most $\Lambda^{j-1-k}$, by (14)--(16) of TRACE-1290, uniform under translated kicks. Hence the exact product derivative gives
$$
\mathfrak d(L_j(x;p))
\le\frac{C}{N}\sum_{k=0}^{j-1}|B^kp|\Lambda^{j-1-k}
\le C' |p|\Lambda^j/N .
$$
The last geometric sum uses $\Lambda>\lambda$; its fixed constant can be large because the literal coupling is tiny but is independent of $N,j,x$.

For stable $b$ the normalized recurrence has right factors
$$F_j(x,b)=P_j(x)^* E_j(x,b)P_j(x),\qquad
E_j(x,b)=V(B^j(x+b))^*V(B^jx),$$
so $\widehat S_{b,J}(x)=P_J(x+b)^*P_J(x)$ is an ordered product of these $J$ unitary factors. The exact base derivative of $F_j$ is unitarily equivalent to
$$\partial_p E_j(x,b)+i[E_j(x,b),L_j(x;p)]$$
up to a harmless overall convention for the sign of the commutator. For the first term use the boxed base derivative estimate with $d=B^jb$ and local direction $B^jp$. Since $b$ is stable, it is at most $C|b||p|/N$. For the second, the relative-kick commutator bound (19) of TRACE-1290, whose physical displacement argument is $d/N$, gives
$$
\|[E_j,L_j]\|
\le C|B^jb|\mathfrak d(L_j)
\le C |b||p|\lambda^{-j}\Lambda^j/N .
$$
The fixed bare conjugation in $E_j$ only multiplies the seminorm constant by the fixed $\lambda$. Thus the conjugation derivative, not only the derivative of the individual translated kick, is controlled without an exponentially large uncontrolled norm of $L_j$.

Integrate the derivative along the base increment $p$, and telescope the product of normalized unitary factors. Summing the geometric estimates and adding the two genuine stable tails gives for every $J\ge1$
$$
\|\widehat S_b(x+p)-\widehat S_b(x)\|
\le C |b||p|(\Lambda/\lambda)^J/N+C|b|\lambda^{-J}.
$$
The fixed geometric constant includes the sum of the direct terms $1/N$. Choose $J=\lfloor\log N/\log\Lambda\rfloor$. Then $\Lambda^J/N\le1$ and $\lambda^{-J}\le C N^{-b_\tau}$, proving the stable base variation. For negative time the local inverse word is $V(B^{-1}x)^*$, with a fixed base linear change. The reversed relative translated kick is $K_{x+d,\tau}K_{x,\tau}^*=Y_{-\tau}$, with the same derivative estimate from the boxed Duhamel argument for negative signed time. The arrival logarithmic derivative of $V^*$ is the negative of that of $V$ conjugated by $V^*$, so the homogeneous inverse seminorm bound in TRACE-1290 costs only a fixed factor. The fixed base linear change also costs a fixed factor. Since unstable displacements contract under $B^{-1}$ and $|B^{-j}p|\le C\lambda^j|p|$, the identical calculation proves the unstable assertion.

The seminorm estimates can be checked directly from the same recurrence without derivatives. For arbitrary matrix $A$, (19), homogeneous propagation, and the true stable tails give
$$
\|[\widehat S_b(x),A]\|
\le C|b|(\Lambda/\lambda)^J\mathfrak d(A)
       +C|b|\lambda^{-J}\|A\|.
$$
The unstable version is identical. With the choice $A=T_{e_i}$, whose seminorm is $O(N^{-1})$, and the same $J$, these imply both asserted leaf seminorms. With the choice $A=\widehat U_c(x)$, a unitary of seminorm $O(|c|N^{-b_\tau})$, they give
$$
\|[\widehat S_b(x),\widehat U_c(x)]\|
\le C |b||c|N^{1-2b_\tau}+C|b|N^{-b_\tau}.
$$
Finally the two real rectangle products have normalized balanced coordinate matrices given by the two orders of the normalized factors at bases $x+c,x$ and $x+b,x$, respectively. Replace the first-factor bases by $x$ using the proved base variation; the remaining difference is the commutator just estimated. Any fractional Weyl central cocycle is scalar and vanishes in balanced tensor action. Since $2b_\tau-1<b_\tau$ and balanced tensor telescoping costs a fixed factor $C_r$, the boxed rectangle estimate follows. $\square$

## 2. A common starting winding panel across *all* terminal words

The same-endpoint two-color winding theorem uses a different reference path for each terminal word. To estimate a bridge minimum on a single departing vector, this is not enough. Theorem 1 permits reference alignment across different terminal words with power-small error.

Use the genuine finite length-$v$ unitary representative future cocycle and length-$(v-1)$ word states of TRACE-1290. Take $t\ge v-1$. Fix one start state $s$, and choose a single reference admissible path $P_0$ of length $t$ ending at some terminal state $q_0$. For every possible terminal state $q$ choose a fixed admissible infinite future continuation of $q$; use the same deterministic common initial past for the first symbol of $s$ for **all** paths. These additions do not change the finite representative products $M_{v,P,r}$. They define canonical starting representatives $\xi_P$ on the same local unstable plaque, with $\xi_P=\xi_0+b_P$ for real unstable $|b_P|\le C\lambda^{-(v-1)}$, where $\xi_0=\xi_{P_0}$. At date $t$, each physical point $\eta_P=B^t\xi_P$ is stable-related to the canonical terminal representative $\zeta_q$ by a bounded real stable displacement $c_P$. For the reference write $\eta_0,c_0,\zeta_0$.

For each $q$, choose one bounded real lift of $\zeta_q-\zeta_0$ and decompose it as $a_q+b'_q$ with stable $a_q$, unstable $b'_q$. Both are uniformly bounded on the compact torus. Thus $\eta_P-\eta_0\equiv b'_q+d_P$, where $d_P=a_q+c_0-c_P$ is stable and bounded. Put
$$
n_P=B^t b_P-b'_q-d_P\in\mathbb Z^2,\qquad l_P=-B^{-t}n_P .
$$
These are genuine unwrapped integer labels. The corrected unstable start displacement $b_{P,*}=-P_u^B l_P=b_P-B^{-t}b'_q$ and the stable terminal displacement $B^tP_s^B l_P=d_P$ are exact. They give a true homoclinic point $\widetilde\xi_P=\xi_0+b_{P,*}$, whose terminal point $\widetilde\eta_P=B^t\widetilde\xi_P$ agrees with $\eta_0+d_P$ modulo the torus. The gap from the corrected trajectory to the actual trajectory of $P$ is initially the small unstable $B^{-t}b'_q$ and terminally the bounded unstable $b'_q$.

In each fixed balanced degree there is a starting chart unitary $C_s$ and, for each terminal word, a unitary $G_q$ from reference terminal to that terminal gauge, independent of path $P$ ending there, for which
$$\boxed{\quad
\|M_{v,P,r}-G_q M_{v,P_0,r} C_s\rho_r(W_{l_P}(\xi_0))C_s^*\|_{\rm op}
\le \varepsilon_{N,v,t},
\quad}$$
where
$$\varepsilon_{N,v,t}\le C_r\left(
\lambda^{-(v-1)}+\lambda^{-t}+N^{-(2b_\tau-1)}+t e^{-bv}
\right)$$
and $b>0$ is the fixed representative Hӧlder exponent. All paths across all $q$ satisfy the common rectangle bound
$$|P_u^B l_P|\le C\lambda^{-(v-1)},\qquad |P_s^B l_P|\le C\lambda^t.$$

**Proof.** In physical one-copy projective notation the true future product for a path $P$ is $S_{c_P}(\eta_P)V_{\xi_P}^{(t)}$ from its canonical initial representative to $\zeta_q$; this is the exact stable gauge as in the same-endpoint two-color winding proof. Initial chart comparison is by $T_{b_P}$ with identity balanced coordinate matrix because all canonical starts have the same past and initial word (take $v$ larger than the fixed centered-chart window radius). Use
$$T_{b_P}=T_{B^{-t}b'_q}T_{b_{P,*}}$$
up to central scalar (the displacements are collinear). Replace $T_{B^{-t}b'_q}$ by its true small unstable transport at cost $C\lambda^{-t}$; exact unstable covariance then gives
$$
V_{\xi_P}^{(t)} T_{b_P}
=U_{b'_q}(\widetilde\eta_P) V_{\widetilde\xi_P}^{(t)}T_{b_{P,*}}
+O_{\rm op}(\lambda^{-t})
$$
up to the same projective convention. Theorem 1 compares the bounded rectangle at the terminal end:
$$
S_{c_P}(\eta_P)U_{b'_q}(\widetilde\eta_P)
=
U_{b'_q}(\widetilde\eta_P+c_P)S_{c_P}(\widetilde\eta_P)
+O_{\rm op}(N^{-(2b_\tau-1)})
$$
in the fixed balanced action. Here $\widetilde\eta_P+c_P=\zeta_0+a_q$ is independent of $P$ ending in $q$. The exact stable leaf composition
$$S_{c_P}(\widetilde\eta_P) S_{d_P}(\eta_0)
=S_{a_q}(\zeta_0)S_{c_0}(\eta_0)$$
then gives the common endpoint factor
$$U_{b'_q}(\zeta_0+a_q)S_{a_q}(\zeta_0):E_{\zeta_0}\to E_{\zeta_q}.$$
Its matrix in the two true terminal charts is $G_q$. All remaining relative physical factors after removing the reference true product are
$$
(V_{\xi_0}^{(t)})^* S_{d_P}(\eta_0)^*
      V_{\widetilde\xi_P}^{(t)}T_{b_{P,*}}
=S_{l_P}(\xi_0)^*T_{b_{P,*}},
$$
by exact stable covariance. The true unstable leg $U_{l_P}(\xi_0)$ differs from $T_{b_{P,*}}$ by $C|b_{P,*}|=O(\lambda^{-(v-1)})$ in operator norm. This yields exactly $S_{l_P}^*U_{l_P}=W_{l_P}$ with the claimed residual. Conversion to the true finite unitary representatives at both reference and test paths costs $Ct e^{-bv}$ by the product telescope and preserves the common endpoint factors; $C_s$ is the true initial chart identification. The rectangle bound follows immediately from the two lift equalities. $\square$

In particular the conditional mean $B^{(r)}_{s,q}(t)$ for every $q$ is, after the common start conjugation and a terminal left unitary, approximated by a uniform winding panel in **one reference departing fibre for each $s$**, not different reference fibres for different $q$. Uniformity of the path weights follows from Parry endpoint telescoping, though the following upper bound on the bridge loss does not require uniform weights.

## 3. Actual polynomially many high-sector slow bridge modes

Use normalized Hilbert--Schmidt inner product $\langle A,B\rangle=\operatorname{Tr}(A^*B)/N$ on $\mathcal K=\operatorname{End}(\mathbb C^N)$, and its product on $\mathcal K^{\otimes2}$; this is unitarily equivalent to the earlier ordinary normalization and does not change any bridge eigenvalues. In degree two let $\mathcal V_{\mathrm{high}}$ be the orthogonal complement of the full trivial and traceless adjoint isotypic subbundles. Let $P_{\rm high}$ be its orthogonal projection. It commutes with every collective action of a unitary. By the exact invariant dimensions of TRACE-1298 (two degree-two and six degree-three invariants), the degree-two trivial multiplicity is two and the adjoint multiplicity four, because $\mathcal K=\mathbf1\oplus\mathcal K^0$ is the self-dual sum of the scalar and irreducible traceless adjoint representations.

We first describe an explicit high-sector family in every physical fibre. Use a normalized Weyl basis $T_a$, and choose nonzero centered labels $a,b$ with $a+b\neq0\pmod N$. Four isometric traceless adjoint intertwining embeddings are
$$
j_1(A)=I\otimes A,\quad j_2(A)=A\otimes I,\quad m^*(A)/N,\quad m_{\rm op}^*(A)/N,
$$
where $m(A\otimes B)=AB$, $m_{\rm op}(A\otimes B)=BA$. Indeed $mm^*=m_{\rm op}m_{\rm op}^*=N^2I$ by counting the $N^2$ Weyl pairs of each total label. The cross map $m m_{\rm op}^*$ vanishes on traceless matrices by the exact Weyl commutation character sum: on $T_c$ with $c\neq0$, its coefficient is a sum of the nontrivial Weyl conjugation character of $c$ over all $N^2$ labels. The two $j$ embeddings are orthogonal on traceless inputs. Their respective overlaps with each of $m^*/N,m_{\rm op}^*/N$ are $I/N$, since $m j_i=m_{\rm op}j_i=I$. Thus their multiplicity Gram is
$$
\begin{pmatrix}
1&0&1/N&1/N\\0&1&1/N&1/N\\
1/N&1/N&1&0\\1/N&1/N&0&1
\end{pmatrix}
$$
tensored with the traceless identity. Its eigenvalues are $1,1,1-2/N,1+2/N$. They span the four full adjoint copies because they are independent and the multiplicity is exactly four.

The vector $Y_{a,b}=T_a\otimes T_b$ is orthogonal to the two trivial place permutations: the identity trace factors vanish because both labels are nonzero, and pairing with swap is proportional to $\operatorname{Tr}(T_aT_b)=0$ because the total label is nonzero. Its two direct scalar-leg adjoint projections vanish, and the two multiplication embedding coefficients each have norm $1/N$ (the total label Weyl times a phase). The inverse Gram bound therefore proves the uniform exact estimate
$$\|(I-P_{\rm high})Y_{a,b}\|^2\le \frac{2}{N^2(1-2/N)}.$$
In particular its high projection is nonzero with norm $1-O(N^{-2})$. A simpler exact high example is the antisymmetric tensor $(T_e\otimes T_{2e}-T_{2e}\otimes T_e)/\sqrt2$ for a primitive fixed label $e$, since both multiplication outputs then cancel and both scalar-leg coefficients and trivial traces vanish.

### Theorem 2 (short free-bridge high spectral obstruction)

Fix nonnegative $\alpha$ and positive $\kappa$ with
$$\alpha+\kappa<b_\tau-\tfrac12.$$
For logarithmic memory $v=\lceil C_v\log N\rceil$ with fixed $C_v$ sufficiently large and clocks
$$v-1\le t\le v-1+\frac{2\alpha\log N}{\log\lambda}+C_0$$
($C_0$ fixed), the degree-two bridge form $H_{s,t}$ on $\mathcal V_{\mathrm{high}}$, at **every** start $s$, has at least $cN^{4\kappa}$ eigenvalues of size at most
$$
C\left(N^{\alpha+\kappa-b_\tau}+\lambda^{-(v-1)}
 +\lambda^{-t}+N^{-(2b_\tau-1)}+t e^{-bv}\right)^2=o(N^{-1}).
$$
All constants may depend on the fixed exponents, the clock additive bound and the literal map. In particular the averaged minimum bridge gap on the full degree-two complement is $o(N^{-1})$ in these short free-clock bands. It cannot satisfy the sufficient Heisenberg-compatible bridge lower bound $N\bar h(t)/((t+v)\log N)\to\infty$ there.

**Proof.** Choose the common reference path for each start as in §2. Balance its common winding rectangle by integer $u$ nearest $(t+v-1)/2$; changing this time by a bounded integer if needed keeps $0\le u\le t$. At centre fibre $B^u\xi_0$, every winding label $B^u l_P$ has Euclidean norm at most
$$R=C\lambda^{(t-v+1)/2}\le C'N^\alpha.$$
By the **actual uniform all-twist** commutator estimate (21) of TRACE-1290 and the exact physical Weyl telescope (13), for every such $l$ and every label $a$ of size $O(N^\kappa)$,
$$\|[W_l,T_a]\|_{\rm op}\le C(1+|l|)|a|N^{-b_\tau}\le C'N^{\alpha+\kappa-b_\tau}.$$
Here the elementary-axis commutator estimate extends to all centered labels by taking their ordinary integer Weyl products; no growing-symbol approximation is claimed. Consequently each $Y_{a,b}$ made of two labels of size $O(N^\kappa)$ has simultaneous balanced degree-two defect $O(N^{\alpha+\kappa-b_\tau})$ for all windings of the balanced panel, by the tensor product difference formula. Its normalized high projection has the same upper bound up to $1+O(N^{-2})$, because $P_{\rm high}$ commutes with each actual collective holonomy. Transport this projected vector back through the genuine reference $u$-step unitary and the common start chart, producing a high unit vector $X_{s,a,b}$ independent of terminal word. Exact loop covariance transports all its winding defects from the common balanced panel to the original common departing panel.

The operator comparison of §2 now says that for each fixed $q$ all $M_{v,P,2}X_{s,a,b}$ with $P:s\to q$ lie within distance
$$\delta_N=C N^{\alpha+\kappa-b_\tau}+\varepsilon_{N,v,t}$$
of the same unit vector $G_q M_{v,P_0,2}X_{s,a,b}$. Conditional Hilbert-space variance is at most the mean squared distance to any fixed candidate value. Since all path matrices are unitary and $X_{s,a,b}$ has norm one,
$$
\langle X_{s,a,b}, H_{s,t}X_{s,a,b}\rangle
=\sum_q p_t(s,q)\left(1-\|B^{(2)}_{s,q}(t)X_{s,a,b}\|^2\right)
\le\delta_N^2 .
$$
This is where using only separate reference panels depending on terminal word would not suffice; the common reference alignment gives a single test vector for all endpoint terms.

There are at least $cN^{4\kappa}$ distinct ordered pairs $(a,b)$ of small labels in a fixed square of radius $\lfloor N^\kappa\rfloor$, with $a,b,a+b$ all nonzero modulo $N$. The vectors $Y_{a,b}$ are orthonormal. Their projected-normalized high vectors have frame sum at most $2I$ for sufficiently large $N$ because orthogonal projection can only lower the frame operator and their original projected norms are all at least $1/\sqrt2$. Common unitary transport preserves that bound. The spectral projector of $H_{s,t}|_{\rm high}$ to $[0,2\delta_N^2]$ captures at least half the mass of each of these unit vectors by its positive Rayleigh bound. Summing the captured masses, at most twice the projector rank by the frame bound, proves the claimed $cN^{4\kappa}$ multiplicity. Finally $b_\tau>0.999$, so $2b_\tau-1>1/2$; the clock and exponent assumptions make the small-winding term $o(N^{-1/2})$. Take the fixed $C_v$ sufficiently large to make the memory errors $\lambda^{-v}+t e^{-bv}$ smaller than $N^{-1/2}$ by a power. The squared bound is therefore $o(N^{-1})$, uniformly in the chosen band. $\square$

## 4. Relation to the exact native modular innovation gap and remaining problem

The actual [TRACE-1338](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_modular_innovation_matched_mixing_and_cyclic_near_pairing.md) modular innovation channel has a strong logarithmic-block norm gap on the complement of its two scalar/traceless-projector invariants. Its arithmetic block mechanism uses the exact prime-power cat lift $A^5=I+41C$, invertible $C\bmod41$, and actual macro-difference and zero-total unistochastic contractions. This does not by itself estimate the bridge form here. The modular mask identity averages phases of **per-step modular innovation labels**, equivalently a uniform average of independently gauge-conjugated translated kick matrices with a common test vector. A true Bloch section on the real cover is equivariant under integer changes of physical Bloch twist; one cannot hold its vectors constant under those deck gauge changes. Theorem 2 in fact demonstrates that the actual high bridge retains polynomially many very small loss modes for sufficiently short free word segments, despite the available matched modular innovation contraction. The latter is a different, positive, projected history channel. An eventual useful high bridge lower still requires a genuine transfer estimate from physical common-endpoint relative holonomies to that or another high-sector mixing mechanism.

Theorem 2 limits a **clock scale** only. The free segment can be enlarged to exceed the stated band, and the high bridge Gram may then grow. Earlier fixed-fibre subcritical smooth-Weyl tests did not impose the full common-endpoint bridge condition, and the memory-driven unique-path obstruction ended at the word length; the argument here extends the small-loss obstruction to a nontrivial logarithmic free segment, using a common reference across different terminal words and exact high-sector projection. There is no conclusion about full Heisenberg transfer eigenvalues. In particular neither an eigenvalue nor a long-clock high bridge gap has been obtained.

### Suggested finite checks and formalization boundary

- Differentiate $Y_s=K_{x+d,s}^*K_{x,s}$ and its base derivative using the stated right-ordered equation; verify both direct Fourier differences and the transported-generator commutator in $\partial_pD_s$. The factor $N^{-1}$ in the final derivative uses the physical shift $d/N$, not $d$.
- Verify the arrival-log-derivative sum for $P_j$ and the two terms in $\partial_p(P_j^*E_jP_j)$. Use the exact homogeneous seminorm on the logarithmic derivative, not a large ordinary derivative norm.
- Check the sign relation $n_P=B^tb_P-b'_q-d_P$, $l_P=-B^{-t}n_P$, $-P_ul_P=b_P-B^{-t}b'_q$, $B^tP_sl_P=d_P$ and the ordering of the fixed endpoint factor $U_{b'_q}S_{a_q}$ in the common reference comparison.
- A preliminary finite numerical algebra guard using the exact odd-Weyl character formulas in dimensions $3,5,7,9,41$ tested 190 nonzero total labels. The maximum multiplicity Gram matrix discrepancy from the displayed $4\times4$ formula was $8.85\cdot10^{-16}$; the smallest eigenvalue minus $(1-2/N)$ differed by at most $5.56\cdot10^{-16}$ on the negative side. The normalized projection tests obeyed $\|(I-P_{\rm high})Y\|^2\le 2/[N^2(1-2/N)]$ throughout. This check is not a numerical test at the literal coupling $10^{-80}$, which cannot be resolved by ordinary floating-point holonomy differentiation.
- Suitable exact finite Lean guards are the derivative-free seminorm/telescope inequalities, geometric-factor summations, scalar positive variance bound, inverse multiplicity Gram spectrum, and frame trace/rank counting. They do not prove the earlier physical semiclassical or native holonomy input theorems by themselves.
