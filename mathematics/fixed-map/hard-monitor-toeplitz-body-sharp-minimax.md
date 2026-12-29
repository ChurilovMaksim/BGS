# The whole matrix Toeplitz moment body and its sharp horizon-dependent distance from one native power range

**Registry:** BGS-TRACE-1858. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

Let $D=PQP$ be the literal hard four-endpoint monitored contraction on the fixed tower $N=41^n$, $\tau=10^{-80}$, $d=N^4$, and $c=D_2\log(3+2\sqrt2)/2$. Work on the retained Hilbert space, optionally with its reducing rank-two permutation block removed. Choose a common short-clock constant $a>0$ for the colored subspace and even-time low-rank approximation below. Fix $0<\alpha<a$, put $L=\log N$, $m=\lfloor\alpha L\rfloor$, $\ell=\lfloor3m/4\rfloor$, $p=\lfloor m/8\rfloor$. There is $b_\alpha>0$ such that at all large levels one may take
\[
                    K_N=\lfloor b_\alpha N^{4-c\alpha}\rfloor.
\]
Take $a$ small enough that this exponent is positive. For $1\le h\le p$, $1\le k\le K_N$, define the matrix moment body and the *spatial* native power range by
\[
 \begin{split}
 \mathcal T_{h,k}&=\{(C_1,\ldots,C_h):[C_{j-i}]_{0\le i,j\le h}\succeq0,
                \ C_0=I_k,\ C_{-s}=C_s^*\},\\
 \mathcal R_{h,k}(D)&=\{(Z^*D^sZ)_{s=1}^h: Z^*Z=I_k\}.
 \end{split}                                                     \tag{1}
\]
All entries are complex $k$-by-$k$ matrices. These are compact finite-dimensional sets. The first is the normalized section of the positive block Toeplitz cone; it is not the set of geometric progressions $(B^s)$. The second uses one isometry for the entire tuple and is **not** convexified or enlarged by external copies of $D$. Distances use the maximum of the $h$ operator norms, with no division by $h$ or $k$.

**Exact inclusions.** Put $r=e^{-20/\ell}$. Then
\[
    \{(r^s C_s)_{s=1}^h:C\in\mathcal T_{h,k}\}
          \ \subseteq\ \mathcal R_{h,k}(D)\ \subseteq\ \mathcal T_{h,k}.          \tag{2}
\]
There is a second, nongeometric exact inclusion. Write $u_j=\sin(\pi(j+1)/(\ell+1))$ for $0\le j<\ell$, and
\[
 \gamma_{\ell,s}=\frac{\sum_{j=0}^{\ell-1-s}u_ju_{j+s}}{\sum_{j=0}^{\ell-1}u_j^2}.
\]
For some $\delta_1>0$, set $t_N=N^{-\delta_1}$, $b_s=(1-t_N)\gamma_{\ell,s}$ for $s\ge1$, $b_0=1$. The whole set $\{(b_sC_s)_{s=1}^h:C\in\mathcal T_{h,k}\}$ is also in $\mathcal R_{h,k}(D)$. A target such as $C_s=I$ for even $s$ and $0$ for odd $s$ belongs to (1), as seen by giving equal mass to phases $1$ and $-1$. When $h\ge2$ its first two entries cannot be powers of any one matrix.

**Uniform minimax law.** Let $0<\theta<1$ be fixed. Uniformly for *every* integer $1\le h\le p$ and $\lceil\theta K_N\rceil\le k\le K_N$,
\[
 c_\alpha\,(h/L)^2\ \le\
 \sup_{C\in\mathcal T_{h,k}}\ \inf_{Z^*Z=I_k}\ \max_{1\le s\le h}
             \|C_s-Z^*D^sZ\|
 \ \le\ C_\alpha\,(h/L)^2                                      \tag{3}
\]
for all sufficiently large $N$ (the starting level may also depend on $\theta$). The upper bound holds for every $1\le k\le K_N$. This is precisely the Hausdorff distance of the two sets in (1), since the reverse directed distance is zero. In particular at the stated capacity worst-case accuracy tends to zero **if and only if** $h=o(\log N)$. At $h=1$ the resolution is already of order $(\log N)^{-2}$; at a fixed positive fraction of the allowed logarithmic window it stays bounded away from zero. The order $1/\ell$ radius loss of a *geometric* dilation in (2) is not the minimax error at the first lag: the sine-window realizer has a quadratic first-lag loss.

## 1. Normalized Toeplitz positivity is the right unconstrained target

