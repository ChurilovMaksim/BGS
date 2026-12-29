# Rotation dichotomy for local action shifts on every long window of genuine primitive periods

Let $F=HLH^{-1}$ be the original fixed nonlinear torus map, with its native Hölder structural conjugacy to the mixing hyperbolic integral automorphism $L$, and let $f$ be **one real-valued Dini-continuous function** on the torus. Thus its modulus $\omega_f$ satisfies $\int_0^1\omega_f(s)\,ds/s<\infty$; every Hölder function qualifies. For a genuine prime (least-period) geometric orbit $\gamma$ of length $d$, put $z_\gamma=e(S_d f(x_\gamma))$, where $S_d f=\sum_{j=0}^{d-1}f\circ F^j$ and $e(x)=\exp(2\pi i x)$. For an integer interval $I$ let $E(I)=\{z_\gamma:d_\gamma\in I\}$. This set counts an orbit once; the result is about its support, **not** a probability or a signed sum.

**Theorem.** Exactly one of the following holds, with the *same* alternative for every sequence of integer intervals $I_j$ with $\min I_j\to\infty$ and $|I_j|\to\infty$:

* $f=c+h\circ F-h$ for a rational constant $c=a/b$ in lowest terms, $b\ge1$, and a continuous real $h$. Then eventually $E(I_j)=\mu_b$, all $b$-th roots, exactly.
* No such rational-constant cohomology holds. Then $E(I_j)$ converges to the **entire unit circle in Hausdorff distance**. This includes irrational constants and puts no mixing or rates on the windows relative to their location.

Consequently any nonidentity local rephasing has $\liminf_j\sup_{z\in E(I_j)}|z-1|\ge\sqrt3$, and the constant is sharp, attained by $f=1/3$. In the second case the limit is 2. In the first case the radius is 0 for $b=1$, 2 for even $b$, and $2\cos(\pi/(2b))$ for odd $b\ge3$. Thus a local Dini action addition whose primitive angles merely approach the identity uniformly on *any* such long windows is already the identity on **all** primitive orbits; then $f$ is a real continuous coboundary plus an integer constant. This conclusion needs no 41-adic denominator, quantitative smallness, analyticity, or additive inequality at unobserved lengths. In particular any nontrivial orbit assignment of critical size $O(e^{-Pd})$ from 09ad8f05 cannot be realized by periodic sums of a single Dini local addition to the classical action on the unchanged map.

This is not a classification of primitive coefficients which are not sums of one local observable, nor a result about an independently changing $f_N$, or a perturbation that changes $F$ and its periodic orbits. The arithmetic smooth/analytic stabilization results (e.g. TRACE1243 and its analytic local/global successors) instead impose a denominator condition on action values which need not approach zero; neither implication should be interchanged. There is no estimate on the signed coherent trace or the fixed-pin microscopic law here.

## 1. One true isolated excursion at every long multiple

Work on the linear torus, writing $g=f\circ H$. If $H$ is Hölder then $\omega_g(s)\le\omega_f(C s^\alpha)$ for small $s$, so $g$ is Dini. For any $0<\rho<1$ and fixed $C$, the monotonicity of the modulus implies $\sum_{j\ge0}\omega_g(C\rho^j)<\infty$ by comparison to its Dini integral. Let $x$ be any $L$-periodic point of least period $d$, with finite orbit $\mathcal O$. Choose a homoclinic point $y$ to zero with $x+y\notin\mathcal O$. Concretely, decompose an integer vector into its stable and unstable eigencomponents $w=w_s+w_u$ and take $y=w_s\bmod\mathbb Z^2=-w_u\bmod\mathbb Z^2$. Both eigenlines are irrational, so this gives infinitely many distinct homoclinic points as $w$ varies; for a nonzero difference vector a zero image would put its stable projection, and then its unstable projection, on an irrational line and in the integer lattice, forcing both to vanish. For the selected $y$, $\operatorname{dist}(L^iy,0)\le C\rho^{|i|}$ for every integer $i$, using the stable lift at positive times and the unstable lift at negative times.

For each $D=kd$ form the exact periodic point
$$
 x_D=x+y_D,\qquad y_D=\sum_{j\in\mathbb Z}L^{jD}y
$$
in the compact additive torus. This sum converges absolutely in the translation-invariant metric, and $L^D y_D=y_D$ by index shift. On a consecutive centered set $J_D$ of $D$ representatives modulo $D$ with $|i|\le D/2$ one has
$$
 \operatorname{dist}(L^i y_D,L^iy)\le C'\rho^{D-|i|},\qquad
 \operatorname{dist}(L^i y_D,0)\le C''\rho^{|i|}.                                \tag{1}
