# Sharp logarithmic native one-copy joint holonomy gap and a positive bridge criterion for compatible moments

**Registry:** BGS-TRACE-1551 (sharp one-copy gap and multiplicity); BGS-TRACE-1552 (finite bridge criterion). The finite-word positive bridge inequality is unconditional; its quantitative native hypothesis for higher-degree Heisenberg-clock mixing is open. No pinned BGS claim.

## 1. Precise native input and joint gap

Use the unchanged literal unitary at coupling $\tau=10^{-80}$, dimension $N=41^n$, and the actual dual Bloch toral map $B$ with expanding eigenvalue $\lambda=3+2\sqrt2$. At its fixed base $0$, let $U_0$ be the exact native Floquet matrix and $W_l=W_l(0)$ the actual normalized stable-unstable holonomy loop, indexed by **unwrapped** integer $l\in\mathbb Z^2$. The exact identity
$$W_{Bl}=U_0W_lU_0^*$$
holds, with any consistently chosen common scalar calibration immaterial in the adjoint actions. On $\mathcal K_N=\operatorname{End}(\mathbb C^N)$ write $Q=\operatorname{Ad} U_0$ and $R_l=\operatorname{Ad} W_l$, using the ordinary complex Hilbert--Schmidt norm $\|X\|_2^2=\operatorname{Tr} X^*X$. These are unitary and preserve positivity, the scalar line, and its orthogonal complement $\mathcal K_N^0$ of traceless matrices.

The precise previously established inputs, pinned to main commit `91d25a6b39052faefd2650cfec09c28cf475b730`, are:

1. TRACE-1296, [“A phase-uniform one-copy estimate, with spectators”, equation `native-stationary-one-copy-phase`](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_exact_stationary_collective_root_gap_and_quantitative_near_pair_rigidity.md): for all sufficiently large $N$, each $X\in\mathcal K_N^0$, $\|X\|_2=1$, and every unit complex phase $\zeta$,
$$\|(Q-\zeta I)X\|_2+\|(R_{(7,0)}-I)X\|_2+\|(R_{(0,1)}-I)X\|_2\ge c_0/\log N.$$
There is no broad one-design hypothesis in this one-copy estimate.
2. TRACE-1290, [§6, equation (21) in the smooth-Weyl subsection](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_uniform_near_peripheral_holonomy_bounds_and_obstructions.md): for a primitive fixed axis Weyl unitary $T$, and every actual winding $l$,
$$\|[W_l,T]\|_{\mathrm{op}}\le C|l|N^{-b_\tau},\qquad b_\tau=(1+10^{-70})^{-1}.$$
This is a homogeneous exact quantum commutator estimate for true loops, not an operator-norm approximation by a principal symbol at growing winding.
3. TRACE-1522, [§1, exact loop covariance](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_full_bloch_holonomy_group_prime_power_monodromy.md): the stated covariance at $0$ follows from the actual stable and unstable lifts. Also $|B^{\pm j}l|\le C_B\lambda^j|l|$, in any fixed norm on the real winding plane.

### Theorem 1 (sharp actual logarithmic one-copy joint gap)

Fix $0<\alpha<b_\tau$ and, for all sufficiently large $N$, let
$$\{(7,0),(0,1)\}\subseteq\mathcal L_N\subseteq\{l\in\mathbb Z^2:|l|\le N^\alpha\}.$$
For $|\zeta|=1$ define
$$g_N(\zeta)=\inf_{X\in\mathcal K_N^0,\ \|X\|_2=1}
\left(\|(Q-\zeta I)X\|_2+\max_{l\in\mathcal L_N}\|(R_l-I)X\|_2\right).$$
Then, uniformly over all such libraries,
$$\boxed{\quad c/\log N\ \le\ \inf_{|\zeta|=1}g_N(\zeta)\ \le\ g_N(1)
\ \le\ C_\alpha/\log N.\quad}$$
In particular the arbitrary-phase joint one-copy gap of TRACE-1296 is sharp even at phase $+1$, and even for the full polynomial winding ball of any exponent strictly below $b_\tau$.

