# Nonperturbative large-strength Fourier escape, triangular monitored transfer and conditioned Haar readout

**Registry:** BGS-TRACE-1800. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scope.** Exact literal finite Hamiltonian, odd $N$, fixed balanced degree $r$, fixed physical $\tau=10^{-80}$, with $\beta=N\tau\to\infty$. We prove unconditional near-contraction and a quantitative exterior block decomposition on an adaptive *flattened* anisotropic Fourier Hilbert space. A broad monitored gap then gives a direct spectral and power gap in this true analytic transfer, including individual deck averages if the moving translated monitored masks are controlled uniformly. We do not prove that outstanding higher-copy monitored gap, or zero-twist BGS.

## 1. Exact generator and cutoff, including the weighted error

Use the native conventions of TRACE522 and TRACE1603 §§2–3:
\[
 T=\begin{pmatrix}3&2\\4&3\end{pmatrix},\quad
 u(k)=k_1+k_2/\sqrt2,\quad s(k)=k_1-k_2/\sqrt2,\quad
 \lambda=3+2\sqrt2.
\]
Write $\mathcal K_r=(\mathrm{End}(\mathbb C^N))^{\otimes r}$ with normalized HS scalar product. The exact full cover is
\[
 L=e^{i\beta K}L_0,\quad (L_0f)(x)=D f(T^Tx),\quad
 K(x)=\sum_v g_v e(v\cdot x)C_v,\quad
 C_v=\mathrm{ad}\sum_{a=1}^r W_v^{[a]}.
\]
Here $D$ is the true tensor metaplectic adjoint. The actual literal support satisfies $\sum_v|g_v|\le2$, $\max_v\|v\|_\infty\le9$, $\max_v|u(v)|,|s(v)|\le16$; $\|C_v\|\le2r$. Thus $\|K\|_0\le4r$ on ordinary Fourier $\ell^2$, and $L$ is exactly unitary there. The equivariant sector is the direct sum of coefficients with internal total label $k\bmod N$ at index $k$; the full cover includes all other offsets. These are exact identities.

For definiteness assume $1024r\tau<10^{-3}$, which includes every fixed degree normally tested. Set
\[
 R=1024r\tau N,\quad a=3R/4,\quad
 w(k)=\exp\{[\chi(|s(k)|)-\chi(|u(k)|)]/N\},\quad
 \chi(t)=(t-a)_+.
\]
Use the weighted Hilbert norm $\|f\|_w^2=\sum_k w(k)^2\|f_k\|^2$. All Fourier-region projections are orthogonal. The shift by $v$ costs at most $e^{32/N}$, since $\chi(|\cdot|)$ is 1-Lipschitz. Thus
\[
 \|K\|_w\le4r e^{32/N}\le5r,\qquad \|L_0\|_w\le1
\]
for sufficiently large $N$, the second inequality from monotonicity of $\chi$ applied to hyperbolic coordinates. Let $J=\lceil32r\tau N\rceil$, $L_c=(\sum_{j=0}^J(i\beta K)^j/j!)L_0$. Its exact finite propagation is
\[
 k'=Tk+v,\quad \|v\|_\infty\le9J,\quad |u(v)|,|s(v)|\le b=16J .
\]
Both operator norm errors are
\[
 \|L-L_c\|_0,\ \|L-L_c\|_w\le\epsilon=2^{-J}.             \tag{1}
\]
Indeed the tail is bounded by $(eB/(J+1))^{J+1}/(1-B/(J+2))$, $B=5r\tau N$, using the ordinary factorial bound and the geometric ratio of subsequent terms; $eB/(J+1)\le5e/32<0.425<1/2$ and $1/(1-B/(J+2))<1.2$. In particular $\|L_c\|_0\le1+\epsilon$, **not exactly one**. For all sufficiently large $N$, $b\le.51R$.

## 2. Layer-cake operator escape, valid with arbitrary complex amplitudes

