# Finite Blaschke subharmonic order and quantitative crystallization from one bounded off-shell determinant detector

Let $\mathbb D$ be the unit disk, $e(x)=\exp(2\pi i x)$, and $M_r h$ the normalized circle mean of $h(re^{it})$. For every degree-$N\ge1$ finite Blaschke product $F$, let $b=F(0)$ and $\phi_b(v)=(b+v)/(1+\bar b v)$. The following lower comparison is for entire subharmonic *observables*, not only powers of the modulus:
\[
 M_r(\varphi\circ F)\ \ge\ M_{r^N}(\varphi\circ\phi_b),\qquad 0<r<1,                 \tag{1}
\]
for each real $C^2$ subharmonic function $\varphi$ on $\mathbb D$. If $\Delta\varphi>0$ throughout the disk, equality at even one radius holds precisely for $F(z)=\phi_b(\omega z^N)$, $|\omega|=1$.

## Exact counting proof and strictness

Set $G=\phi_b^{-1}\circ F$, a degree-$N$ Blaschke product with $G(0)=0$. For $w\ne0$ in $\mathbb D$ its $N$ preimages $z_i(w)$ in the disk are counted with multiplicity. Indeed $(G-w)/(1-\bar wG)$ is again a finite Blaschke product of degree $N$: the argument principle on the unit circle gives the $N$ roots; dividing out their elementary factors leaves a nonvanishing analytic function with itself and its reciprocal of boundary modulus one, hence a unimodular constant. Its modulus at zero gives $\prod_i|z_i(w)|=|w|$. Thus
\[
 {\cal N}_{G,r}(w)=\sum_i\big(\log(r/|z_i(w)|)\big)_+
 \ \ge\ (\log(r^N/|w|))_+.                                                    \tag{2}
\]
This is simply the inequality between the sum of positive parts and the positive part of the sum; it is strict if the fiber contains points both strictly inside and strictly outside the circle of radius $r$. The right side in (2) is exactly the counting function of $z\mapsto z^N$. With $V=\varphi\circ\phi_b$ the radial Green identity and ordinary holomorphic change of variables give
\[
 M_r(V\circ G)-V(0)=\frac{1}{2\pi}\int_{\mathbb D}\Delta V(w)\,{\cal N}_{G,r}(w)\,dA(w).
                                                                            \tag{3}
\]
For clarity, integrate the polar-coordinate equality for the mean Laplacian over concentric disks with weight $ds/s$ to get the radial $\log(r/|z|)$ kernel. Use $\Delta(V\circ G)=|G'|^2(\Delta V)\circ G$, then change variables on inverse charts outside the finitely many critical values; omitting those values and the origin has area cost zero. At fixed $r$ the image of the closed subdisk is compactly contained in the disk. Equation (2) applied in (3) proves (1).

Suppose $\Delta V>0$. If some $|G(r\zeta)|>r^N$, then on an open set just **inside** that circle still $|G|>r^N$. Its image is open; take a regular nonzero $w$ in it. At least one preimage is inside and their product is $>r^N$, hence another is outside. If instead $|G(r\zeta)|<r^N$, take an open set just **outside** that circle but inside the disk; the same reasoning with reversed inequalities gives a mixed fiber. In both cases the two strict inequalities persist on inverse charts on an open neighborhood of $w$, yielding a strictly positive integral defect. Equality forces $|G(r\zeta)|=r^N$ for all $\zeta$. As rational identities on the Riemann sphere,
$G(z)\overline{G(1/\bar z)}=1$ and $G(z)\overline{G(r^2/\bar z)}=r^{2N}$, since they hold on their respective circles. Dividing and conjugating gives $G(r^2z)=r^{2N}G(z)$. Its power series contains only degree $N$, as claimed. Conversely the specified maps give equality.

## Spectral extrema at every dimension and a quantitative spectral-measure defect

For arbitrary unitary eigenvalues $u_j$ (repetitions allowed), radii $q=e^{-B/(2N)}$, $r=e^{-A/(2N)}$, $A,B>0$, set
\[
 F_N(z)=\gamma_N\prod_{j=1}^N\frac{z-q\bar u_j}{1-qu_j z},\qquad
 b=F_N(0)=e^{-B/2},\qquad L_N(A,B)=M_r|F_N|^2,
\]
where the phase $\gamma_N$ fixes the stated $b$. This is precisely the unchanged bounded determinant detector in the off-shell reciprocity theorem. With $x=e^{-A}$ and $y=e^{-B}$,
\[
 L_N(A,B)\ \ge\ L_*(A,B)= y+(1-y)^2x/(1-xy)=(x+y-2xy)/(1-xy).              \tag{4}
\]
Indeed $\phi_b=b+(1-b^2)\sum_{j\ge1}(-b)^{j-1}z^j$; insert $\varphi(w)=|w|^2$ in (1). Its strictly positive Laplacian gives equality only for rotated regular $N$-gons: the zeros of $\phi_b(\omega z^N)$ lie at radius $b^{1/N}=q$ at regularly spaced angles, and conversely these zeros with the normalization at the origin determine the product.

