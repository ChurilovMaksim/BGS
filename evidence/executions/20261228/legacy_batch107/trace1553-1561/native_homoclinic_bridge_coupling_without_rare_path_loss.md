# Native equal-length bridge comparison by measure-preserving homoclinic translation

**Registry:** BGS-TRACE-1554.

**Status.** This draft proves a native coupling estimate for finite-word bridge Gram matrices without a rare-word probability loss; a positive logarithmic-clock bridge gap in degree one and on the degree-two adjoint-isotypic subspace follows. An unconditional necessary nonstationary leakage condition on the complete degree-two complement is also obtained. A full higher-copy bridge gap is **not** proved. The argument concerns compatible Bloch moments, not the distinguished pinned return.

## 1. Setting and finite bridge loss

Work with the true Bloch bundle of the literal $N=41^n$, $\tau=10^{-80}$ map, dual toral automorphism $B$, expanding eigenvalue $\lambda=3+2\sqrt2$, and the chronological unitary tensor-adjoint cocycle $A_\xi$ in any fixed balanced degree $r$. Exact fractional Weyl transports between real lifts are written $T_b$ (also for their balanced tensor action, when the fibre dimension makes this unambiguous). The actual unitary stable and unstable holonomies for an integer winding $l$ are $S_l(\xi)$ and $U_l(\xi)$, respectively, and their two endpoints agree on the torus. Thus $W_l=S_l^*U_l$ in degree one and the corresponding tensor-adjoint action is denoted $R_l(\xi)$. All arguments below use unitary maps and the ordinary vectorized Hilbert--Schmidt norm. Let $\mathcal P_{N,r}^{\perp}$ be the complement of the full collective place-permutation invariant subspace.

Use the fixed primitive Markov coding of the linear dual map, with two-sided itinerary $x=x(\xi)$ for almost every $\xi$ and shift $\sigma x(\xi)=x(B\xi)$. Its Parry law projects to Haar probability; the countable invariant partition-boundary union has measure zero. Write $\Gamma_x$ for the unitary identification from the physical fibre at $\xi$ to the exact future gauge. Thus the exact future product of length $t$ is
$$
M(x)=\Gamma_{\sigma^t x} A_\xi^{(t)}\Gamma_x^*.
$$
The chart choices in this identification use fixed centered symbolic windows. The future gauge part has uniform weaker Holder constants by exact stable transport telescoping.

For fixed logarithmic memory $v$, use the true unitary representative on each length-$v$ future cylinder, giving the finite word transfer on length-$(v-1)$ states $s$. Its product $M_v(x)$ along $t$ steps is determined by the start word, the intermediate path, and the final word $q$. The uniform representative error obeys
$$ \|M_v(x)-M(x)\|_{\mathrm{op}}\le C t e^{-b v} $$
for a positive dimension-independent $b$, by the unitary product telescope. Let $\pi_s$ be the Parry word probability and $p_t(s,q)$ the scalar forward transition. Define
$$
B_{s,q}(t)=\mathbb E[M_v(x)\mid s,q],\qquad
H_{s,t}=I-\sum_qp_t(s,q)B_{s,q}(t)^*B_{s,q}(t)
$$
on the complementary departing fibre. Terms of zero transition probability are omitted. These are positive contractions. Write $\bar h(t)=\sum_s\pi_s\lambda_{\min}(H_{s,t}|_{\mathcal P_{N,r}^{\perp}})$.

The pinned source dependencies on main `91d25a6b39052faefd2650cfec09c28cf475b730` are:

- [TRACE-1249, §§2--3: Markov charts and exact future normalization](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_exact_quantum_modulus_pressure_zero_bloch_transfer.md).
- [TRACE-1290, §§1--4: uniform Holder gauge, true fractional-chart comparisons, polygonal partition boundary control, and finite unitary representative approximants](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_uniform_near_peripheral_holonomy_bounds_and_obstructions.md).
- [TRACE-1522, §1: exact loop and individual stable/unstable covariance](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_full_bloch_holonomy_group_prime_power_monodromy.md).
- [TRACE-1293: common all-twist polynomial tight one-design](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_common_frame_and_fixed_winding_nonpair_joining.md).