**Lemma.** Let $A$ be bounded on an ordinary Hilbert direct sum $\bigoplus_iH_i$, with block $A_{ji}=0$ whenever positive weights $d_j>c_i$. Then
\[
 \sum_j d_j^2\|(Af)_j\|^2\le\|A\|^2\sum_i c_i^2\|f_i\|^2.       \tag{2}
\]
For finite support $f$, each $t>0$ has $1_{d>t}A=1_{d>t}A1_{c>t}$ by the block support condition and ordinary Hilbert continuity. Integrate the resulting squared norm inequality against $2t\,dt$, using Tonelli. The resulting bounded map between the weighted Hilbert completions extends by density. This neither assumes positive entries nor bounds a Schur multiplier by its entrywise cap.

For each cut edge, with $|s'|\le\lambda^{-1}|s|+b,\ |u'|\ge\lambda|u|-b$, one has
\[
 \chi(|s'|)\le\chi(|s|),\qquad \chi(|u'|)\ge\chi(|u|).           \tag{3}
\]
For stable inputs at most $a$, output stays at most $a$ because $b\le(1-\lambda^{-1})a$. For larger stable inputs the absolute coordinate cannot increase. For unstable input at most $a$, the new value of $\chi$ is nonnegative; for larger unstable input the absolute coordinate cannot decrease because $b\le(\lambda-1)a$. Signs and possible sign transitions are covered by the absolute value inequalities. For $|s|>R$ the stable loss in (3) is at least
\[
 \min\{|s|-a,(1-\lambda^{-1})|s|-b\}
 \ge R\min\{1/4,1-\lambda^{-1}-.51\}=R/4 .
\]
For $|u|>R$ the unstable gain is at least $(\lambda-1)|u|-b>R/4$. Both losses may add. Put $G=\{\max(|s|,|u|)\le R\}$ and $q=e^{-R/(4N)}<1$. Every cut edge satisfies $w(k')\le w(k)$, and if $k\notin G$ satisfies $w(k')\le q w(k)$. Apply (2) to $d=w,\ c=w1_G+qw1_{G^c}$, understood pointwise. We obtain the unconditional exact estimate
\[
 \|L_cf\|_w^2\le(1+\epsilon)^2
 \big(\|f\|_w^2-(1-q^2)\|1_{G^c}f\|_w^2\big).              \tag{4}
\]
For actual $L$, (1) gives the same square bound up to $6\epsilon\|f\|_w^2$ (for $\epsilon\le1/2$); in particular $\|L\|_w\le1+2\epsilon$. This is a true fixed-physical-strength near-contraction, uniform in every internal column and without an $N$-dependent multiplier factor. A unit eigenvector with eigenvalue $z$ obeys $(1-q^2)\|1_{G^c}f\|_w^2\le1-|z|^2+9\epsilon$. This is quantitative concentration of possible near-peripheral modes, not a bound on their possible low-band multiplicity.

## 3. Exact exterior triangularization, no-return and norm gap readout

Partition all integer Fourier modes into three sets
\[
 S=\{|s|>R,\ |u|\le R\},\quad G,\quad U=\{|u|>R\}.
\]
Every cut edge from $U$ stays in $U$ since $\lambda R-b>R$; every cut edge from $G$ stays in $G$ or enters $U$, since $\lambda^{-1}R+b<R$. Thus in the order $S,G,U$, $L_c$ is exactly lower block triangular, including all infinite Fourier blocks. Both exterior diagonal blocks have weighted norm at most $(1+\epsilon)q$ by (4). All other blocks have norm at most $1+\epsilon$. Consequently, for $B_c=1_G L_c1_G$ on its retained range,
\[
 1_G L_c^m1_G=B_c^m\quad(m\ge1)                              \tag{5}
\]
exactly; paths leaving the box cannot return. This is the same true finite-innovation geometry underlying TRACE1603, now with unconditional *operator-norm* decay in the infinite exterior.

Let $\Pi$ be the constant Haar-invariant tensor space at Fourier index 0. This is reducing for both $L,L_c$: every collective adjoint generator kills Haar vectors and preserves their orthogonal complement, and $D$ fixes Haar vectors. On the full cover, constants in the fibre Haar space with nonzero base mode are not included in $\Pi$. The latter move by the bare hyperbolic shift. Fourier-region projections commute with $\Pi$. Restrict subsequent operators to $\Pi^\perp$.