**Proof.** The lower bound is the supplied two-anchor estimate: the two separate anchor norms are bounded by twice their maximum. For the upper bound we construct a positive Hilbert--Schmidt vector and apply a finite logarithmic clock taper.

Fix $0<\kappa<b_\tau-\alpha$, and choose $\gamma>0$ with $\alpha+\kappa+\gamma<b_\tau$. Put $k=\lfloor N^\kappa\rfloor$. For $d\in\mathbb Z/N$, let $V_d=e^{2\pi i d/N}T$ and
$$S_d=\sum_{a=0}^{k-1}V_d^a,\qquad
F_d=k^{-1}S_d^*S_d=\sum_{|a|<k}(1-|a|/k)V_d^a,\qquad
A_d=F_d/\|F_d\|_2.$$
Thus $A_d$ is positive. As $2k<N$ eventually and $T$ is an axis Weyl with distinct powers orthogonal in Hilbert--Schmidt norm up to centered representatives, exact orthogonality gives
$$\|S_d\|_2^2=Nk,\qquad
\|F_d\|_2^2=Ns_k,\qquad
s_k=\sum_{|a|<k}(1-|a|/k)^2=\frac{2k^2+1}{3k}.$$
In particular $\operatorname{Tr}F_d=N$, $\|A_d\|_2=1$, and $\langle I/\sqrt N,A_d\rangle=s_k^{-1/2}$.

For any unitary $W$, put $\varepsilon=\|[W,T]\|_{\mathrm{op}}$. The unitary telescope gives $\|[W,S_d]\|_{\mathrm{op}}$ and $\|[W,S_d^*]\|_{\mathrm{op}}$ at most $k(k-1)\varepsilon/2$, using $\|[W,T^{-1}]\|_{\mathrm{op}}=\varepsilon$. The product rule and $\|S_d\|_2=\|S_d^*\|_2=\sqrt{Nk}$ imply
$$\|[W,A_d]\|_2\le
\frac{k(k-1)\varepsilon\sqrt{Nk}}{k\sqrt{Ns_k}}
\le C k\varepsilon.$$
For $W=W_l$ this is
$$\|(R_l-I)A_d\|_2\le Ck|l|N^{-b_\tau}.$$

Let $L=\lfloor\gamma\log N/\log\lambda\rfloor$, which tends to infinity, and take unit Euclidean coefficients
$$a_j=\sqrt{2/(L+1)}\sin\frac{\pi(j+1)}{L+1},\quad 0\le j<L,\qquad
Y_d=\sum_{j=0}^{L-1}a_j Q^jA_d.$$
All coefficients and summands are positive; for positive Hermitian matrices $C,D$, $\operatorname{Tr}(CD)=\operatorname{Tr}(C^{1/2}DC^{1/2})\ge0$. Since each $Q^jA_d$ has Hilbert--Schmidt norm one, $\|Y_d\|_2^2\ge\sum_j a_j^2=1$.

The path Dirichlet second-difference identity, with $a_{-1}=a_L=0$, gives, using the unitarity of $Q$,
$$
(2I-Q-Q^*)Y_d=
\mu_L Y_d-a_0Q^{-1}A_d-a_{L-1}Q^LA_d,
\qquad
\mu_L=4\sin^2\frac{\pi}{2(L+1)}.
$$
This follows by collecting the coefficients of $Q^jA_d$ for $0\le j<L$ and the two boundary terms. Both boundary inner products with $Y_d$ are real nonnegative by positivity. Taking the inner product with $Y_d$ therefore proves
$$\|(Q-I)Y_d\|_2^2\le\mu_L\|Y_d\|_2^2.$$
This bound does not require approximate orthogonality, localization, or even distinctness of the orbit vectors.

For every $l\in\mathcal L_N$ and $0\le j<L$, exact covariance gives
$$\|(R_l-I)Q^jA_d\|_2
=\|(R_{B^{-j}l}-I)A_d\|_2
\le C N^{\alpha+\kappa+\gamma-b_\tau}.$$
Write $\nu=b_\tau-\alpha-\kappa-\gamma>0$. By $\sum a_j\le\sqrt L$, the defect of $Y_d$ is at most $C\sqrt L N^{-\nu}$, uniformly in all windings of the library.

