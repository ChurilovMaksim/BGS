# The genuine hard clean-force transfer retains the whole physical pair-gap spectrum

For the unmodified odd-dimensional native $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, let $\delta=10^{-75}$. In the actual unmarked pair of position paths, retain the hard condition
\[
 |\,6d_j-d_{j-1}-d_{j+1}\,|_N<\delta N\quad\text{at every date},\qquad d_j=y_j-x_j.
\]
Let $\mathcal L$ be the exact one-step signed transfer remembering the last two offsets, with **no** kick randomization, normalization by probabilities, diagonal removal, or time truncation. It has dimension $N^3$ (previous offset, current offset, current base letter). Below all operator norms are the ordinary Hilbert-space norms. Write $Q=\operatorname{Ad} U_N$ on the $N^2$-dimensional Hilbert–Schmidt space. There is a native constant $c>0$ such that at all sufficiently large odd $N$:

* $\mathcal L$ has a genuinely invariant splitting with slow dimension $N^2$ and fast dimension $N^3-N^2$. The slow operator in explicit well-conditioned coordinates (intertwiner of norm and inverse norm $1+O(e^{-cN})$) is $B$ with $\|B-Q\|\le e^{-cN}$. The square of the fast block in the coordinates below has norm at most $e^{-cN}$. The global oblique projections have at most polynomial norms; orthogonality of slow and fast is **not** claimed.
* Counting algebraic multiplicity, the $N^2$ slow eigenvalues can be bijected to the entire physical pair-gap multiset $\{z_i\bar z_j:1\le i,j\le N\}$, $z_i\in\operatorname{spec}U_N$, with error at most $e^{-cN}$ per eigenvalue. Every other eigenvalue has modulus at most $e^{-cN}$. No separation, semisimplicity, or diagonalizability of the monitored spectrum is assumed. The known universal scalar memory contributes exactly one eigenvalue 1 and otherwise zero. After deleting that whole memory lane at least $N-1$ eigenvalues still lie within $e^{-cN}$ of 1, and all physically separated gap clusters retain their multiplicities.
* With ordinary unnormalized traces, $\operatorname{tr}\mathcal L^m=|\operatorname{tr} U_N^m|^2+O(e^{-cN})$ uniformly for every integer $1\le m\le e^{cN}$, after decreasing $c$. The left side is precisely the full coherent signed subtotal on the all-clean physical force, not an artificial unitary trace used as a comparator.

Thus hard clean-force screening does not give a collective pressure or spectral-radius gap after scalar removal. Its genuinely nonnormal many-record transfer contains an exponentially accurate copy of the physical quantum gap operator itself. This is a structural obstruction on the *complete* dense clean signed sum, strengthening a bound on discarded traces or the existence of an isolated long-lived state. It is not a result about the different total-Weyl hard-aperture operator on balanced multiple copies. Neither the signed value on the remaining primitive force sector at $m\asymp N$ nor the fixed-$\tau$ BGS/Sine$_2$ conjecture is determined.

## 1. Exact memory, physical orientation, and native one-edge truncation

For each offset $b$ take the matrix-unit fiber $\{|u\rangle\langle u+b|\}_{u\bmod N}$. Between fibers $b$ and $l$ the matrix of $Q$ is $U_{vu}\overline{U_{v+l,u+b}}$ (row $v$, column $u$). The hard lift from state $(a,b,u)$ to $(b,l,v)$ multiplies this matrix element by $\mathbf1_{\{|6b-a-l|_N<\delta N\}}$; all other transitions vanish. Cyclic matrix multiplication now sums precisely all true closed position pairs with that condition. The direction in this display follows the column-to-row path; reversing all dates identifies it with $f(x)=\prod_j U_{x_j,x_{j+1}}$. The hard force and the complete unmarked sum are invariant under reversal or common offset negation. This proves the claimed trace interpretation at every $m\ge1$, including a repeated edge or coincident neighbors. Compare the native offset-block identity of TRACE478 and the full physical force classes of TRACE2064.

Change basis within each current offset fiber to the ordinary orthonormal Weyl operators $W_\alpha/\sqrt N$, $\alpha=(k,b)$ (ordinary midpoint phase is a fiberwise scalar per mode). This is a unitary change on every memory copy. Write $b(\alpha)=\alpha_2$. With the standard bare covariance $T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)$, $M_N W_\alpha M_N^*$ is $W_{T\alpha}$ up to a unit scalar. In this basis, for any single-edge matrix $A$, its genuinely masked memory lift is
\[
 (L_A)_{(h,\beta),(a,\alpha)}
 =\mathbf1_{\{h=b(\alpha)\}}\,
   \mathbf1_{\{|6b(\alpha)-a-b(\beta)|_N<\delta N\}}\, A_{\beta\alpha}.            \tag{1}
\]
In particular $\mathcal L=L_Q$ in this basis. A global consistent sign for the vertical labels does not change (1).