Assume that the ordinary central compression $A=1_G L1_G|_{\operatorname{ran}1_G\ominus\Pi}$ obeys $\|A^t\|_0\le1/2$, for some integer $t\ge1$ with $t\epsilon\to0$. On $G$, $e^{-R/(4N)}\le w\le e^{R/(4N)}$; one fixed similarity at the two power endpoints gives
\[
 \|B_c^t\|_w\le e^{R/(2N)}(1/2+t\epsilon(1+\epsilon)^t)
 \le.6,\qquad \|B_c^j\|_w\le2\ (0\le j<t).                \tag{6}
\]
This follows from (1), ordinary unitary contraction and telescoping. The analogous conclusion holds if the assumption is made directly of the physical finite monitored blocks in §4 (with the exponentially small errors there).

Put $\mu=1-q$ and $\rho=1-\min\{\mu/4,1/(8t)\}$. For all sufficiently large $N$, the two exterior diagonal resolvents at $|z|\ge\rho$ have norm at most $4/\mu$ (their diagonal norms are at most $1-\mu/2$, eventually even $1-3\mu/4$, since $\epsilon\to0$ and $\mu$ is fixed). The central resolvent at such $z$ follows from the finite identity
\[
 (z-B_c)^{-1}=\Big(\sum_{j=0}^{t-1}z^{-j-1}B_c^j\Big)
                       (I-z^{-t}B_c^t)^{-1}.
\]
Since $\rho^{-t}\le e^{1/7}$, (6) makes the second inverse norm less than 4 and the first factor at most $3t$; hence its norm is at most $12t$. The inverse of the three-block triangular $z-L_c$ is obtained by finite forward substitution. Its diagonal blocks are the above resolvents; offdiagonals are sums of products along increasing paths through the 3 blocks, with at most two offdiagonal factors, each norm at most 2. This proves $\|(z-L_c)^{-1}\|\le Ct/\mu^2$ (e.g. $C=10^4$) on the full infinite completion and stated complement, for all $|z|\ge\rho$. By (1), if $Ct\epsilon/\mu^2<1/2$, the resolvent for true $L$ exists and is bounded by $2Ct/\mu^2$. Both conditions hold at polynomial $t$ with fixed positive $\tau$. The bounded-operator Cauchy power formula on the circle of radius $\rho$ gives
\[
 \boxed{\quad \|L^m|_{\Pi^\perp}\|_w
 \le (2Ct/\mu^2)\rho^m\quad(m\ge0),\qquad
 \rho=1-\min\{\mu/4,1/(8t)\} .\quad}                       \tag{7}
\]
No normality or dimension count is used. The rate is proportional to $1/t$, not $1/t^2$, after $t>1/(2\mu)$.

Conversely, from (5), (1), (4) and the same endpoint weight comparison,
\[
 \|A^m\|_0\le e^{R/(2N)}\|L^m|_{\Pi^\perp}\|_w+
              C m\epsilon(1+2\epsilon)^m.                 \tag{8}
\]
Here $A^m$ differs from the central cut power by ordinary telescope; the central cut power equals the central compression of $L_c^m$; and the latter is compared to $L^m$ in the weighted norm using $\|L_c\|_w,\|L\|_w\le1+2\epsilon$. Thus on polynomial time scales, a low central power loss and a full weighted power loss are effectively equivalent, up to explicit norm factors and the time cost of (7). This is an exact characterization of a remaining large-strength obstruction, not replacement by a smaller weak gate.

## 4. Native finite-band interface: equivariant versus full cover