Let $P_{\rm sc}$ be the scalar projection. Because $Q$ and each $R_l$ fix scalars pointwise,
$$\|P_{\rm sc}Y_d\|_2^2=\frac{(\sum_j a_j)^2}{s_k}\le L/s_k=o(1).$$
Define $Z_d=(I-P_{\rm sc})Y_d/\|(I-P_{\rm sc})Y_d\|_2$. The denominator is at least $\sqrt{1-L/s_k}$; its ratio to $\|Y_d\|_2$ tends uniformly to one. The two defects after projection retain their bounds up to $1+o(1)$:
$$\|(Q-I)Z_d\|_2\le C/L,\qquad
\max_{l\in\mathcal L_N}\|(R_l-I)Z_d\|_2\le C\sqrt L N^{-\nu}.$$
Together with $L\asymp\log N$ this proves the claimed upper bound. $\square$

### Theorem 2 (many modes at the sharp logarithmic edge)

Under the assumptions of Theorem 1, for an arbitrary deterministic probability family $(p_l)_{l\in\mathcal L_N}$ consider the positive Hermitian matrix on $\mathcal K_N^0$
$$H=(Q-I)^*(Q-I)+\sum_{l\in\mathcal L_N}p_l(R_l-I)^*(R_l-I).$$
For each fixed $0<\kappa<b_\tau-\alpha$ there are constants $c_\kappa,C_\kappa>0$ such that at least $c_\kappa N^\kappa/\log N$ eigenvalues, counted with multiplicity, satisfy
$$0\le\lambda(H)\le C_\kappa/\log^2N.$$
If both fixed anchors have probabilities bounded below by a positive constant, then the whole traceless spectrum satisfies $H\ge c'/\log^2N$. Thus polynomially many modes occur at the sharp logarithmic spectral edge of this pencil.

**Proof.** The vectors $T^a/\sqrt N$ are orthonormal for $|a|<k$. Fourier orthogonality in $d\in\mathbb Z/N$ gives the exact frame identity
$$\frac1N\sum_{d=0}^{N-1}|A_d\rangle\langle A_d|=
\frac1{s_k}\sum_{|a|<k}(1-|a|/k)^2
  |T^a/\sqrt N\rangle\langle T^a/\sqrt N|.$$
Its largest eigenvalue is $1/s_k$. For any Hilbert--Schmidt vector $X$, the triangle inequality in $L^2(d)$ and unitarity imply
$$\left(\frac1N\sum_d|\langle X,Y_d\rangle|^2\right)^{1/2}
\le\frac{\|X\|_2}{\sqrt{s_k}}\sum_j a_j
\le\sqrt{L/s_k}\,\|X\|_2.$$
The scalar projection has norm one, and $\|(I-P_{\rm sc})Y_d\|_2\ge1/\sqrt2$ eventually. Thus $M=N^{-1}\sum_d|Z_d\rangle\langle Z_d|$ has trace one, is positive on the traceless fibre, and satisfies $M\le(2L/s_k)I$. Every $Z_d$ has $\langle Z_d,H Z_d\rangle\le E_N=C_\kappa/L^2$, by the upper bounds just proved; this holds for every probability family. Consequently $\operatorname{Tr}(MH)\le E_N$. If $\Pi=1_{[0,2E_N]}(H)$, positivity gives $\operatorname{Tr}M\Pi\ge1/2$. Since this trace is at most $2L\operatorname{rank}\Pi/s_k$, we obtain
$$\operatorname{rank}\Pi\ge s_k/(4L)\ge c_\kappa N^\kappa/\log N.$$
If the two anchor weights are at least $p_*>0$, the three squared terms in the supplied one-copy estimate bound $\langle X,HX\rangle$ below by $(c_0/\log N)^2/(1+2/p_*)$ by weighted Cauchy--Schwarz, for every traceless unit $X$. This gives the matching lower edge. $\square$

