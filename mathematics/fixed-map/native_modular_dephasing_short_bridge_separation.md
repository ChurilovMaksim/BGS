# Exact modular innovation dephasing versus native Bloch bridge survival

**Registry:** BGS-TRACE-1580.


**Status.** This draft identifies the exact physical operation implemented by the matched modular innovation channel of TRACE-1338 and proves a quantitative native separation from the true two-copy short-free-clock bridge Gram matrices, even on the exactly zero modular difference sector where the matched channel has its strongest gap. It does not establish a larger-free-clock bridge gap and is not a counterexample to Heisenberg-time compatible moment mixing or pinned BGS.

## 1. Exact gauge identity and the independent insertions required by modular matching

Use the unchanged literal unitary $U_N=e^{iN\tau A_N}M_N$, ordinary Weyl label map $A$ in the convention of [TRACE-1338](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_modular_innovation_matched_mixing_and_cyclic_near_pairing.md), and $Q_N=\operatorname{Ad} U_N$ on the ordinary normalized Weyl Hilbert space $\mathcal K$. Write $T_a$ for physical Weyls and $D_a=\operatorname{Ad}T_a$ for their adjoint matrices. They satisfy
$$D_aT_l=\chi_a(l)T_l,$$
where $\chi_a(l)$ is the usual nondegenerate additive Weyl character on $(\mathbb Z/N)^2$. Let $\beta$ be the exact dual automorphism specified by
$$\chi_{\beta(a)}(l)=\chi_a(Al).$$
For the symplectic Weyl character $\chi_a(l)=e^{2\pi i\omega(a,l)/N}$ this is $\beta=A^{-1}$. This formulation removes any ambiguity between the dual-coordinate and ordinary-label transpose conventions.