### Lemma 1 (partial measure-preserving coupling)

Choose a unit complementary vector $X_s$ at each start word. This is possible even if the minimizers of the bridge forms vary arbitrarily with the word. Put $X(\xi)=X_{s(x(\xi))}$ and
$$V(\xi)=M_v(x(\xi))X(\xi),\qquad
E=\sum_s\pi_s\langle X_s,H_{s,t}X_s\rangle.$$
Let $\mathcal T$ be a Haar-preserving translation of the torus, and let $G$ be any measurable subset on which the start and terminal words of $\xi$ and $\mathcal T\xi$ coincide. Then
$$\boxed{\
\int_G\|V(\mathcal T\xi)-V(\xi)\|^2\,d\xi\le 4E .
\ }$$
No lower bound on the probability of either individual word path is required.

**Proof.** The conditional mean of $V$ given its start $s$ and terminal word $q$ is $C(s,q)=B_{s,q}(t)X_s$. The law of total Hilbert-space variance gives $\int\|V-C\|^2 = E$, since $M_v$ is unitary and $X_s$ has norm one. On $G$ the two values have the same conditional mean. Thus
$$\|V(\mathcal T\xi)-V(\xi)\|^2\le
2\|V(\mathcal T\xi)-C(\mathcal T\xi)\|^2+2\|V(\xi)-C(\xi)\|^2.$$
Both integrals over $G$ are at most the full variance, the first by Haar preservation, whether or not $\mathcal T$ preserves $G$ itself. This proves the claim. $\square$

## 2. Abundant actual bridge comparisons

### Theorem 2 (native central-date homoclinic extraction)

Fix integers $0<u<t$ and a centered gauge window radius $a$ exceeding the fixed chart-refinement radius. Put $m_0=\max(a,v-2)$ and let $R\ge1$. Use the following unit section at the central date $u$, defined almost everywhere by a single set of the above starting vectors:
$$
F_u(B^u\xi)= A_\xi^{(u)}\Gamma_x^* X_{s(x)} .
$$
It is a unit complementary vector at every defined point, and it is **independent of the winding being tested**.

There are fixed $C>0$, $0<\vartheta<1$, $b>0$, independent of $N,t,v,u,R,a$, such that, if $R\lambda^{-u}$ and $R\lambda^{-(t-u)}$ are sufficiently small,
$$\begin{split}
\sup_{|l|\le R}\|(R_l-I)F_u\|_{L^2(d\eta)}
&\le 2\sqrt E+C\Big[
\vartheta^a+t e^{-bv}
+R\big(\lambda^{-u}+\lambda^{-(t-u)}\big)\\
&\hspace{32mm}
+\sqrt{R\big(\lambda^{m_0-u}+\lambda^{a-(t-u)}\big)}
\Big].
\end{split}$$
In particular, for any fixed $K,D>0$, $R\le C_KN^K$, one can choose $v,a,u,t$ all $O_{K,D,r}(\log N)$ so the bracketed error is $O(N^{-D})$. More explicitly choose $a$ and $v$ sufficiently large fixed multiples of $\log N$, then take $u-m_0$ and $t-u-a$ sufficiently large multiples of $\log N$ compared with $(K+2D+1)\log N/\log\lambda$. Thus every polynomially large library has the exact mean-square defect constraint
$$\boxed{\qquad
\left(\sum_l w_l\|(R_l-I)F_u\|_{L^2}^2\right)^{1/2}
\le 2\sqrt E+O(N^{-D})
\qquad}$$
for any deterministic probability weights $w_l$ supported in that library. There is no union bound over the library and no inverse probability of a prescribed path.