**Scope.** These conclusions sharpen both the previous smooth-Weyl commutator test and the subcritical clock-free coherent test: the defects include the actual zero-twist Floquet clock at exactly phase $+1$, and there is a spectral multiplicity bound. This is a joint fixed-fibre pencil, not a spectral-radius obstruction for the nonnormal Bloch transfer. The rate $1/\log^2N$ is larger than $\log N/N$, so it does not contradict a sufficient Heisenberg-scale transfer gap. Large-winding broad frames need not satisfy this upper bound. TRACE-1296 supplies only the one-copy joint lower bound; a matching higher-degree general near-charge lower bound has not been proved.

## 2. Positive equal-length bridge coercivity for the native finite-word transfer

The following abstract finite Markov argument applies directly to the **actual unitary representative** finite-cylinder transfers of TRACE-1290, [§§4--5](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_uniform_near_peripheral_holonomy_bounds_and_obstructions.md). It does not replace the native cocycle by a random-phase surrogate. Its estimate uses only unitary edge maps and is valid for nonreversible Markov chains and nonnormal transfers.

### Theorem 3 (positive bridge criterion)

Let $S$ be a finite word-state space with stationary strictly positive scalar law $\pi=(\pi_s)$ and forward transition $p(s,q)$; if parallel edges occur, split their probabilities. Attach a finite-dimensional Hilbert fibre at each state and unitary edge maps from departing to arriving fibres. Suppose a common invariant subbundle has been removed and the remaining unitary edge maps restrict to the nonzero complementary fibres (otherwise the complementary conclusion is vacuous). For paths $u:s\to q$ of length $t$, denote their ordered unitary product by $M_u$, and scalar path probability by $P(u\mid s)$. Put
$$p_t(s,q)=\sum_{u:s\to q}P(u\mid s),\qquad
B_{s,q}(t)=\frac{\sum_{u:s\to q}P(u\mid s)M_u}{p_t(s,q)}
\quad\text{when }p_t(s,q)>0.$$
Terms with zero transition probability are omitted. Define
$$H_{s,t}=I-\sum_q p_t(s,q)B_{s,q}(t)^*B_{s,q}(t),\quad
h_s(t)=\lambda_{\min}(H_{s,t}),\quad
\bar h(t)=\sum_s\pi_sh_s(t).$$
Each $H_{s,t}$ acts on the complementary departing fibre. Then $0\le H_{s,t}\le I$. The quadratic form has the exact equal-length bridge representation
$$\langle X,H_{s,t}X\rangle
=\frac12\sum_q p_t(s,q)\,
\mathbb E_{u,u'\,|\,s,q}\|(M_u^*M_{u'}-I)X\|^2,$$
where $u,u'$ are independently sampled conditionally on the same pair of endpoints with the scalar path probabilities.

If the scalar backwards transition at some time $J$ satisfies
$$p_{\rm back,J}(q,s)\ge c\pi_s \qquad(s,q\in S),\quad c>0,$$
then the predecessor-normalized matrix transfer $L$ on the complement, acting on $L^2(\pi)$, satisfies
$$\boxed{\ \|L^{t+J}\|^2\le1-c\bar h(t).\ }$$
No normality, diagonalization, dimension-dependent resolvent bound, or uniform-in-start positive $h_s(t)$ is required.