The cut central ordinary matrix on the equivariant Fourier sector identifies isometrically with the actual physical zero-twist hard total-label compression $P_G Q_c P_G$, where $Q_c$ is the same cut collective kick times the bare metaplectic adjoint at zero. This follows by the exact module reduction of TRACE1603 §3: the coefficient at mode $k\in G$ is in total label $k\bmod N$. For $k,k'\in G$, any permitted innovation $v$ congruent to $k'-Tk$ modulo $N$ equals that integer vector because $\|k'-Tk-v\|_\infty\le8\sqrt2R+9J<N$. In particular $k\mapsto k\bmod N$ is injective on $G$. Evaluation at zero twist on this finite box is isometric by orthogonality of different total labels; all cut Fourier phases are one there. Thus all individual physical coefficients identify. The exact uncut central ordinary block and $P_G Q P_G$, $Q=(\mathrm{Ad} U_N)^{\otimes r}$, are within $2\epsilon$ by (1).

For the *full* cover the base−total offset $d=k-\mathrm{total}\bmod N$ evolves deterministically as $d\mapsto Td$. On offset $d$, evaluation of the central box identifies with the translated physical total mask $P_{G-d}$. The central cut block from offset $d$ to $Td$ thus identifies with $P_{G-Td} Q_c P_{G-d}$ with the same no-alias inequality, and the actual block with the analogous true $Q$ masks up to $2\epsilon$. For a length $t$, the full central ordinary power norm is precisely the supremum of the block-power norms over starting offsets (the offset map is a permutation), and each block is approximated by the chronological physical product
\[
 P_{G-T^td}Q P_{G-T^{t-1}d}Q\cdots P_{G-Td}Q P_{G-d}         \tag{9}
\]
with error $2t\epsilon(1+2\epsilon)^t$, uniformly in $d$. Exclude Haar invariant constants on $d=0$ in taking the complementary norm; no additional Haar direction is removed on other offsets. The finite masks in (9) are *translated and generally moving*: knowing a gap only for the zero-centered band does not control every individual deck channel. The equivariant exact scalar trace requires only the $d=0$ block. For degree two its radius here is exactly $2048\tau N$ as TRACE1603. The one-copy broad monitored theorem TRACE1317 provides zero-centered loss at a polylogarithmic clock for fixed small Green radii. Its proof uses a fixed Green radius with a smooth nonlinear total cutoff outside it and therefore also applies at the present fixed small no-wrap radius (or use the corresponding radius convention in those adapted coordinates). For degree two, the broad monitored non-adjoint/high sector loss and uniform full-cover translated losses remain unproved. Microscopic fixed or small polynomial total-band losses cannot be substituted for (9).

## 5. True compatible trace and true per-deck partial trace

The bare factor has summable singular values with the current adaptive weight:
\[
 {w(Tk)\over w(k)}
 \le e^{2a/N}\exp[-((\lambda-1)|u(k)|+(1-\lambda^{-1})|s(k)|)/N]
 \le C_{r,\tau}e^{-c\|k\|_\infty/N}.
\]
Indeed $|(t-a)_+-t|\le a$, and the combined flattening correction in the exponent is at most $2a$. The weighted bare permutation is trace class, with nuclear norm $O_{r,\tau}(N^{2r})$ in the equivariant space and $O_{r,\tau}(N^{2r+2})$ on the full cover. For the weighted kick multiplier one can use the general finite-shift generator argument: the ratio-conjugated generator $K_w$ has $\|K_w-K\|_0\le4r(e^{32/N}-1)$ since each diagonal shift-weight ratio differs from one by at most $e^{32/N}-1$ and each shift has the same uniform internal norm. On ordinary Hilbert space $K$ is self-adjoint (real Hermitian scores). Hence interaction-picture Duhamel gives $\|\exp(i\beta K_w)\|\le\exp(|\beta|\|K_w-K\|)\le C_{r,\tau}$ for $\beta=N\tau$. This does not assert $K_w$ self-adjoint. The same nuclear estimates thus hold for actual $L$, with no additional $N^2$ multiplier loss; TRACE1525 §4 already obtains the equivariant $N^{2r}$ bound by another cone factorization for the unflattened weight.

