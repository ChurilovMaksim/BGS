# Actual near-Heisenberg complementary transfer modes cannot have large-factor partial-swap structure

Use the literal native map at $N=41^n$, $\tau=10^{-80}$, physical dual-Bloch fibres, and actual two-leaf winding holonomies $W_l(\theta)$. The direct inputs are the amplified native product/partial-swap theorem `8b82c014d41a1404e0bdd76dd7737a8f37fe85281e5cefd5d699f2b9481bf112` (and its unit-flux precursor `9224132a45b2a28dd3c65619a08b23ef4de617719321d18db1aeddf524e21563`), and the actual normalized balanced finite-cylinder complementary transfer section estimate in TRACE1290, averaged criterion subsection §1. The conclusion excludes a concrete high-rank structure of actual near-peripheral modes, not an arbitrary balanced two-copy eigenvector.

## 1. Statement

Fix $0<\alpha\le1/2$ and $0<c_*\le1$. In balanced two-positive/two-negative degree two, consider any complementary finite-cylinder eigenvector of the actual approximating transfer block with eigenvalue $z_N$ having $\delta_N=1-|z_N|^2\le C N^{-c_*}$. Use the actual unitary future-gauge undoing of TRACE1290 to denote its physical matrix-valued section by $X_N(\theta)\in\operatorname{End}(E_\theta^{\otimes2})$. Normalize $\int\|X_N(\theta)\|_{2,N^2}^2\,d\theta=1$, where $d\theta$ is Haar measure and $\|X\|_{2,N^2}=\|X\|_{\rm HS}/N$. Take the finite-cylinder cutoff depth $v=\lceil C_A\log N\rceil$ with constant large enough for any designated fixed power error $N^{-A}$. The finite-cylinder section estimates are precisely the ones established there; no uniform pointwise covariance of $X_N$ is assumed.

Let $F$ denote the full swap on $E_\theta^{\otimes2}$, and $\Pi$ the orthogonal projection, for this normalized Hilbert--Schmidt inner product, onto $\operatorname{span}\{I,F\}$. This invariant two-dimensional subspace does not depend on a tensor splitting of $E_\theta$. For any true tensor chart $J:\mathbb C^a\otimes\mathbb C^b\to E_\theta$, $a,b>1$, $ab=N$, let $F_A(J)$ swap only the a-dimensional factors of the two copies. Set
\[
        G_J=\frac{(I-\Pi)F_A(J)}{\|(I-\Pi)F_A(J)\|_{2,N^2}} .                \tag{1}
\]
Here $I-\Pi$ is the identity minus the projection on matrix space, not multiplication by a one-body matrix. The denominator is nonzero and uniformly bounded below, as shown below.

There is an absolute $\kappa>0$ such that the following holds uniformly in $X_N$, with the actual near-peripheral bounds above. Define $\mathcal G_N$ to consist of all twists $\theta$ with $\|X_N(\theta)\|_{2,N^2}>0$ at which, for some arbitrary tensor chart $J$ and phase $u$ with $|u|=1$, with $g=\min(a,b)\ge N^\alpha$, one has
\[
 \left\|\frac{X_N(\theta)}{\|X_N(\theta)\|_{2,N^2}}-uG_J\right\|_{2,N^2}
               \le\kappa\sqrt{g/N}.                                      \tag{2}
\]
The chart and even the factor dimensions may vary with the twist, without continuity or a priori choice. Then for each designated fixed $A>0$ (taking the cylinder depth constant large enough),
\[
 \int_{\mathcal G_N}\|X_N(\theta)\|_{2,N^2}^2\,d\theta
       \le C_A N^{1-\alpha}\bigl((\log N)^2\delta_N+N^{-A}\bigr).           \tag{3}
\]
In particular whenever $c_*>1-\alpha$, this set has vanishing Haar measure. More explicitly, its measure is at most
\[
 C_A\bigl(N^{1-\alpha}((\log N)^2\delta_N+N^{-A})
                   +\log N\sqrt{\delta_N}+N^{-A}\bigr).                    \tag{4}
\]
Thus in the Heisenberg-relevant range $\delta_N=O(N^{-1})$, every complementary actual transfer mode has vanishing mass in these shrinking neighborhoods of *every* polynomially large-factor partial-swap family: the section's squared-norm mass is $O(N^{-\alpha}\log^2N)$ and the Haar measure is $O(N^{-\alpha}\log^2N+N^{-1/2}\log N)$. This is a genuine obstruction to one proposed class of high-rank near-peripheral modes. It does not exclude other high-rank structures.