**Proof.** All conditional averages $B_{s,q}$ are contractions, so $0\le H_{s,t}\le I$. For fixed $s,q$ the identity
$$\mathbb E\|M_uX-M_{u'}X\|^2=2\|X\|^2-2\|B_{s,q}(t)X\|^2$$
follows by independent sampling and expanding the squared norm. Multiplication by $M_u^*$ leaves the norm unchanged. This gives the bridge quadratic form, including its factor $1/2$.

By stationarity, the backwards scalar transition from $q$ to $s$ for these paths has probability $\pi_s p_t(s,q)/\pi_q$. Hence
$$(L^tf)(q)=\sum_s\frac{\pi_s p_t(s,q)}{\pi_q}B_{s,q}(t)f(s).$$
Jensen at the final endpoint $q$ gives, after summing with $\pi_q$,
$$\|L^tf\|_{L^2(\pi)}^2\le
\sum_s\pi_s\sum_q p_t(s,q)\|B_{s,q}(t)f(s)\|^2
=\sum_s\pi_s\langle f(s),(I-H_{s,t})f(s)\rangle.$$
In particular $L^t$ is a contraction. For a normalized $f$ put
$$a_s=(P_{\rm back}^J\|f\|^2)(s).$$
The scalar minorization gives $a_s\ge c$ for every $s$, stationarity gives $\sum_s\pi_s a_s=1$, and Jensen gives $\|(L^J f)(s)\|^2\le a_s$. Apply the previous inequality to $L^J f$:
$$\|L^{t+J}f\|^2\le\sum_s\pi_s(1-h_s(t))\|(L^J f)(s)\|^2
\le\sum_s\pi_s(1-h_s(t))a_s
\le1-c\bar h(t).$$
All factors $1-h_s(t)$ are nonnegative. Taking the supremum proves the assertion. $\square$

The criterion is invariant under arbitrary statewise unitary changes of fibre gauges: $B_{s,q}\mapsto G_q B_{s,q}G_s^*$, and $H_{s,t}\mapsto G_s H_{s,t}G_s^*$. It measures cancellation of relative words at **identical lengths and endpoints**, not simply average separation between independent unconstrained phase products. The phase-sensitive norm is essential: magnitudes of projective overlaps would miss cancellation between scalar signs.

**Corollary 3a (native compatible Heisenberg moment, conditional).** In fixed balanced degree $r$, take exactly the true unitary representative cocycle on future cylinders of length $v=\lceil C\log N\rceil$, with the constant $C$ preselected large enough for $Cb>2r+1$ and the boundary comparison; the bridge hypothesis must hold for this same representative family, using the genuine finite $(v-1)$-word predecessor transfer of TRACE-1290, and let the complementary fibre be $\mathcal P_{N,r}^{\perp}$, the orthogonal complement of the place-permutation invariant subspace. Every representative unitary fixes the permutation subspace and preserves its orthogonal complement. There is a time $J=v+O(1)$ and $c>0$ independent of $N,v$ satisfying the backwards scalar minorization above. Indeed the fixed finite-alphabet primitive Parry transition has a power of bounded length with strictly positive entries and a uniform positive lower ratio to its stationary marginal. From the endpoint symbol of the departing word insert such a fixed positive-length symbol bridge, and then generate the prescribed arriving word by its Markov continuation. This proves forward word minorization by a constant times the stationary word law at $v+O(1)$ steps. Reversing by stationarity proves the same backward inequality.

Assume that for that **actual** finite transfer there is a sequence of positive integer bridge lengths $t_N$ with
$$\boxed{\quad\frac{N\bar h(t_N)}{(t_N+v)\log N}\longrightarrow\infty.\quad}$$
Then the genuine normalized compatible-grid moment
$$a_r(N,m)=D_m^{-1}\sum_{\xi\in\operatorname{Fix} B^m}|\operatorname{Tr}U_{\xi,m}|^{2r}$$
satisfies $a_r(N,m)=r!+o(1)$ uniformly on each fixed compact positive band $c_-\le m/N\le c_+$. Here $D_m=|\operatorname{Fix}B^m|$, $U_{\xi,m}$ is the true chronological Bloch return, and $N\ge r$ eventually.

Indeed the word-space dimension is at most $d_v=N^{2r}k_0^v=N^{O(1)}$ for a fixed alphabet size $k_0$. Contraction and Theorem 3 on the complementary block bound its trace by
$$d_v (1-c\bar h(t_N))^{\lfloor m/(t_N+J)\rfloor/2}.$$
The hypothesis, together with $0\le\bar h\le1$, forces $t_N+v=o(N/\log N)$ and makes this trace $o(1)$ uniformly on the stated band. The exponent is valid even for nonnormal transfers by taking norms of successive powers. The scalar invariant block contributes $r!+O(d_v r_s^m)$ for the fixed scalar gap $r_s<1$ of TRACE-1290. Using that source's exact finite-word trace identity and true unitary representatives, the error from replacing each word by the true future unitary cocycle is bounded by $C_r mN^{2r}e^{-bv}$; the periodic boundary correction is bounded by $C_rN^{2r}e^{-b'm}$ and normalization uses $D_m/\lambda^m=1+O(\lambda^{-m})$. The preselected fixed $C$ makes these errors $o(1)$ on the band. This proves the claimed conditional result. For $t_N=O(\log N)$ the sufficient positive Hermitian bridge-gap scale is $\bar h(t_N)\gg\log^2N/N$.

