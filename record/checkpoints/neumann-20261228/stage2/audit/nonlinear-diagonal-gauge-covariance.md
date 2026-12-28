# Sharp nonperturbative diagonal-gauge criterion for arbitrary common-mark pairs

Candidate. Actual base `438ecf4bc3327c28d70726da1d167acd656d549a`, intrinsic input TRACE2053 Eq.(1). A second-moment theorem for a physical native matrix paired with **any** unitary: no operator-norm, generator, gap, equidistribution or randomness assumption on the second matrix. The comparison is of actual traces under the same iid temporal scalar marks, not the native unmarked BGS problem.

## 1. Uniform nonlinear statement

Write $\|A\|_2^2=\operatorname{tr}_N(A^*A)$, $P$ for diagonal conditional expectation in the primitive order-$N$ position mark basis. Let $U=U_N$ be any unitary with
\[
 \|P\operatorname{Ad}(U)P|_{\mathbf1^\perp}\|_{2\to2}\le\theta<1
\]
uniformly for the given dimensions. TRACE2053 supplies this for the actual fixed-$\tau$ model. For any unitary $V$ of the same size put
\[
 \delta=d(U,V)=\min_{E\text{ diagonal unitary},\;|\zeta|=1}\|U-\zeta E V E^*\|_2,\qquad
 T x=P(U x V^*)\quad (x\text{ diagonal}).
\]
All minima exist by compactness, and $d$ is the quotient pseudometric for the compact isometric group of diagonal conjugations and scalar phases. The common-mark second moment is exactly $M_m(U,V)=\mathbb E[\operatorname{Tr}Y_U\,\overline{\operatorname{Tr}Y_V}]=\operatorname{Tr}(T^m)$ (unnormalized trace on the $N$-dimensional diagonal space). This is the one-positive/one-negative tensor compression; no independence between the two sample traces. If centering is desired, the subtracted first-moment product is exponentially negligible on the physical native band: the mean of one word is the trace of the $m$-th power of $P_{Z=1}U$ with $P_{Z=1}$ rank one, hence $|\mathbb E\operatorname{Tr}Y_V|\le1$; for native $U$ its same bound tends to zero exponentially by the unbalanced gap, or by the position bound of TRACE557 Eq.(4).

There are constants $c,C,\eta>0$ depending only on $\theta$, and $q=1-(1-\theta)/36<1$, with the following conclusions for $N\ge2$:

* $s_2(T)\le q$ for every $V$; all eigenvalues except possibly one have modulus at most $\sqrt q$. Every eigenvalue satisfies $1-|\lambda|\ge c\delta^2$. In particular
\[
 |M_m(U,V)|\le e^{-cm\delta^2}+Nq^{m/2}.
\]
* If $\delta\le\eta$, rephase and diagonally conjugate $V$ so $\langle I,TI\rangle=1-\delta^2/2$ at the minimizer. There is then one simple eigenvalue $\lambda$ with $|1-\lambda|\le C\delta^2$; all other eigenvalue moduli are at most $\sqrt q$. In particular, without specifying a scalar gauge of $V$,
\[
 |M_m(U,V)|\ge e^{-Cm\delta^2}-Nq^{m/2}
\]
(after increasing $C$ and reducing $\eta$). Consequently, for $m/\log N\to\infty$, the modulus of the common-mark covariance tends to $1$ **if and only if** $m d(U,V)^2\to0$, and tends to zero **if and only if** $m d(U,V)^2\to\infty$. In the bounded-away-from-zero finite window, if $0<a\le m\delta^2\le b<\infty$ the modulus is bounded away from both 0 and 1. No universal finite-window coefficient is claimed for arbitrary $V$.

This works in normalized Hilbert--Schmidt distance even if the operator norm distance is nearly maximal, for instance on a sparse changed subspace. By contrast the quadratic generator theorem computes the precise coefficient in all moments under its stronger, controlled perturbation hypotheses. A small covariance by itself does not imply joint Gaussianity or independence.

## 2. Absolute-value rigidity and the second singular value