Set $\epsilon=1000\tau=10^{-77}$ and define $Q_0$ by retaining the exact matrix entries of $Q$ only when $|\beta-T\alpha|_{\infty,N}\le\epsilon N$, using coordinatewise least residues. This is not a bare-map substitution or a small-$N\tau$ series truncation. In the native Weyl generator table each Lie insertion shifts the two labels by a vector with $|h|+|l|\le9$, and its total absolute column contribution before the time factor is bounded by $2N\sum|c_{hl}|\le 2N(79/50)$, since the finite Weyl commutator sine has modulus at most one. These are the literal table/finite Weyl bounds used in TRACE495 and the native polynomial-force conic estimate. Bare transport is first, then the kick. At order $j$ the total absolute mass in any one column is bounded by $(2N|\tau|(79/50))^j/j!$; for any term landing outside the stated shell one needs $j>\epsilon N/9$, also in the presence of modular aliases. For such $j$, the factorial bound gives
\[
 \frac{(2N\tau(79/50))^j}{j!}
 \le \left(\frac{2e(79/50)9}{1000}\right)^j < (0.08)^j .
\]
Thus every omitted entry is $O(e^{-c_0N})$ for a fixed positive (very small) $c_0$. An extra polynomial factor in $N$ can be absorbed by decreasing $c_0$. Consequently
\[
 \|Q_0-Q\|+\|L_{Q_0}-L_Q\|\le e^{-c_1N}.                            \tag{2}
\]
For the second inequality use (1) directly: even $N^3$ times the maximum omitted entry suffices. We do not infer norm monotonicity under entrywise masking of a signed matrix. In particular $Q_0$ is invertible, with norm and inverse norm $1+O(e^{-c_1N})$. Only omitted *innovations* are small; the true operator $Q$ need not be close to the bare cat matrix.

## 2. Two near-bare innovations make the clean-force mask redundant

On a consecutive pair of retained edges write $\beta=T\alpha+e$, $\gamma=T\beta+f$ modulo $N$, with coordinate lifts bounded by $\epsilon N$. Since $T^2-6T+I=0$ and $T-6I=-T^{-1}$,
\[
 \gamma-6\beta+\alpha=(T-6I)e+f\pmod N.
\]
Its second coordinate has centered modulus at most $(4+3+1)\epsilon N<\delta N$. This is an exact modular implication, not a local linearization of the nonlinear classical map. Hence the second mask in any two consecutive $Q_0$ edges is automatically satisfied even if the first edge starts with arbitrary inconsistent memory.

Let $E=\mathbb C^{N^2}$ be physical Weyl space, $\mathcal H=\mathbb C^{N^3}$ the memory space. Define the forgetful sum $C:\mathcal H\to E$ and one-edge embedding $J:E\to\mathcal H$ by
\[
 (Cv)_\alpha=\sum_a v_{a,\alpha},\qquad
 (Jx)_{h,\beta}=\sum_{\alpha:\,b(\alpha)=h}(Q_0)_{\beta\alpha}x_\alpha .
\]
Then $CJ=Q_0$, $\|C\|=\sqrt N$, and $\|Jx\|^2=\sum_h\|Q_0 P_hx\|^2$, where $P_h$ projects to incoming offset $h$. Thus $J$ and its inverse on its range have norms at most $1+O(e^{-c_1N})$. The *unmasked* memory step with matrix $Q_0$ is $JC$. Put $L_0=L_{Q_0}$. The exact two-edge implication gives
\[
                  L_0J=JQ_0,\qquad L_0^2=J C L_0 .                   \tag{3}
\]
For the first identity expand $L_0J$: the preceding edge creating the memory and the current edge are both retained, so the mask equals one, and summing the earlier mode gives $JCJ=JQ_0$. For the second expand two steps starting at an arbitrary memory. The *first* mask must still be kept, but the second is one on each nonzero summand. In particular it would be incorrect to replace $L_0$ globally by $JC$ on arbitrary states.

The explicit projection
\[
                      P_0=JQ_0^{-2}C L_0                               \tag{4}
\]
has range $\operatorname{ran}J$, since $P_0J=J$, and commutes with $L_0$ by (3). Moreover $L_0^2P_0=L_0^2$. Consequently $L_0$ on $P_0\mathcal H$ is conjugate by $J$ to $Q_0$, and on $(I-P_0)\mathcal H$ its square vanishes. All norms in (3)–(4) are polynomially bounded (even the crude $\|L_0\|\le N^3$ suffices). The nilpotence index of the entire extraneous block is at most **two**, not a power increasing with dimension. This prevents a dimension-dependent unstable perturbation radius.

## 3. Stable nonnormal splitting and multiplicity matching