## 2. Exact invariant subtraction and quantitative local obstruction

Write $\langle Y,Z\rangle=N^{-2}\operatorname{Tr}(Y^* Z)$ for the normalized matrix-space inner product. The full swap has $\langle I,F\rangle=1/N$ and both $I,F$ have norm one. The unitary partial swap has norm one and
\[
       \langle I,F_A(J)\rangle=1/a,\qquad
       \langle F,F_A(J)\rangle=1/b.                                      \tag{5}
\]
Indeed on the two copies its trace is $ab^2$ and the product with the full swap has trace $a^2b$. Hence the two-dimensional Gram matrix is $\begin{pmatrix}1&N^{-1}\\N^{-1}&1\end{pmatrix}$; directly solving gives
\[
  \Pi F_A(J)=\frac{(a^{-1}-b^{-1}N^{-1})I+(b^{-1}-a^{-1}N^{-1})F}{1-N^{-2}},
\quad
  \|(I-\Pi)F_A(J)\|_{2,N^2}^2
       =\frac{(1-a^{-2})(1-b^{-2})}{1-N^{-2}}.                             \tag{6}
\]
The latter lies between $(1-41^{-2})^2$ and $1$, since $a,b\ge41$. In particular no ill-conditioned subtraction is hidden in (1). For $\mathscr R_l(Z)=W_l^{\otimes2}Z(W_l^*)^{\otimes2}$, both $I,F$ are exactly fixed, on every twist. Thus $(\mathscr R_l-I)G_J=(\mathscr R_l-I)F_A(J)/\|(I-\Pi)F_A(J)\|_{2,N^2}$; the subtraction cannot destroy the local non-invariance.

Choose one common winding square $Q_R$ with $R=10\lceil N^{1/4}\rceil+20$. Every splitting has $g\le\sqrt N$, so this is within the radius assumptions of the amplified actual theorem, uniformly over all splittings. At every physical fibre and for every single splitting there (use its same source and target chart), that theorem asserts that a fraction at least $c_1>0$ of labels obey
\[
      \inf_{|w|=1}\|\mathscr R_l(F_A(J))-wF_A(J)\|_{2,N^2}^2\ge c_2g/N .
\]
With (6), and choosing the particular phase $w=1$, it follows that
\[
       \left(\mathbb E_{l\in Q_R}\|\mathscr R_l(G_J)-G_J\|_{2,N^2}^2\right)^{1/2}
                 \ge c_3\sqrt{g/N},\qquad c_3=\sqrt{c_1c_2}.              \tag{7}
\]
Nothing here requires that the eigenvector's phase be coherent over the base; the common multiplier $u$ in (2) cancels from this norm.

By unitary invariance of $\mathscr R_l$ in this Hilbert-space norm, $\|\mathscr R_l-I\|\le2$. Thus the triangle inequality in the label mean-square norm, using (2) and (7), gives at every twist in $\mathcal G_N$
\[
  \mathbb E_l\|\mathscr R_l(X_N)-X_N\|_{2,N^2}^2
      \ge (c_3-2\kappa)^2(g/N)\|X_N\|_{2,N^2}^2
      \ge (c_3^2/4) N^{\alpha-1}\|X_N\|_{2,N^2}^2                      \tag{8}
\]
by taking $\kappa=c_3/4$. The occurrence of a chart satisfying (2) is measurable: in a measurable fractional local trivialization the chart parameter lies in the compact $U(N)$ for each of finitely many factor dimensions and the phase circle; the continuous distance infimum is measurable. It is not necessary to choose actual measurable best-fit charts. Equation (8) holds whenever any such chart exists, with constants common to all. It also holds with unrestricted complex target phases in (2); no choice of phase modifies the amplified lower bound. No phase freedom in the physical covariance equation is being asserted.