Let $L_u$ be the exact modular innovation masks of TRACE-1338, with matrix entries $(L_u)_{l',l}=\mathbf1_{l'=Al+u\;\mathrm{mod}\;N}(Q_N)_{l',l}$. Define the unitary adjoint family
$$Q_N(a)=D_a^*Q_N D_{\beta(a)}.$$
Then, exactly,
$$\boxed{\quad
 Q_N(a)=\sum_{u\in(\mathbb Z/N)^2}\overline{\chi_a(u)} L_u .
\quad}$$
Indeed the matrix element is $\overline{\chi_a(l')}\chi_{\beta(a)}(l)(Q_N)_{l',l}=\overline{\chi_a(l'-Al)}(Q_N)_{l',l}$. At the physical one-copy level $Q_N(a)$ is the adjoint of $T_a^*U_NT_{\beta(a)}$. By the bare metaplectic Weyl covariance $M_NT_{\beta(a)}M_N^*=T_a$ up to scalar, this is $T_a^*e^{iN\tau A_N}T_a M_N$ up to the same scalar: the genuine translated-kick map, not an independently chosen physical Fourier amplitude.

With $\mathcal T=Q_N\otimes\overline{Q_N}$, $\mathcal D_a=D_a\otimes\overline{D_a}$, and the matched channel $\mathcal M=\sum_u L_u\otimes\overline{L_u}$, orthogonality of the exact Weyl characters gives
$$\mathcal M=N^{-2}\sum_a Q_N(a)\otimes\overline{Q_N(a)}
=N^{-2}\sum_a\mathcal D_a^*\mathcal T\mathcal D_{\beta(a)}.$$
This identity is on the physical finite Weyl Hilbert spaces, with exact modular innovations, not integer unwrapped net-deck indices.

The following product identity makes the required decoupling precise. Take independent uniform $a_1,\ldots,a_m\in(\mathbb Z/N)^2$, and define $z_j=\beta(a_{j+1})-a_j$ for $1\le j<m$. Multiplying all actual one-step translated-kick factors gives
$$\begin{split}
 Q_N(a_m)\cdots Q_N(a_1)
 =D_{a_m}^* Q_N D_{z_{m-1}} Q_N
             \cdots D_{z_1} Q_N D_{\beta(a_1)} .
\end{split}$$
This is just multiplication of the adjoining diagonal Weyl gauges. The map $(a_1,\ldots,a_m)\mapsto(a_m,z_{m-1},\ldots,z_1)$ is bijective, because the equation defining $z_j$ recovers $a_j$ backwards. Hence the internal $z_j$ and terminal $a_m$ are completely independent and uniform. After doubling and averaging, the identical expression with $\mathcal D,\mathcal T$ is the exact $\mathcal M^m$.

Thus modular matching is a physical word supplied with **independently inserted modular Weyl translations** between steps, with correlated boundary gauges. These insertions are not automatically present in an actual chronological Bloch return. Indeed for any genuine word of fibre maps $V_j:E_j\to E_{j+1}$ and any arbitrarily chosen unitary chart changes $C_j$, the changed matrices $C_{j+1}^*V_j C_j$ telescope exactly to the same physical word with only its starting and terminal chart factors. There is no surviving independent internal noise. In the special gauge sequence with $a_j=\beta(a_{j+1})$ all the $z_j$ in the displayed product vanish; summing over independent one-step translated-kick labels instead does *not* preserve that physical chronology. This is the exact gauge distinction between the matched CP channel and a true same-endpoint bridge.

For the d=0 modular difference projection $P_0$ of TRACE-1338, $\mathcal D_a P_0=P_0$ for every $a$, and the average of all $\mathcal D_a$ equals $P_0$, by character orthogonality. On both boundary $P_0$ spaces the two end gauges drop out. Summing the independent $z_j$ therefore gives the exact monitored product
$$\boxed{\qquad
P_0\mathcal M^mP_0=P_0\mathcal T P_0\mathcal T P_0\cdots P_0\mathcal T P_0 .
\qquad}$$
There are $m$ chronological $\mathcal T$ factors and $m+1$ projections. For a general difference block the exact deterministic permutation is $P_{Ad}\mathcal T P_d$, as in TRACE-1338. This recovers the source matched-block interpretation from the explicit independent-gate algebra, not from an assumed physical random-phase model.

## 2. A native short-clock nonapproximation on the matched channel's gapped zero block

Use the balanced-degree-two identification
$$\mathcal K\otimes\overline{\mathcal K}\simeq\mathcal K^{\otimes2},\qquad
\overline X\mapsto X^* .$$
It is linear on the conjugate Hilbert space and intertwines the adjoint action. It turns the ordinary Weyl **difference** label of TRACE-1338 into the summed total label in degree two. Write $\mathcal V_{\mathrm{high}}$ for the orthogonal complement of all trivial and adjoint isotypic subspaces of the collective degree-two action. The trace-normalized scalar/traceless-projector invariants of TRACE-1338 are precisely the two trivial degree-two permutation invariants under this identification.

We use the exact true all-terminal-word reference alignment and bounded-rectangle op-norm estimate in the independently audited short-free-clock obstruction proof (TRACE-1565, native high-tensor short-bridge obstruction). Its physical inputs are the native exact all-winding smooth-Weyl commutator estimate and uniform real-chart holonomy propagation of [TRACE-1290](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_uniform_near_peripheral_holonomy_bounds_and_obstructions.md), exact loop covariance of [TRACE-1522](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_full_bloch_holonomy_group_prime_power_monodromy.md), and the collective invariant-space description of [TRACE-1298](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_all_fixed_degree_stationary_gap_and_independent_pair_clock_rigidity.md). The same proof may be read directly as the common reference comparison for the genuinely unitary length-$v$ future representatives, with fixed alphabet and stable future gauge.

Let $H_{s,t}$ be the true degree-two positive bridge Gram loss on a departing word $s$, i.e.
$$ H_{s,t}=I-\sum_q p_t(s,q)B_{s,q}(t)^*B_{s,q}(t),$$
where $B_{s,q}$ is the true representative word mean conditioned on fixed endpoints. The all-q comparison provides a canonical starting reference $\xi_s$ and common balanced central date $u$ near $(t+v-1)/2$, with a single unitary identification $\mathcal U_s$ transporting the start gauge to the reference's true central physical fibre and identifying that fibre in its fractional Weyl chart. Define the positive centre-coordinate bridge survival
$$ S_{s,t}=\mathcal U_s(I-H_{s,t})\mathcal U_s^*.$$
This acts on the same standard Weyl Hilbert-space representation as $\mathcal M$ after the stated identification; it is **not** claimed that the native physical matrix at the reference twist is the zero-twist matrix used in $\mathcal M$.

### Proposition (strong finite native separation on the zero-total block)

Fix $0<\alpha<b_\tau-1/2$, where $b_\tau=(1+10^{-70})^{-1}$. Choose $v=\lceil C_v\log N\rceil$ sufficiently large and clocks
$$v-1\le t\le v-1+2\alpha\log_\lambda N+O(1).$$
Uniformly over all initial words $s$, there is a unit vector $Y\in P_0\mathcal V_{\mathrm{high}}$ such that
$$\langle Y,S_{s,t}Y\rangle\ge1-E_N,$$
with
$$E_N=C\left(
N^{\alpha-b_\tau}+\lambda^{-(v-1)}+\lambda^{-t}
+N^{-(2b_\tau-1)}+t e^{-bv}
\right)^2=o(N^{-1}).$$
In the same Weyl coordinates the actual matched modular channel of TRACE-1338 obeys
$$\|\mathcal M^kY\|\le\vartheta^k$$
for a fixed $\vartheta<1$ and every $k\ge0$, by that source's uniform one-step zero-difference unistochastic contraction on the trivial-invariant complement. Thus
$$\boxed{\quad
\|S_{s,t}-(\mathcal M^k)^*\mathcal M^k\|_{\rm op}
\ge1-E_N-\vartheta^{2k}.
\quad}$$
The inequality also holds after compressing the difference to the subspace $P_0\mathcal V_{\mathrm{high}}$. In particular on any sub-band with a free segment $t-v+1\asymp\log N$ satisfying the displayed exponent restriction, putting $k=t-v+1$ makes the lower bound tend to **one**. A norm-small inherited physical-to-modular Gram approximation on the common central Weyl block at these short free clocks is therefore impossible.

**Proof.** Choose any fixed primitive nonzero label $a$ and in normalized Hilbert--Schmidt coordinates form
$$Y_0=T_a\otimes T_a^*.$$
This is a unit vector in the exact zero summed Weyl-label block $P_0$. Its projections to each of the four direct/collective adjoint embeddings vanish: the two scalar-leg intertwiners are zero because $T_a$ is traceless, and the two multiplication intertwiners have scalar output $T_aT_a^*=T_a^*T_a=I$, hence zero traceless component. The four adjoint embeddings and their positive multiplicity Gram completeness were proved in the short-free-clock draft. For the two trivial vectors, identity and swap, the normalized inner product is $1/N$; the inner products of $Y_0$ with them are $0$ and $1/N$, respectively. Both trivial vectors lie in the exact zero total block. Consequently its projection onto the full trivial span has squared norm
$$\frac{N^{-2}}{1-N^{-2}}=\frac1{N^2-1}.$$
There is no adjoint component. Subtract the trivial projection and normalize to obtain $Y=P_{\rm high}Y_0/\|P_{\rm high}Y_0\|$; this is a well-defined high unit vector in $P_0$ for $N\ge3$.

All bridge paths from a fixed start, after the common start comparison and balanced transport to the reference central fibre, have actual loop labels of norm at most $C\lambda^{(t-v+1)/2}\le C'N^\alpha$. On $Y_0$ the actual smooth-Weyl commutator estimate of TRACE-1290 bounds each balanced tensor loop defect by $C N^{\alpha-b_\tau}$. The projection to high commutes with every collective action, and normalization costs a bounded factor. Thus $Y$ has the same simultaneous bound. The common all-q reference comparison supplies the remaining error terms in $\sqrt{E_N}$. Its conditional variance argument (all word images close to one endpoint-dependent unit vector, independent of the sampled path) then gives
$$\langle \mathcal U_s^*Y,H_{s,t}\mathcal U_s^*Y\rangle\le E_N.$$
Because $\alpha<b_\tau-1/2$, $2b_\tau-1>1/2$, and $C_v$ is sufficiently large, $E_N=o(N^{-1})$. This is precisely the first stated Rayleigh bound.

On the exact zero-difference block the matched channel $\mathcal M$ is the unistochastic matrix $|(Q_N)_{l',l}|^2$, not a general wrapped history sum. TRACE-1338 cites the uniform one-step singular contraction $\vartheta<1$ on the orthogonal complement of its two scalar/traceless-projector invariant vectors. Our $Y$ is orthogonal to these, and remains in their reducing zero-block complement. This proves $\|\mathcal M^kY\|\le\vartheta^k$. Taking the difference of the two Rayleigh values on the same unit $Y$ gives the operator norm lower bound, including after compressing to a subspace containing $Y$. $\square$

The proposition distinguishes sharply between the actual two-color path survival and exact independent modular matching: even the zero-total block, where no arithmetic orbit delay is needed for the latter, does not transfer its gap to the true bridge at these physical free clocks. This is a quantitative obstruction to a direct norm approximation, not an assertion that the eventual true bridge never mixes. In particular it leaves open a decoupling mechanism that appears only after the free clock reaches a larger scale.

## 3. Finite arithmetic/algebra guards

The exact noise-increment bijection can be checked symbolically over any finite modulus, including composite odd $N$: recover $a_j=\beta(a_{j+1})-z_j$ successively from $a_m$. The Weyl phase relation must use the dual $\beta$, not an independently chosen transpose; the pairing identity $\omega(\beta(a),l)=\omega(a,Al)$ is the guard. On $P_0$ the two endpoint gauge factors are exactly identity, so no independence assumption on their joint law is needed.

An independent finite numerical algebra check used the literal arithmetic label matrix $A=(3,4;2,3)$ and inverse $(3,-4;-2,3)$, random unitary Weyl-space matrices and random gauge words at $N=3,5,7,9$ (200 instances, word lengths 2--6). It found maximum entrywise error $1.46\cdot10^{-15}$ between the direct translated-gauge product and the independent-increment factorization. The change of variables was also enumerated exactly for $N=3,m=3$ -- all $729$ input triples gave distinct output triples. These are finite algebra guards, not numerical simulations of the literal $10^{-80}$ native dynamics.

The projection norm $1/(N^2-1)$ onto the two trivial invariants follows from their exact normalized $2\times2$ Gram $\begin{pmatrix}1&1/N\\1/N&1\end{pmatrix}$ and overlap vector $(0,1/N)$. Its orthogonality to all four adjoints, and the identification of the zero modal difference with the collective total, should be checked in the consistent opposite-sign Weyl grouping. A finite Lean guard can certify the Weyl-character endpoint telescope, the backward bijection, conditional commuting projection algebra, the trivial Gram inversion and the final difference-of-Rayleigh lower bound. Such algebra does not establish the long-clock native two-color moment or a quantitative higher-sector gap.

**Remaining native issue.** A valid beyond-short-clock proof must detect actual noncommutative relative holonomy dispersion beyond this obstruction and cannot simply identify the physical winding-panel average with independently modular-dephased chronology. The exact matched arithmetic CP gap and this exact gauge-increment factorization specify what a future true physical decoupling argument would have to justify. No such argument at a sufficiently useful clock is supplied here.