**Computation and deterministic amplification.** Write
$$K^{(t)}_{q,s}=p_t(s,q)B_{s,q}(t).$$
This is obtained by taking the $t$th power of the weighted *forward* unitary block matrix, whose $(q,s)$ block is the one-step sum of edge maps weighted with their probabilities. Thus
$$H_{s,t}=I-\sum_{q:p_t(s,q)>0}
  \frac{K^{(t)*}_{q,s}K^{(t)}_{q,s}}{p_t(s,q)}.$$
Only scalar transition powers and block-matrix powers are needed; pair paths need not be enumerated. If unitary edge maps are replaced by contractions with operator errors at most $\varepsilon$, the product telescope gives conditional bridge errors at most $t\varepsilon$, hence each $H_{s,t}$ and its numerically certified minimum eigenvalue change by at most $2t\varepsilon$. The same bound holds for the weighted mean. This stability statement concerns approximation of the edge maps with fixed scalar probabilities; it is not an allowance for arbitrary perturbed transitions.

For completeness positivity allows a useful additional amplification. Conditioning bridges on their intermediate word $w$, using Jensen for the further average, gives
$$H_{s,t+u}\succeq H_{s,t}+
\sum_w p_t(s,w)B_{s,w}(t)^* H_{w,u} B_{s,w}(t).$$
Indeed the final-endpoint conditional product is an average of $B_{w,q}(u)B_{s,w}(t)$ weighted by the intermediate bridge probabilities. Squaring by Jensen and summing over $q$ gives the displayed inequality. Conditioning instead on the full $t$-step prefix yields
$$H_{s,t+u}\succeq
\sum_{p:s\to w}P(p\mid s)M_p^*H_{w,u}M_p.$$
Here each prefix is unitary; use only the last segment's conditional variance after fixing that prefix. Using the forward minorization as well (equivalent to backward minorization by stationarity) therefore yields $H_{s,J+t}\succeq c\bar h(t)I$ for every start. Iterating the first inequality proves
$$\min_s h_s(n(J+t))\ge1-(1-c\bar h(t))^n.$$
The original no-resolvent estimate needed only the averaged bound.

**Operational scope.** At shortest memory-driven bridges the path can be unique, so $H=0$ identically; time must be large enough for multiple genuinely different relative matrices. The one-copy max-gap theorem is not a quantitative lower bound for these higher-tensor equal-endpoint bridge forms, nor does the earlier one-design or exact-stationary charge-space gap supply a full such bound. The arbitrary-phase lower edge in Theorem 1 can also be fed into the prior TRACE-1290(12) criterion for degree one, consistent with the earlier literal first-energy result TRACE-570; no new higher-degree or pinned law is inferred from this observation. Establishing a usable native $\bar h(t_N)$ for fixed degrees above one is a distinct, finite, positive coercivity problem. The full fixed-dimension holonomy-group generation of TRACE-1522 and already available polynomial-nuclear bound of TRACE-1525 by themselves do not establish this simultaneous $N$-clock rate. Even a verified compatible-grid result would not read out an individual zero-twist return; see [TRACE-504](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_native_bloch_pinned_nonidentifiability.md) and the literal delayed-clock pinned exception in [TRACE-537](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_native_bloch_literal_late_clock_sine2.md).