$$
The two tails of the periodized series are geometric. The true least period of $x_D$ is $D$ for large $D$. Indeed let $s=\operatorname{dist}(x+y,\mathcal O)>0$. For large $D$, the set of times for which $\operatorname{dist}(L^i x_D,\mathcal O)>s/2$ contains zero and, by (1), lies in one fixed centered interval $[-K,K]$ modulo $D$. If the point had a proper period $d'\mid D$, that time set would contain the entire coset $0+d'\mathbb Z/D\mathbb Z$. No proper subgroup coset of order at least 2 fits in $[-K,K]$ once $D$ is large: its cyclic gaps are $d'\le D/2$, and the complement of the fixed short interval has a strictly longer gap. This verifies primitiveness on the physical torus before using any orbit hypothesis.

Define the real absolutely convergent excursion offset
$$
 B=\sum_{i\in\mathbb Z}\big[g(L^ix+L^iy)-g(L^ix)\big].
$$
Then the genuine sums satisfy
$$
             S_Dg(x_D)=k S_dg(x)+B+o(1)\quad(k\to\infty).                          \tag{2}
$$
Use $J_D$ in place of $0,\ldots,D-1$ on both periodic sums. For each fixed $i$, $L^iy_D\to L^iy$. The absolute difference from the base summand is bounded by $\omega_g(C''\rho^{|i|})$ from (1), independently of $D$. Set it to zero outside $J_D$ and apply dominated convergence for the counting sum. The error in (2) is absolute in the real lifts.

## 2. Finite and infinite phase groups

Let $G$ be the subgroup of the circle generated by all the primitive phases (before closure). If $G$ is infinite, then either one primitive phase has infinite order or their finite orders are unbounded: bounded orders all divide a fixed common multiple. In the infinite-order case the rotations $e(k S_d g(x))$ along **any** sufficiently long consecutive block of $k$'s form an arbitrarily fine net of the circle; a finite initial segment is already such a net by density of the irrational rotation, and translation preserves its mesh. In the finite-order case, choose an orbit of order $b$ as large as required, so $b$ consecutive rotations form a regular $b$-gon with arbitrarily small covering radius. Multiplication by $e(B)$ preserves the mesh in either case. Every long interval of periods contains a growing consecutive block of multiples $kd$ of this fixed period. Equation (2), uniformly once its lower $k$ tends to infinity, therefore gives an arbitrarily fine net of the circle made exclusively of genuine primitive phases within each $I_j$. This proves the claimed Hausdorff convergence without any joint equidistribution theorem. If $G$ is finite, some $b$ kills all primitive phases; hence all periodic sums of $b g$, including repetitions, are integers.

For clarity we prove the needed multiplicative cohomology step at Dini regularity. Whenever $\operatorname{dist}(v,L^m v)=\delta$ is small, choose a lift $\tilde v$ and an integer $w$ with $e_m=(L^m-I)\tilde v-w$ of norm $\delta$. The point $v'$ with lift $\tilde v-(L^m-I)^{-1}e_m$ is $m$-periodic, and for $0\le i\le m$,
$$
 \operatorname{dist}(L^i v,L^i v')\le C\delta(\rho^i+\rho^{m-i}).
$$
Indeed on the stable line $(L^m-I)^{-1}$ is uniformly bounded and $L^i$ contracts; on the unstable line the inverse costs $O(\rho^m)$ and the product costs $O(\rho^{m-i})$, with constants uniform in $m$. On the native two-dimensional torus the two exponents have the same modulus rule $\rho$. The periodic sum of $bg$ at $v'$ is integral, so
$$
 |e(S_m(bg)(v))-1|\le 4\pi b\sum_{i\ge0}\omega_g(2C\delta\rho^i)\longrightarrow0
 \quad(\delta\downarrow0)
$$
uniformly in $m$, by the Dini majorant. Take a dense forward orbit of the topologically mixing $L$. Set $U(L^n v_0)=e(S_n(bg)(v_0))$ there. The preceding return modulus gives uniform continuity, hence a continuous extension to the torus, with $U\circ L/U=e(bg)$. Finally the right-hand side has a real lift. The winding vector of $U$ is consequently in $\ker(L^T-I)$ in $\mathbb Z^2$, which is zero. Equivalently, compose $U$ with the universal cover, lift to a real function there, and take its integer changes on the two fundamental translations; the equation gives $(L^T-I)$ times that integer vector equals zero. Thus $U=e(u)$ for continuous real $u$ on the torus. Now $bg-u\circ L+u$ is continuous, integer-valued on the connected torus, hence one integer. Divide by $b$ and conjugate back to get the asserted rational constant plus a continuous real coboundary.

Conversely for such an $f$ every primitive phase is exactly $e(dc)$. All sufficiently large integer periods occur as genuine least periods: use the construction in §1 above the fixed point ($d=1$). Thus the regular finite subgroup is present exactly in every sufficiently long large window. Its farthest chord from 1 gives the stated sharp constants. No probability weight, typical-orbit reduction, or unproved statistical BGS assertion appears in this proof.