**Proof.** For a chosen winding $l$ use $l'=B^{-u}l\in\mathbb Z^2$, initial unstable real displacement $b_l=-P_u^B l'$, and terminal stable displacement $d_l=B^tP_s^B l'$. Here $P_u^B,P_s^B$ are the fixed projections onto the expanding and contracting eigenlines. Since $P_s^B l'-(-P_u^B l')=l'\in\mathbb Z^2$, the points
$$\xi'=\xi+b_l\pmod{\mathbb Z^2},\qquad
B^t\xi'=B^t\xi+d_l\pmod{\mathbb Z^2}$$
agree with the stated stable/unstable lifts; no approximate endpoint identification is made. The norm bounds are
$$|b_l|\le C R\lambda^{-u},\qquad |d_l|\le C R\lambda^{-(t-u)}.$$
The map $\xi\mapsto\xi'$ preserves Haar.

Let $G_l$ be the event that the pair of itineraries agrees in the windows $[-a,m_0]$ and $[t-a,t+m_0]$. This implies start and terminal word equality and matches the centered chart choices at both endpoints. By TRACE-1290 the fixed polygonal Markov partition has boundary neighborhoods of Haar measure at most $C\min(1,\varepsilon)$ for radius $\varepsilon$. At the start, because $b_l$ lies exactly on the unstable eigenline, the displaced distance at date $j$ for $-a\le j\le m_0$ is bounded by $C|b_l|\lambda^j$. A mismatch forces the reference point at that date within this distance of a partition boundary. Sum the geometric bounds and use Haar invariance. At the terminal window, use the stable lift $d_l$ and the distance bound $C|d_l|\lambda^{-j}$ for $-a\le j\le m_0$. This gives
$$\mathbb P(G_l^c)\le C R\big(\lambda^{m_0-u}+\lambda^{a-(t-u)}\big).$$
The countable exact coding ambiguities and their translates are Haar-null.

In the matched fractional charts the exact small fractional transports $T_{b_l}$ and $T_{d_l}$ have scalar coordinate matrix, hence identity in balanced tensor coordinates. Equivalently, if $y=x(\xi')$, uniform centered-window Holder regularity of the future gauge gives
$$
\|\Gamma_y T_{b_l}\Gamma_x^*-I\|_{\rm op}\le C\vartheta^a,
\qquad
\|\Gamma_{\sigma^t y}T_{d_l}\Gamma_{\sigma^t x}^*-I\|_{\rm op}\le C\vartheta^a .
$$
Here small real lifts are used inside the common charts, whose local transitions are exactly the fractional Weyl convention; arbitrary global trivializations would not give these estimates. The chart and gauge constants are those of TRACE-1290, independent of dimension. In particular any scalar central Weyl factor drops out in this tensor action.

By the two future-gauge telescopes and the finite representative estimate, on $G_l$
$$
M_v(x)^*M_v(y)=
\Gamma_x\left[(A_\xi^{(t)})^* T_{d_l}^* A_{\xi'}^{(t)}T_{b_l}\right]\Gamma_x^*
+O_{\rm op}(\vartheta^a+t e^{-bv}) .
$$
The order of the four physical factors matters. To identify them, use exact stable covariance at time $t$ for the stable displacement $P_s^Bl'$:
$$
S_{l'}(\xi)= (V_{\xi'}^{(t)})^* S_{B^t l'}(B^t\xi) V_\xi^{(t)} ,
$$
where $V$ denotes the one-copy physical fibre matrix before taking its balanced tensor action. Its terminal stable leg is exactly $d_l$. The true small-displacement stable transport differs from its fractional Weyl transport by at most $C\tau|d_l|$ in operator norm; the initial unstable transport similarly differs from $T_{b_l}$ by at most $C\tau|b_l|$. These are the absolutely summable physical holonomy tail comparisons of TRACE-1290 and TRACE-1522. Taking the balanced action and multiplying in the indicated order gives
$$
(A_\xi^{(t)})^* T_{d_l}^* A_{\xi'}^{(t)}T_{b_l}
=R_{l'}(\xi)+O_{\rm op}(|b_l|+|d_l|).
$$
Indeed the true expression is the action of $S_{l'}^*U_{l'}=W_{l'}$; the exact equality of their endpoints is by the integer winding relation above. No long-time semiclassical approximation is used.

Since $s(y)=s(x)$ on $G_l$, the unitary product norm identity shows
$$
\|(R_{l'}(\xi)-I)\Gamma_x^*X_{s(x)}\|
\le\|M_v(y)X_{s(y)}-M_v(x)X_{s(x)}\|
 +C\big(\vartheta^a+t e^{-bv}+|b_l|+|d_l|\big).
$$
Take the $L^2$ norm on $G_l$ and use Lemma 1. On $G_l^c$ the loop defect of a unit vector is at most two. Finally the exact one-step covariance iterated $u$ times gives
$$R_l(B^u\xi)=A_\xi^{(u)}R_{l'}(\xi)(A_\xi^{(u)})^*.$$
Unitarity and the Haar change of variables $\eta=B^u\xi$ give the claimed bound for $F_u$. Since the same $F_u$ was chosen for every winding, taking arbitrary probability-weighted sums preserves this uniform estimate without requiring a simultaneous good itinerary event. $\square$

## 3. Unconditional positive bridge gap in the adjoint sector

Choose the genuine common all-twist library of TRACE-1293 with polynomial radius $R\le C_DN^{K_D}$ and Choi error $\epsilon_N=O(N^{-D})$. Its channel $\Phi_\xi$ is bistochastic completely positive and satisfies $J(\Phi_\xi)\succeq(1-\epsilon_N)I/N$. Writing $\mathcal D(X)=\operatorname{Tr}(X)I/N$, we therefore have
$$\Phi_\xi=(1-\epsilon_N)\mathcal D+\epsilon_N\Psi_\xi,$$
where $\Psi_\xi$ is bistochastic completely positive (interpret $\epsilon_N=0$ as the exact depolarizing case). Kadison--Schwarz and trace preservation make $\Psi_\xi$ a Hilbert--Schmidt contraction. Hence on every unit traceless one-copy $X$ in every fibre,
$$\sum_l p_l\|R_l(\xi)X-X\|_2^2=2-2\Re\langle X,\Phi_\xi X\rangle\ge2-2\epsilon_N.$$
For a unit-vector selection realizing each $H_{s,t}$ minimum in degree one, $E=\bar h_1(t)$. Theorem 2 with $t=O(\log N)$ and the common library gives
$$\sqrt{2-2\epsilon_N}\le2\sqrt{\bar h_1(t)}+O(N^{-D}).$$
Consequently $\bar h_1(t)\ge1/2-o(1)$. The abstract positive bridge criterion from the sharp one-copy joint-gap draft consequently gives singular contraction with a logarithmic block time. This is a new bridge-side certificate for one-copy mixing; one-copy compatible trace mixing itself was already obtained by TRACE-1249 and the direct Fourier method in TRACE-570.

The same applies on the **whole adjoint-isotypic summand** in balanced degree two (or any fixed balanced degree). Indeed every edge and holonomy acts there by the traceless adjoint representation tensored with identity on the multiplicity space. The common frame estimate and its integrated norm bound apply with this arbitrary spectator by tensoring the traceless contraction with identity. Orthogonal isotypic subbundles are defined canonically by the collective unitary action and are preserved by true chart identifications, all cocycle words and all bridge Gram forms. In degree two this summand contains, for example, $I\otimes\mathcal K_N^0$ and $\mathcal K_N^0\otimes I$ in opposite-sign paired grouping. Thus the averaged minimum bridge gap restricted to this summand is at least $1/2-o(1)$ at a logarithmic clock, not only on individual simple tensors. Using the fixed primitive word Doeblin minorization and the prefix-conditioned bridge variance inequality, this also gives a uniform positive lower bound at every start on the same summand after a further $O(\log N)$ preparation length. The remaining nontrivial high-degree irreducible sectors are not controlled by the one-design condition.

## 4. A quantitative nonstationary leakage requirement for degree two

This result does not assume the degree-two bridge minimum is attained near an exact charge sector. Instead it states what such near-stationary concentration would imply and quantifies the necessary leakage if the bridge gap is small.

Use a fractional chart near $0$ and the exact one-copy zero-twist eigenbasis. Set $Q_{0,r}=(\operatorname{Ad} U_0)^{\otimes r}$, $P_0$ its exact stationary spectral projector, and let $d_\xi(X)=(\sum_l p_l\|(R_l(\xi)-I)X\|^2)^{1/2}$ for the common all-twist frame. Write $e_{\xi,j}(X)$ for the two fixed anchor defects at $l_1=(7,0)$ and $l_2=(0,1)$, and $D(X)=\|(I-P_0)X\|$ for the stationary leakage in the zero fractional chart. Use the same Hilbert--Schmidt normalized vectors throughout.

The source is [TRACE-1298, complete exact-stationary gap, §§Collective root Dirichlet estimates and following](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_all_fixed_degree_stationary_gap_and_independent_pair_clock_rigidity.md). Its proof uses the broad frame only through the following positive one-leg marginal inequality, equation `fixed-degree-3`:
$$
\|\sqrt F\,X\|\le\sqrt{(1+\epsilon_N)\operatorname{Tr}F/N}+d(X),\qquad 0\le F\le I
$$
for a positive contraction $F$ on any individual outgoing or conjugate incoming leg. The identical inequality with $d_\xi$ follows at every $\xi$ from TRACE-1293, before comparing any broad winding to the distinguished fibre.

We spell out the stability needed for this use of TRACE-1298. For $D(X)<1/2$, let $Y=P_0 X/\|P_0X\|$. It is a unit exact stationary complementary vector (the Haar subspace is contained in $P_0$ and orthogonality is preserved), and $\|Y-X\|\le2D(X)$. Its one-leg bound, by triangle against $X$, is
$$\|\sqrt F\,Y\|\le\sqrt{(1+\epsilon_N)\operatorname{Tr}F/N}+d_\xi(X)+2D(X).$$
The two fixed zero-twist anchor defects of $Y$ are at most
$$e_{\xi,j}(X)+4D(X)+C\omega(|\xi|),\qquad
\omega(x)=x(1+\log_+(1/x)),$$
by the fixed-winding log-Lipschitz base variation in TRACE-1290 §3 and the norm-two bound on a unitary minus identity. This comparison involves only the fixed anchors, **not** the large-winding frame. The root estimates for exact stationary $Y$ in TRACE-1298 use precisely these anchor defects and the positive tests above to discard the small exceptional spectral rows; every other step concerns only the zero-twist exact diagonal-torus weight-zero algebra, the fixed weighted graph and the collective Casimir. Specifically trace the derivation of equations `fixed-degree-2` through `fixed-degree-4`: the two anchor estimates give the weighted root cost on good columns, while each bad-column cost is bounded by a constant times the bad-set rank fraction plus the square of the additive marginal error. Taking the available high fixed logarithmic moment power $p>2$ and using the ensuing Casimir lower estimate gives
$$
e_{\xi,1}(X)+e_{\xi,2}(X)+d_\xi(X)+D(X)+C\omega(|\xi|)
\ge c_r/\log N .
$$
For $D\ge1/2$ this lower bound, after adjusting the fixed constant, is trivial. On the chart ball $G_N=\{|\xi|\le(\log N)^{-2}\}$ the modulus is $O(\log\log N/\log^2N)=o(1/\log N)$. We obtain the unconditional local inequality
$$\boxed{\quad
D(X)+d_\xi(X)+e_{\xi,1}(X)+e_{\xi,2}(X)\ge c'_r/\log N,
\quad \xi\in G_N .\quad}$$
This argument is valid in every fixed degree, and in particular on all of the degree-two high sectors. It never uses exact stationary coercivity on a nonstationary vector; projection incurs the explicit leakage $D$.

Apply Theorem 2 to the minimizing start vectors in the complete degree-two complement, with the frame radius enlarged to include both anchors. The same central section $F_u$ then has $d_\xi$ and each $e_{\xi,j}$ bounded in integrated $L^2$ by $2\sqrt{\bar h_2(t)}+O(N^{-D})$, for each admissible central date $u$. Squaring and integrating the last displayed inequality on $G_N$, which has Haar measure comparable to $\log^{-4}N$, yields
$$\boxed{\quad
 C\bar h_2(t)+\int_{G_N}\|(I-P_0)F_u(\xi)\|^2\,d\xi
 \ge c''\log^{-6}N-O(N^{-2D}) .
 \quad}$$
Thus any small-bridge survivors with $\bar h_2(t)=o(\log^{-6}N)$ must retain at least order $\log^{-6}N$ nonstationary mass on **every** admissible central patch, or equivalently their average squared leakage on that patch is at least of order $1/\log^2N$. Conversely, if genuine transported minimizing sections have leakage $o(\log^{-6}N)$ on one such patch, the bridge gap has the positive logarithmic-power rate sufficient for Heisenberg-time compatible moment mixing. The near-stationarity assumption needed in this converse is open; the unconditional claim is the leakage inequality, not that converse's premise.

## 5. Relation of bridge energy to long singular survival

There is a complementary abstract converse to the positive bridge contraction theorem. For a finite stationary Markov word chain let $J=v+O(\ell)$ satisfy
$$|p_j(s,q)/\pi_q-1|\le\eta\qquad(j\ge J)$$
uniformly, with $0<\eta<1$. The fixed primitive Parry transition ensures this for $\eta=C\theta^\ell$ via an endpoint-symbol bridge of length $\ell$ followed by the prescribed word. Fix a start $s$ and complementary unit vector $X$. Set
$$g_j(q)=\frac{p_j(s,q)}{\pi_q}B_{s,q}(j)X.$$
Path concatenation gives $L^m g_J=g_{J+m}$ for the predecessor-normalized transfer. Also
$$
(1-\eta)(1-\langle X,H_{s,j}X\rangle)
\le\|g_j\|_{L^2(\pi)}^2\le1+\eta\qquad(j\ge J),
$$
by factoring out the relative probability bound from the squared-norm integral. Choosing $X$ minimizing $H_{s,J+m}$ proves
$$\|L^m\|^2\ge\frac{1-\eta}{1+\eta}(1-h_s(J+m))\qquad\text{for every }s.$$
Hence a verified global complementary singular estimate $\|L^m\|^2\le1-\delta$ implies $h_s(J+m)\ge\delta/2$ for all starts whenever $\eta\le\delta/8$. Thus for polynomial deficits the averaged bridge minimum and the long singular contraction are quantitatively interchangeable up to the logarithmic mixing/preparation length and constants, using the earlier forward bridge inequality for the other direction. This converse is valid even without a native dynamical interpretation and shows why a bound on the number, rather than absence, of large singular values cannot settle the bridge minimum. See the actual subcubic singular-rank theorem [TRACE-1309](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_finite_future_transfer_subcubic_singular_rank_and_algebraic_count.md).

## Remaining issue and suggested independent guards

The construction eliminates the rare prescribed word probability loss. It gives genuine access at logarithmic bridge clocks to all polynomial winding libraries, and can access larger radii at larger clocks with the same displayed parameter bounds. But it does not produce independent pair clocks or establish a full near-total-charge gap. TRACE-1293 already exhibits why one-design and leading-symbol constraints alone are insufficient in tensor degree two. TRACE-1298 controls exact stationary, not arbitrary superpositions of almost equal total phases. The transported central sections above need not belong to, or nearly belong to, the exact stationary space. No quantitative full collective gap on their high irreducible sectors, no complete degree-two Heisenberg compatible-moment conclusion, and no pinned comparison follows.

Suggested independent audits: (i) finite conditional-variance inequality under a measure-preserving partial permutation with prescribed common start/end labels, allowing the good set to be nonsymmetric; (ii) exact order of $S^*U$ versus $U^*S$ and the sign of both real lifts using $P_s l'=-P_u l'+l'$; (iii) two logarithmic boundary window sums (unstable at start, stable at end), verifying the factor $\lambda^{\max(a,v-2)-u}$ and absence of an endpoint future-word penalty; (iv) one-copy Choi positivity/rescaling to a completely positive bistochastic channel and Hilbert--Schmidt contraction, including zero-error case and spectator; (v) exact-stationary projection stability and the $\log^{-4}N$ patch area factor in the degree-two leakage inequality. Lean guards can certify the finite variance bound, elementary geometric sums, and positive squared-error/marginal inequalities; they do not formalize the earlier native physical basis and holonomy theorems.