## 3. Integrate using the actual transfer eigenvector estimate

The exact TRACE1290 averaged criterion section gives, for a normalized complementary actual physical section from the finite-cylinder eigenvector,
\[
 \|\,(\mathscr R_l-I)X_N\,\|_{L^2(d\theta;\|\cdot\|_{2,N^2})}
 \le C |z_N|^{-j}\bigl\{j\epsilon_N+\min(1,[(1+|l|)\lambda^{-j}]^{a_H})\bigr\},
\quad \epsilon_N\le\sqrt{\delta_N}+Ce^{-bv},                           \tag{9}
\]
with the fixed positive exponents $a_H,b$ and the true stable/unstable holonomy geometry. The physical gauge undoing is unitary and exactly respects the invariant permutation subspace. Replacing the default unnormalized Hilbert--Schmidt normalization by the dimension-scaled normalization used here multiplies the section by a constant and does not change the estimate for an $L^2$-unit section. In particular (9) is a global integrated estimate, not a pointwise small residual in every fibre.

Choose $j=\lceil C'_A\log N\rceil$ so the leaf-tail term is $O(N^{-A})$ after increasing the fixed constant if needed, uniformly for the full square $R=O(N^{1/4})$. Choose the cylinder cutoff depth constant so that $e^{-bv}=O(N^{-A-2})$. Since $\delta_N=O(N^{-c_*})$ with $c_*>0$, $|z_N|^{-j}=O(1)$. Squaring and averaging (9) in the single common label law gives
\[
 \int \mathbb E_l\|\mathscr R_l(X_N)-X_N\|_{2,N^2}^2\,d\theta
             \le C_A\bigl((\log N)^2\delta_N+N^{-A}\bigr).                \tag{10}
\]
Both sides are normalized exactly once in matrix space. Integrating (8) over its measurable set and comparing with (10) proves (3). There is no invocation of operator-norm control of $X_N$ or an exchange of pointwise minimizers with averaging over l.

For the measure refinement, the same actual TRACE1290 argument gives quantitative scalar flattening. In its true Markov/future gauge let $h$ be the norm of the normalized finite-cylinder section. It equals $\|X_N(\theta)\|_{2,N^2}$ under the actual coding projection almost everywhere, is nonnegative, has $\int h^2=1$, and has uniform sup and Hölder bounds for eigenvalues bounded away from zero as in that input. Its unitary covariance residual gives $\|h-h\circ\sigma\|_2\le2\epsilon_N$. The exact scalar Parry cylinder mixing bound for the uniform Hölder norm gives
\[
  1-(\textstyle\int h)^2\le C\vartheta^j+2j\epsilon_N,
  \qquad 0<\vartheta<1,
\]
by telescoping and Cauchy--Schwarz, just as in TRACE1290 §1. Taking $j=\lceil C''_A\log N\rceil$, using $\int h\le1$ and $\|h-1\|_2^2=2(1-\int h)$, gives $\|h-1\|_2^2\le C_A(\log N\sqrt{\delta_N}+N^{-A})$. In particular the set where $h<1/2$ has measure at most four times this. On its complement $h^2\ge1/4$, so the measure of $\mathcal G_N\cap\{h\ge1/2\}$ is at most four times the left side of (3). This proves (4), retains arbitrary twist-dependent charts and yields the claimed vanishing measure when $c_*>1-\alpha$.

**Boundary.** The conclusion is about actual balanced complementary finite-cylinder transfer near-peripheral modes, using their known physical section estimate, not a model channel or the arbitrary matrix operator norm. A unit partial swap is a full-rank two-copy matrix; normalization and subtraction remove precisely the ordinary Haar invariants. The result rules out its specified shrinking neighborhoods with polynomially large factors as carriers of near-Heisenberg poles. For a fixed small factor the amplified bound $g/N$ alone need not beat the $O((\log N)^2/N)$ transfer residual. Approximate partial-swap structure has not been proved for arbitrary high-rank near-peripheral sections; arbitrary unstructured modes, general balanced four-leg coercivity, and the original fixed-zero-twist Heisenberg statistic remain open.