Every $C\in\mathcal T_{h,k}$ has a finite unitary model: there are a unitary $U$ on a space of dimension at most $(h+1)k$ and an isometry $E:\mathbb C^k\to\mathcal K$ with $C_s=E^*U^s E$ for $0\le s\le h$. To see this even on the singular boundary, realize the positive block matrix as the Gram of $A_0,\ldots,A_h:\mathbb C^k\to\mathcal K$, with $A_i^*A_j=C_{j-i}$, and take $\mathcal K$ to be their joint span. The map $\sum_{j<h}A_jx_j\mapsto\sum_{j<h}A_{j+1}x_j$ preserves norm squared exactly, since the two principal Gram blocks coincide. It respects all linear relations and hence is an isometry onto the span of $A_1,\ldots,A_h$. The two spans have equal dimension by that isometry. As they lie in the same finite-dimensional $\mathcal K$, their orthogonal complements have equal dimension as well; matching orthonormal bases of those complements extends the isometry to a unitary. This does not require the block Toeplitz matrix to be nonsingular. With $E=A_0$ it then has $U^jE=A_j$ through $h$. In particular $\|C_s\|\le1$. This elementary construction is the familiar finite matrix trigonometric moment problem, not a new moment-existence theorem; see S. Zagorodnyuk, [*The truncated matrix trigonometric moment problem: the operator approach*](https://arxiv.org/abs/1012.1534).

Conversely the moments of **any** contraction, compressed to any fixed subspace, lie in this body. For completeness, dilate a contraction $A$ to a unitary through $h$ steps on $h+1$ copies of its original space by the map
\[
 (x_0,\ldots,x_h)\longmapsto
 (A x_0+(I-AA^*)^{1/2} x_h,\ (I-A^*A)^{1/2}x_0-A^*x_h,\ x_1,\ldots,x_{h-1}).
\]
The two defect coordinates are unitary by the singular value decomposition. No signal from the first register can return around the last before $h+1$ steps. With $J$ insertion into the first register, $J^*U_A^sJ=A^s$ for $s\le h$. Thus $[Z^*A^{[j-i]}Z]_{ij}$ is the positive Gram of $U_A^j JZ$, where negative bracketed powers mean adjoint positive powers. Taking $A=D$ proves the outer inclusion *exactly*, not merely up to a semiclassical remainder.

## 2. Transfer every matrix moment tuple at full native multiplicity

The colored theorem `c309ddb4780d267cd5ab3770af613c68bde3f9319ba8ba8f960b7f8809a756fc` and its actual-power transfer `207ceed2d6206fb6f34d11c969532943920f674bb444311d904eb6db041673de` give a common $W:\mathbb C^\ell\otimes\mathbb C^M\to\mathcal H_{\rm ret}$ with $M\ge K_N$ and all $W^*D^sW$ within $\epsilon_N=O(N^{-\delta_0})$ of $J_\ell^s\otimes I_M$ for $s\le p$. We use the abstract robust moment lemma in `hard-monitor-exact-logarithmic-power-dilations.md`, historically reviewed SHA-256 `7015820525bb378b1a9b5223f9a27404c6aef1ef947b6dc820ef8bc760799e65`, §1: if a Hermitian $k$-by-$k$ Laurent polynomial of degree $<\ell$ has constant coefficient $I$ and uniform lower bound $>2p\epsilon_N I$, its first $p$ positive-frequency coefficients are realized *exactly* by a single native isometry for the actual powers. This result uses a normalized matrix Fejér–Riesz factor and finite-dimensional Brouwer; it is not inferred just by replacing products of compressed matrices.

Given any $C\in\mathcal T_{h,k}$, realize it by $U,E$ from §1, and decompose $U=\sum_j e^{i\phi_j}P_j$. The matrices $A_j=E^*P_jE$ are positive, sum to $I$, and give the prescribed moments through $h$; they need not commute. For any positive scalar trigonometric polynomial $K$ with constant coefficient $1$, the matrix polynomial $F(t)=\sum_j K(t+\phi_j)A_j$ has the same pointwise floor and degree. Its $s$-th positive coefficient is the scalar coefficient of $K$ times $E^*U^sE$, regardless of matrix commutativity. This automatically supplies an extension through $p$ even when $h<p$; unprescribed coefficients do not have to vanish.

Use first the flat-prefix tapered Poisson polynomial from §2 of the exact-moment source. Its coefficients equal $r^s$ for $s\le p$, $r=e^{-20/\ell}$, its degree is strictly less than $\ell$, and its floor is at least $20/(8\ell)$. This exceeds $2p\epsilon_N$ at large levels. Applying the same lemma gives the first inclusion in (2). For the second, use
\[
 K(t)=t_N+(1-t_N)\frac{|\sum_{j=0}^{\ell-1}u_j e^{ijt}|^2}{\sum_{j=0}^{\ell-1}u_j^2},\qquad t_N=N^{-\delta_1},\quad 0<\delta_1<\delta_0.
\]
Its floor $t_N$ exceeds $2p\epsilon_N$ eventually and its nonconstant coefficients are $b_s$. Although the finite target model in §1 uses up to $(h+1)k$ dimensions, only its **matrix-valued coefficients of size $k$** enter the robust lemma. There is no factor $h$ in the native multiplicity requirement. By the zero-extension sine identity of the actual-power transfer,
\[
 0\le 1-\gamma_{\ell,s}\le s^2(1-\cos(\pi/(\ell+1)))\le \frac{\pi^2s^2}{2(\ell+1)^2}.
\]
Since $\|C_s\|\le1$ and $t_N=o(L^{-2})$, the second exact inclusion proves the upper bound in (3) uniformly starting at $h=1$.

## 3. A matching obstruction for every integer horizon

The lower bound concerns the same finite $D$ and the same matrix multiplicity; no alternative model supplies it. We use the short native upper in TRACE-1834 §1: for every even $2\le T\le aL$, $D^T$ is within $C N^{-1}$ in operator norm of rank at most $C d e^{-cT}$, uniformly in $T$. On a reducing summand one can compress the approximant with no worse rank or error. Choose fixed $\alpha<\beta<a$, $\eta=(a-\beta)/8>0$. For any $1\le h\le p$ let
\[
 s=\min(h,\lfloor\eta L\rfloor),\qquad
 n=2\left\lceil \frac{\beta L}{2s}\right\rceil,\qquad T=ns.
\]
For all large levels, $1\le s\le h$, $s\ge c'_\alpha h$, $T$ is even, and $\beta L\le T<\beta L+2s\le(\beta+2\eta)L<aL$. The comparison $s\gtrsim_\alpha h$ follows from $h\le\alpha L/8$ and $\lfloor\eta L\rfloor\ge\eta L/2$. Consequently $Q=D^s$ has $Q^n$ within $\varepsilon=CN^{-1}$ of a rank $R\le CN^{4-c\beta}=o(K_N)$ map. We have $n+1\le C_\alpha L/s$ uniformly, including $h=1$ and integer rounding at the long end.

We need the finite observation upper with constants independent of the varying $n$. On any unit vector $x$ in the kernel of that rank-$R$ approximant, $\|Q^n x\|\le\varepsilon$. Set $F=(I-Q^*Q)^{1/2}$ and $y_j=F Q^j x$. Direct bilinear telescoping gives
\[
 \langle Qx,x\rangle =\sum_{j=0}^{n-1}\langle FQ^{j+1}x,FQ^jx\rangle+\langle Q^{n+1}x,Q^n x\rangle,
 \qquad \sum_{j=0}^{n-1}\|y_j\|^2=1-\|Q^n x\|^2 .
\]
Whichever complex-inner-product convention is used, take the real part aligned to the tested phase below. The end terms have absolute values at most $\varepsilon$ (the summand ending in $y_n$) and $\varepsilon^2$ (the final bilinear term). The remaining $n-1$ adjacent products form a length-$n$ phase-twisted path, whose Hermitian maximum eigenvalue is $\cos(\pi/(n+1))$: remove the phase by diagonal unitary conjugation and use the sine eigenvectors of the tridiagonal matrix with nearest-neighbor entries $1/2$. The sum of squared inputs is at most one. Hence for every unit phase $\xi$,
\[
 \lambda_{R+1}(\operatorname{Re}(\bar\xi Q))
        \le \cos(\pi/(n+1))+\varepsilon+\varepsilon^2 .              \tag{4}
\]
In (4) Hermitian eigenvalues are numbered in descending order. The proof uses a codimension at most $R$ space, not an assertion that the whole $Q$ is close to a nilpotent matrix. The same finite observation method underlies TRACE-1839.

For every phase $\zeta$ consider the *legitimate Toeplitz target* $C_s=\zeta^s I_k$, from a single unitary point mass. Any proposed rank-$k$ isometry $Z$, $k\ge\theta K_N$, has a unit vector in its image intersecting the kernel above, since $R<k$ eventually. Taking $\xi=\zeta^s$ in (4), or using its proved kernel inequality directly, gives
\[
 \|Z^*D^s Z-\zeta^s I_k\|\ge1-\cos(\pi/(n+1))-\varepsilon-\varepsilon^2.
\]
Use $1-\cos(\pi/(n+1))=2\sin^2(\pi/(2(n+1)))\ge2/(n+1)^2$. Uniformly for $s\ge1$ this dominates $O(N^{-1})$, and $n+1\le C_\alpha L/s$ now yields $\gtrsim_\alpha (h/L)^2$. This proves the matching order for each admissible horizon, independent of phase and $k$ in the stated capacity band. In particular the power-small approximation error is absorbed uniformly even at $s=1$, since $n+1=O(L)$. In particular the constant lower at $h\asymp L$ is an obstruction even to uniformly **approximating** all moment tuples; no lower statement at a fixed microscopic matrix multiplicity is implicit.

The finite Toeplitz extension, unitary dilation, matrix factorization and path numerical radius are established principles. What the native inputs give is an exact inclusion for the entire positive matrix correlation body at growing time and multiplicity, and the sharp distance to the true spatial range throughout that window. The inequalities do not identify an invariant target system, prescribe general adjoint words, prove a spectral filling of $D$, or settle the unmonitored pinned form factor.