For arbitrary $A,B$ in square matrices,
\[
 \||A^*|-|B^*|\|_2^2+\||A|-|B|\|_2^2\le 2\|A-B\|_2^2. \tag{1}
\]
Indeed on self-adjoint matrices absolute value is contractive in the Hilbert--Schmidt norm: express the two squared differences in the two matrices' eigenbases $e_i,f_j$, as sums with weights $|\langle e_i,f_j\rangle|^2$ and scalar differences $||a_i|-|b_j||^2\le|a_i-b_j|^2$. Apply this to Hermitian dilations $\left(\begin{smallmatrix}0&A\\A^*&0\end{smallmatrix}\right)$ and its B counterpart to obtain (1), with identical dimension normalization on both sides.

Fix a diagonal unit vector $x$ and $s=\|Tx\|_2>0$. Write $y=Tx/s$, $h=|x|$, $k=|y|$. Orthogonal projection gives $\|Ux-yV\|_2^2=2(1-s)$, since $\operatorname{Re}\langle y,T x\rangle=s$. By (1),
\[
 \|U h U^*-k\|_2^2\le 4(1-s).
\]
Put $a=\operatorname{tr}_N h$, $b=\operatorname{tr}_N k$ in $[0,1]$. The gap controls the real inner product of the centered Hermitian diagonals: $|\langle U(h-aI)U^*,k-bI\rangle|\le\theta\sqrt{1-a^2}\sqrt{1-b^2}$. Hence
\[
 4(1-s)\ \ge\ (1-\theta)[(1-a^2)+(1-b^2)]+(a-b)^2. \tag{2}
\]
No singular value of the channel associated to $V$ enters.

In every complex two-dimensional subspace of diagonal vectors there is a unit $x$ with $\operatorname{tr}_N|x|\le2\sqrt2/3$. Take orthonormal $x_1,x_2$ in normalized HS, and random unit coefficients $(u_1,u_2)$ uniform on the sphere of $\mathbb C^2$. Then $\mathbb E|u_1 (x_1)_i+u_2 (x_2)_i|=\frac23(|(x_1)_i|^2+|(x_2)_i|^2)^{1/2}$ at every site since $|u_1|^2$ is uniform on $[0,1]$ (e.g. normalize two independent standard complex Gaussians). Average and apply Cauchy. Choose this unit vector in the subspace of the top two right singular vectors of $T$, so $s\ge s_2(T)$, $1-a^2\ge1/9$. If $s=0$ the assertion is automatic; otherwise (2) gives $s_2\le1-(1-\theta)/36$. Since $s_1\le1$ and the induced exterior-square operator has norm $s_1s_2$, the product of the two largest eigenvalue moduli is at most $q$. This can be seen directly by triangularizing $T$ in an orthonormal Schur basis and reading the exterior-square diagonal entries. The second eigenvalue modulus is therefore at most $\sqrt q$, counting algebraic multiplicity, even if $T$ is nonnormal.

## 3. Global spectral upper and inverse synchronization

For an eigenvector $x$ of unit norm with $Tx=\lambda x$, $\lambda\ne0$, one has $y=\lambda x/|\lambda|$, so $k=h$. By (2), $1-a^2\le2(1-|\lambda|)/(1-\theta)$. Let $E$ be the diagonal phases of $x$ (assign any unit phase at its zero entries). Then $\|x-E\|_2^2=2(1-a)\le2(1-a^2)$. By two unitary triangle inequalities,
\[
 \delta\le\|UE-(\lambda/|\lambda|)EV\|_2\le 2\|E-x\|_2+\sqrt{2(1-|\lambda|)}
 \le\left(4/\sqrt{1-\theta}+\sqrt2\right)\sqrt{1-|\lambda|}. \tag{3}
\]
The same resulting upper bound for $|\lambda|$ holds at zero since $\delta\le 2$. Ordinary trace of powers depends only on eigenvalues with algebraic multiplicity, giving the first estimate.