The exact maximum is attained only when all $u_j$ coincide, up to rotation. Each squared elementary factor at radius $r$ is a translate of
$h(t)=(r^2+q^2-2rq\cos t)/(1+r^2q^2-2rq\cos t)$. Hölder bounds their product mean by $M h^N$; equality implies the translates of $h^N$ agree almost everywhere since they have identical integrals, and hence by continuity agree everywhere. Its unique maximum modulo $2\pi$ forces identical angles ($r,q\in(0,1)$). The one-point case is included. This maximum is not claimed to be one at finite $N$.

Write $G_N=\phi_b^{-1}F_N=\sum_{k\ge0}g_{N,k}z^k$ and $\mu_N=\sum |g_{N,k}|^2\delta_{k/N}$, not the ungauged physical Blaschke coefficient measure. Then $\mu_N$ is a probability of exact mean one: boundary Parseval and the winding formula $\int \bar G_N(z) zG'_N(z)\,|dz|/(2\pi)=N$ give the mass and mean. The rational function is analytic beyond the unit circle, so all series converge there. For $\delta_N=L_N-L_*$, let $m_b=(1-b)/(1+b)$ and
\[
 Q_A(u)=e^{-Au}-e^{-A}+Ae^{-A}(u-1)\ge0 .
\]
It vanishes only at $u=1$. The same positive defect (2) in (3) for $V=|\phi_b|^2$ and $V=|\cdot|^2$, together with $|\phi'_b|\ge m_b$ throughout the disk, gives
\[
 0\le \int Q_A(u)d\mu_N(u)=M_r|G_N|^2-e^{-A}\le \delta_N/m_b^2.              \tag{5}
\]
In particular the detector controls the frequency dispersion of the Möbius-normalized inner function. This simple convex tangent uses its *total winding* and does not require bounded second moments of either frequencies or local counts.

## Explicit local crystallization coupling with no dimension loss

Fix $A,B>0$ and $R<\infty$, independent of $N$. Put $h_B=B/(4\pi)$ and choose $0<\eta<\min(1/4,h_B/2)$. There is a coupling of the physical periodically unfolded spectrum at one uniform origin (reflection of all points is immaterial) and one uniformly translated integer clock such that, except with probability at most
\[
                    C_{A,B,R}\,\delta_N/\eta^2,                               \tag{6}
\]
every clock point in $[-R,R]$ has one and only one physical point, counting multiplicity, at distance $<\eta$, and every physical point in $[-R,R]$ is so matched to its clock point. Partners may lie in $[-R-\eta,R+\eta]$; the claim does not artificially force equality of counts at a boundary cut.

Here is the quantitative proof. Let $X$ be uniform in turns and on the upper half-plane set
\[
 {\cal G}_N(z)=G_N(e(X+z/N)),\qquad C_N=G_N(e(X)).
\]
$C_N$ is exactly Haar on the unit circle, not an independent extra phase: $G_N(0)=0$ implies its every positive boundary moment vanishes by the analytic mean-value theorem, and the negative moments are their conjugates. For $z$ in a fixed compact subset of the open upper half-plane, boundary Parseval gives the **exact** identity
\[
 \mathbb E_X|{\cal G}_N(z)-C_N e(z)|^2
       =\int |e(uz)-e(z)|^2\,d\mu_N(u)\le C_{A,z}\delta_N/m_b^2.               \tag{7}
\]
Indeed the integrand is bounded by $C_{A,z}Q_A(u)$ uniformly in $u\ge0$: near $u=1$ both are $O((u-1)^2)$ with a positive quadratic coefficient for $Q_A$; away from 1 the numerator is bounded by 4 and $Q_A$ stays strictly positive and grows linearly at infinity. Constants are uniform on compact sets in $z$ by the local derivative bound of $e(uz)$ in $u$. For compact $K$ enlarge slightly to a compact neighborhood in the open upper half-plane. The submean inequality for the squared modulus of the **analytic difference** on small disks centered in $K$ bounds its supremum squared by a constant times its area integral on this neighborhood. Integration of (7) gives
\[
 \mathbb E\sup_K|\phi_b({\cal G}_N(z))-\phi_b(C_N e(z))|^2\le C_{A,B,K}\delta_N,             \tag{8}
\]
using also the bounded derivative of $\phi_b$ on the disk.