On $|z|=1/2$ the physical resolvent of $Q$ has norm at most 2 because $Q$ is unitary; (2) bounds the $Q_0$ resolvent by 3 eventually. On the slow part use the conjugacy in (3) and on the fast part use $(z-F_0)^{-1}=z^{-1}I+z^{-2}F_0$ for $F_0^2=0$. Together with the polynomial bounds on $P_0,I-P_0$ this gives
\[
 \sup_{|z|=1/2}\|(z-L_0)^{-1}\|\le N^{O(1)}.
\]
Equivalently the whole-space formula is $z^{-1}I+z^{-2}L_0+z^{-2}J(z-Q_0)^{-1}C L_0$, obtained using (3). The Neumann series and contour resolvent identity with (2) show that the exterior spectral projection $P$ of $\mathcal L$ (identity minus the inner Riesz projection) has $\|P-P_0\|\le e^{-c_2N}$. No positivity or normality of $\mathcal L$ was used. The intertwiner
\[
 D=P P_0+(I-P)(I-P_0)=I+(P-P_0)(2P_0-I)
\]
satisfies $PD=DP_0$ and $\|D-I\|+\|D^{-1}-I\|\le e^{-c_3N}$. Thus $\widehat L=D^{-1}\mathcal L D$ commutes with $P_0$ and $\|\widehat L-L_0\|\le e^{-c_4N}$. In physical slow coordinates
\[
 B=J^{-1}\big(\widehat L|_{\operatorname{ran}J}\big)J,\qquad
 \|B-Q\|\le e^{-c_5N}.
\]
The true slow intertwiner $DJ$ and its inverse on its range have norms $1+O(e^{-c_5N})$. For $F=\widehat L|_{\ker P_0}$ one has $\|F^2\|\le e^{-c_5N}$ by $F_0^2=0$, polynomial $\|F_0\|$, and (2)–(4). All exponential constants here and below may be decreased to absorb fixed factors and polynomials. This proves the operator assertion.

For clarity, normality of $Q$, not of $B$, gives the two-way multiplicity conclusion. Let $s=e^{-c_5N}$ be an upper bound on the slow error. The spectra of every $Q+t(B-Q)$, $0\le t\le1$, lie in the closed $s$-neighborhood of $\operatorname{spec}Q$, by the unitary resolvent bound. In each connected component of the union of open disks of radius $2s$ about those physical eigenvalues the number of roots, algebraic multiplicities included, is therefore constant in $t$ (there is a boundary outside the $s$ neighborhood). There are at most $N^2$ centers, so each component has diameter at most $4N^2s$. Match the two multisets within each component; this costs an exponentially small error and needs no lower bound for adjacent physical pair gaps. All fast roots have absolute value at most $\|F^2\|^{1/2}$. The eigenvalues of $Q$ are exactly $z_i\overline{z_j}$, including multiplicity even for repeated $z_i$.

The universal physical identity mode is $\alpha=0$, lying in offset zero and reducing for both $Q$ and $Q^*$. Hence its entire memory copy $\operatorname{span}\{(a,0): a\bmod N\}$ and its Euclidean orthogonal complement reduce (1). On that copy $(a,0)$ maps to $(0,0)$ with coefficient $\mathbf1_{\{|a|_N<\delta N\}}$. This is an idempotent of rank one, with trace of every positive power exactly 1. Unitarity gives at least $N$ copies of the eigenvalue 1 in the physical $Q$ (all diagonal eigenmatrix units in a $U_N$ eigenbasis). Deleting the scalar memory therefore leaves at least $N-1$ true non-fast eigenvalues exponentially near 1. One should not remove all $N$ physical diagonal eigenmatrix directions as if they were the single universal identity.

Finally $\operatorname{tr}\mathcal L^m=\operatorname{tr}B^m+\operatorname{tr}F^m$. As $\|Q\|=1$, the slow trace error is at most $N^2m s(1+s)^{m-1}$ by telescoping. The fast trace is bounded in absolute value by $N^3\|F^2\|^{m/2}$ using its eigenvalues; this is valid even for $m=1$ and nonsemisimple $F$. Taking, for instance, $m\le e^{c_5 N/4}$ gives the asserted exponentially accurate long-clock identity with a smaller common constant. This is consistent with the older Ward estimate TRACE476 $N^2[(1+e^{-\eta N})^m-1]$, whose finite inclusion–exclusion also remains small in a suitable exponential time interval. No Turán power-sum inequality, statistical model, assumed BGS behavior, or unproved Egorov estimate enters the new pole theorem.

**Interpretation at the fixed pin.** A transfer replacing the exact signed coefficients by a positive classical weight, deleting memory before applying the gate, or retaining only a prescribed individual force fiber is a different object. For the actual full clean transfer an attempt to prove a uniform spectral-radius bound below 1 off the universal scalar is contradicted by the theorem. Spectral analysis of its surviving slow operator, even eigenphase by eigenphase on exponentially fine scales, re-encodes the original pair-gap spectrum. Neither this equivalence nor a mean or Plancherel law of force records decides the Heisenberg-band signed sum for $U_N$.