Conversely, gauge-align $V$ at the minimum with $\operatorname{Re}\operatorname{tr}_N(UV^*)=1-\delta^2/2$; the optimizing scalar makes this trace real nonnegative. Diagonal conjugation preserves each marked trace exactly; rephasing only changes $M_m$ by a unit scalar of $m$-th power. In the new coordinates $e=I$ is unit, $a=\langle e,T e\rangle=1-\delta^2/2$. Suppose $\delta$ is small enough that $a>q$. The leading right singular vector $u$ of $T$ is unique up to phase since $s_1\ge a>s_2$. From $a^2\le\|Te\|^2\le |\langle u,e\rangle|^2+q^2(1-|\langle u,e\rangle|^2)$ we obtain $(1-q^2)(1-|\langle e,u\rangle|^2)\le1-a^2\le\delta^2$. Therefore for each unit $w\perp e$, $\|Tw\|^2\le q^2+(1-q^2)|\langle u,w\rangle|^2\le q^2+\delta^2$. Write the block matrix on $e\oplus e^\perp$ as $\left(\begin{smallmatrix}a&b\\c&A\end{smallmatrix}\right)$. By contraction, $\|b\|,\|c\|\le\sqrt{1-a^2}\le\delta$ and $\|A\|\le\sqrt{q^2+\delta^2}$. Fix $\rho=(1+q)/2$, and require $\delta\le\eta$ sufficiently small so $\|A\|<\rho$. For $\delta>0$ on $|z-a|=K\delta^2$ with $K=4/(1-\rho)$, reduce $\eta$ further so $|z|\ge(1+\rho)/2$ on the disk. Then $|b(z-A)^{-1}c|\le2\delta^2/(1-\rho)<K\delta^2$. By the scalar Schur determinant and Rouché, exactly one simple eigenvalue lies in that disk, so $|1-\lambda|\le(K+1/2)\delta^2$. At $\delta=0$, $e$ is already an exact fixed vector and $s_2\le q$ gives simplicity. Reduce $\eta$ so the near-unit eigenvalue has modulus $>\sqrt q$, the rest being $\le\sqrt q$ as above. Exponentiating $1-C_0\delta^2\ge e^{-2C_0\delta^2}$ for sufficiently small $\delta$ yields the lower bound. If $|M_m|\to0$ but $m\delta^2$ has a bounded subsequence, $m\to\infty$ forces $\delta\to0$ on it and the lower bound gives a contradiction. If $|M_m|\to1$ the global upper bound forces $m\delta^2\to0$; the converse and the finite-window bounds follow similarly.

## 4. Circular conjugate versus ordinary correlation

For the native mark $Z=\mathrm{diag}(e_N(i))$ let $J$ be the real permutation $i\mapsto-i$ and $\mathfrak a(V)=J\bar VJ^*$. Then $J\bar ZJ^*=Z$ and for each identical mark history $\operatorname{Tr}Y_{\mathfrak a(V)}=\overline{\operatorname{Tr}Y_V}$. Thus the entire theorem applies *also* to $\mathbb E\operatorname{Tr}Y_U\,\operatorname{Tr}Y_V$ with distance $d(U,\mathfrak a(V))$. For the literal native one may choose the labeled eigenbasis of the exact order-$N$ primitive mark; the cyclic charge relabeling pairing $j$ with $-j$ implements this antiunitary. The unbalanced native gap for two positive factors (as proved by the balanced-square Weyl shear of the companion critical theorem) gives a constant norm bound $<1$ on $P_{0,2,0}(U\otimes U)P_{0,2,0}$. Under the conjugated index change this is precisely $T(U,\mathfrak a(U))$, so the lower near-unit eigenvalue bound in §3 implies $d(U,\mathfrak a(U))\ge\eta_0>0$ uniformly at large $N$. The map $\mathfrak a$ is an isometry of the diagonal-conjugation/scalar quotient. The triangle inequality consequently gives $d(U,V)+d(U,\mathfrak a(V))\ge\eta_0$. The ordinary and anomalous second moments cannot both remain nonzero along $m/\log N\to\infty$ with simultaneous finite critical distances; at each $N$ at least one of the two second moments is exponentially small in $m$ up to the $Nq^{m/2}$ term. Taking $V=\mathfrak a(U)$ gives the explicit obstruction to inferring joint independence from the vanishing ordinary covariance alone.

**Prior and boundary.** TRACE2061's local controlled-op regime and the critical tangent coefficient concern all fixed degrees, not this arbitrary-unitary nonlinear classification. The only native gap for §§1–3 is the single degree-one zero-character compression; §4's chirality separation additionally uses an unbalanced gap implied by native balanced degree two. Hermitian absolute-value/Schur/minmax/exterior-power arguments are classical; no historical priority claim is made. Neither unmarked $V_N$, a collective primitive signed sum, the full conjectured local process, nor general all-degree nonlinear synchronization is inferred.