The exact TRACE522 trace identity for the equivariant cover applies here: weighted Fourier diagonal factors cancel identically, and its absolute trace-class convergence has just been proved. It reads $\mathrm{Tr} L^m=|\Theta_m|^{-1}\sum_\theta|\mathrm{Tr}V_{\theta,m}|^{2r}$. For polynomial $t$ meeting the complementary monitored contraction hypothesis in §4, (7) and the nuclear bound prove
\[
 \left|\,|\Theta_m|^{-1}\sum_\theta|\mathrm{Tr}V_{\theta,m}|^{2r}-d_{N,r}\right|
 \le C_{r,\tau}N^{2r}t\,\rho^{m-1},                         \tag{10}
\]
where $d_{N,r}=\dim\Pi$. This is superpolynomial convergence throughout $m\asymp N$ if $t=o(N/\log N)$ (fixed positive $\tau$, eventually). The same error estimate applies on a reducing collective invariant sector. For a fixed commuting permutation-unitary trace insertion J, the comparison is with Tr(JΠ), or with its corresponding restriction, not necessarily rank Π. The trace-norm error is unchanged because ||J||=1.

For the conditional average in fixed deck $h$ use the exact full-cover partial-trace identity (TRACE1613/F6, stated again in TRACE1730 support):
\[
 M_{h,m}^{(r)}=\sum_k\iota_k^*L^m\mathcal D_h\iota_k,\qquad
 \iota_k Y=w(k)^{-1}e(k\cdot x)Y.
\]
The deck operator maps each base Fourier column into itself by an internal unitary and scalar phase. This exact formula is unchanged by our diagonal amplitude weight since each $k$-diagonal cancels its two weight factors. Subtracting $\Pi$ (contributing exactly the finite Haar projection $P_{N,r}$) and factoring the first step to ensure absolute operator convergence yields
\[
 \sum_k\|\iota_k^*L^{m-1}(I-\Pi)L\mathcal D_h\iota_k\|
 \le \|L^{m-1}|_{\Pi^\perp}\|_w\, C_{r,\tau}
                      \sum_k e^{-c\|k\|_\infty/N}.
\]
Therefore if the full-cover moving-mask hypothesis (9) holds uniformly,
\[
 \boxed{\ \sup_h\|M_{h,m}^{(r)}-P_{N,r}\|_{2\to2}
              \le C_{r,\tau}N^2t\,\rho^{m-1}\ }.             \tag{11}
\]
A further factor $N^{2r}$ gives the ordinary trace norm. At fixed $r$, $t=o(N/\log N)$ suffices for superpolynomial strong convergence even for individual decks. This is a complete channel bound conditional on the actual finite monitored gap, not on weak-strength Taylor perturbation, and not a bound at a single distinguished twist.

## 6. Boundaries, earlier results and present obstacle

TRACE1290 derives true near-unit holonomy invariance on exponentially large winding libraries but does not prove a uniform coercive tensor gap. TRACE1603 directly compares true future-word singular values with a native hard Green finite matrix, with logarithmic burns and inverse-power errors. TRACE1525 already gives the sharp equivariant nuclear exponent and transfers a hypothetical symbolic spectral gap. The present theorem proves a direct, unconditional large-$\beta$ weighted near-contraction and contractive infinite exterior; it obtains (7) directly from a finite monitored power gap without symbolic gauge initialization, and gives a full-cover individual-deck extension with explicit moving-mask condition (9). The same exact finite-innovation/no-return geometry is not claimed new. The unproved ingredient for two copies is precisely a sufficiently fast broad total-band monitored loss on all complementary vectors (and moving translated bands for every deck), not the control of the large kick or transfer trace prefactor. Large-$\beta$ analyticity alone cannot furnish this loss: a scalar or zero Hamiltonian kick with bare metaplectic internal action has nontrivial total-zero invariant vectors in balanced degree two (e.g. extra individually twirled Weyl-pair orbit sums; the pair sums for disjoint Weyl orbits are linearly independent), which remain constant base modes and survive all these analytic and exterior estimates. Actual nonlinear holonomy or native broad nonpair delocalization is indispensable.

Finally, even (11) would not by itself evaluate the zero-twist canonical BGS statistic: the exponentially numerous compatible atom information barrier proved separately distinguishes absolute channel norm convergence from positive pinned scalar control.