## Suggested independent finite guards and formalization boundary (not a proof of native asymptotics)

1. Use exact rational checks for $k=1,2,3,\ldots$ on the Fejér mass $s_k=(2k^2+1)/(3k)$, the orthogonal axis-grid Fourier frame, and the rank estimate $\operatorname{rank}\Pi\ge s_k/(4L)$ derived from trace inequalities. Check the sine recurrence and boundary signs on a positive orbit; positivity must be used explicitly, since for arbitrary signed orbit vectors the boundary inner products need not be positive.
2. For a **synthetic, nonreversible exact rational bridge fixture** take three states numbered $0,1,2$, uniform stationary law, forward probabilities
$$P=\frac16\begin{pmatrix}2&3&1\\1&2&3\\3&1&2\end{pmatrix}.$$
Use real two-dimensional orthogonal matrices $I$, $X=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $Z=\operatorname{diag}(1,-1)$, $Y=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, and the array of outgoing edge maps (rows = starts)
$$U=\begin{pmatrix}I&X&Y\\Z&I&X\\X&Y&Z\end{pmatrix}.$$
With $K_{q,s}=P_{s,q}U_{s,q}$, $t=2$, $J=1$, $c=1/2$, direct exact rational matrix computation gives
$$H_{0,2}=\begin{pmatrix}833/2340&61/780\\61/780&71/156\end{pmatrix},\quad
H_{1,2}=\begin{pmatrix}95/156&-1/20\\-1/20&331/780\end{pmatrix},\quad
H_{2,2}=\begin{pmatrix}191/390&-1/13\\-1/13&913/1170\end{pmatrix}.$$
The Sylvester criterion certifies $H_{0,2}\succeq(3/10)I$, $H_{1,2}\succeq(2/5)I$, $H_{2,2}\succeq(9/20)I$: the leading $1\times1$ minors of the differences are $131/2340$, $163/780$, $31/780$ and their determinants are $293/114075$, $197/76050$, $13163/1825200$. Hence $\bar h(2)\ge23/60$, and the abstract proof bounds $\|K^3\|^2\le97/120$. As a stronger direct check, all six leading principal minors of $(3/10)I_6-(K^3)^TK^3$ are strictly positive. Its observed squared operator norm is approximately $0.2709413988$. This fixture checks normalization, orientation, noncommuting maps, and a nonreversible scalar chain. It is not a calculation of the native map.
3. A preliminary seeded synthetic numerical check with 162 nonuniform matrix-valued Markov word chains (two or three letters, word memories 1--3, complex unitary dimensions 2--4, three bridge lengths per sample) found maximum difference $\|L^{t+J}\|^2-(1-c\bar h(t))=-0.15622339$; maximum Hermiticity error $1.27\cdot10^{-16}$. The unique-bridge $t=$ word-memory cases all gave zero Gram energy to rounding. These observations are only sanity checks.
4. For Lean, isolate finite real weighted inequalities rather than assume a native holonomy theorem: the variance equality for a finite independent pair; weighted Jensen for a squared Hilbert norm; the scalar minorization inequality $\sum_s\pi_s(1-h_s)a_s\le1-c\sum_s\pi_sh_s$ with $a_s\ge c$, $\sum\pi_sa_s=1$, $0\le h_s\le1$; and the trace counting bound $\operatorname{Tr}M\Pi\ge1/2$ together with $M\le mI$ imply $m\operatorname{rank}\Pi\ge1/2$. Such algebraic guards do not amount to formalization of the entire native unitary dynamics or asymptotic result; registry and manuscript should say explicitly what Lean has checked.

For context on connection-valued graph averaging, see A. S. Bandeira, A. Singer, D. A. Spielman, “A Cheeger Inequality for the Graph Connection Laplacian”, SIAM Journal on Matrix Analysis and Applications, DOI [10.1137/120875338](https://doi.org/10.1137/120875338). Its reversible connection-Laplacian setting is not being used to assert the equal-length directed bridge inequality or the unproved native rate. All new finite inequalities here are explicit and use only the stated hypotheses.