All zeros of the first function are the unwrapped angles $-\theta_j N-XN+nN$ at height $h_B$, where $u_j=e(\theta_j)$. Their real parts form the reflection of a uniform rooted physical configuration; reflecting both coupled configurations restores the original orientation and keeps the clock uniform. The comparison function vanishes at the simple unit-spaced points $x_j+i h_B$ with $C_N e(x_j)=-1$. Uniformly over $C_N$ and all $j$, on a circle of radius $\eta$ about such a zero its modulus is $\ge c_B\eta$: its numerator there is $b(1-e(z-x_j-i h_B))$, the denominator is bounded by 2, and $|1-e(v)|/|v|$ has strictly positive minimum for $|v|\le1/4$. On the line $y=h_B$ outside these disks it is also $\ge c_B\eta$ by the ordinary sine bound in terms of distance to the nearest integer. Use (8) on the fixed rectangle $|\Re z|\le R+2$, $h_B/2\le\Im z\le3h_B/2$. Markov bounds the probability that the two functions differ there by $\ge c_B\eta$ as in (6). Otherwise Rouché on every disk of a clock point in $[-R-1,R+1]$ gives exactly one actual zero, and the bound on the intervening horizontal line excludes every additional physical point in the window. All circles and all possible partners lie in the stated rectangle.

Consequently, for ONE fixed $A>B>0$, along arbitrary dimensions and arbitrary finite spectra, $\delta_N\to0$ if and only if the original rooted laws converge weakly to the uniformly shifted unit clock. The forward direction is immediate from (6), e.g. for compactly supported test functions by first fixing the window and then shrinking $\eta$. For the converse use the bounded detector identity
\[
 L_N(A,B)=\mathbb E\exp[-{\textstyle\int} f(y)\,\Xi_N(dy)],
 \qquad f(y)=\log\frac{((A+B)/2)^2+4\pi^2y^2}{((A-B)/2)^2+4\pi^2y^2}.
\]
It follows from periodizing the Cauchy kernel as in the companion off-shell proof; $f$ is positive, bounded and $O((1+y^2)^{-1})$. Truncations have uniform mean tail going to zero by exact intensity one. Hence this detector is continuous along weak rooted convergence even without count uniform integrability. The regular polygons have exactly $L_*$ and exactly the same rooted clock law in every dimension.

At the other asymptotic endpoint $L_N(A,B)\to1$ if and only if the rooted laws tend to the empty process. In fact for each window $[-R,R]$, $1-L_N\ge(1-e^{-\min_{[-R,R]}f})\,\mathbb P(\Xi_N([-R,R])>0)$, and the converse follows by the same uniform tail truncation. Coincident spectra realize this limit although every finite original process has intensity one. These two endpoints make no claim for a deterministic finite sequence at intermediate detector values. Ordinary one-detector data are not an identification theorem for generic laws.

For odd $N$, the off-shell heat statistic $S_N(A,B;0)$ is an affine function of $L_N$ with slope $1/d_{B,N}-1/d_{A,N}>0$ when $A>B$. Thus the finite extremizers above are also precisely its minimizers and maximizers; for the normalized heat $S_N/N^2$ the slope has positive limit $B^{-2}-A^{-2}$. The comparison does not imply the literal native spectrum attains either extreme, fix its unheated canonical pair, distinguish Sine from all nonextreme targets, or solve BGS.

**Prior work and distinct scope.** The circle Hardy mean here is classical. Alan Gluchoff and Frederick Hartmann, [Hardy Means of a Finite Blaschke Product and Its Derivative](https://doi.org/10.1007/978-1-4614-5341-3_9), Fields Institute Communications 65 (2013), 175–186, study explicit finite Hardy means and monotonicity on a constant successive-angle path in degrees 2 and 3. Our comparison of the two extrema over *all* configurations does **not** prove their general successive-angle monotonicity conjecture. The present proof uses elementary radial Green counting; no priority for that identity, winding, Hardy means, or disk automorphisms is asserted. BGS-TRACE-1138 and 2444 already prove extremal and near-clock rigidity from unbounded smoothed quadratic or cubic boundary speed observables. Here the different input is ONE bounded interior determinant mean at a pair of finite heights (equivalently one off-shell adaptive second-moment scalar); (1) is full subharmonic order, and (6) is a dimension-independent local matching failure estimate in the deficit of that bounded observable. The upper endpoint allows intensity escape. These are mathematical endpoint classifications and a finite deterministic probe, not evidence that the actual physical map selects a clock.
