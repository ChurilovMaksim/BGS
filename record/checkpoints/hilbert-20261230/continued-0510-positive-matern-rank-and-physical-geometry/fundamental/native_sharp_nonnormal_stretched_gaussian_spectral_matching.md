# A sharp nonnormal tail law for complex spectral matching and native factorial transport

**Result for the actual model.** Retain $U=U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, on the native tower, $S(h)=e^{ihA_N/N}U$, $T=\lfloor\kappa\log N\rfloor$ with sufficiently small fixed $\kappa>0$, and the periodic complex unfolding $\lambda=\exp(2\pi i\zeta/N)$. Write $d_j$ for the horizontal-periodic Euclidean distance of the matched full complex log-positions from the unchanged, real unfolded eigenangles. For real $s,t$ with $|s|+|t|\le C_0\sqrt T$, put $h=s+it$ and $b_s=|s|/\sqrt T,\ b_t=|t|/\sqrt T$. There is **one matching** and nonnegative label variables $X_j,Y_j$ for which
$$
 d_j\le b_s X_j+b_t Y_j,\qquad
 \frac1N\sum_j e^{c X_j^2}+\frac1N\sum_j e^{cY_j^{\,2/3}}\le C.       \tag{1}
$$
In addition, for $t\ne0$, the vertical heights by themselves have the stronger Gaussian bound
$$
          \frac1N\sum_j\exp\!\left(c\,|\Im\zeta_j/b_t|^2\right)\le C . \tag{2}
$$
At $t=0$ the heights are zero; a zero step in (1) may use zero variables. Constants are uniform for the indicated real and complex strengths. Heights use minus the log-radius times $N/(2\pi)$. No empirical independence of these label variables, selected analytic labels for a nonreal family, or Gaussian *limiting distribution* is asserted.

The real part of (1) is the existing physical Gaussian real-parameter comparison TRACE416. The novelty is the all-orders **matched two-dimensional** comparison after complexification, the sharp $2/3$ nonnormal tail under the operator input below, and its consequences. It does not replace the stronger Gaussian tail on the real axis. The exponent cannot in general be increased even at one fixed imaginary $h=-i$, for genuine matrix families $S(h)$ with uniformly bounded centered Hermitian generators and the **same Gaussian operator Birkhoff input**. This sharp example is not the literal cat family. The radial bound (2) also follows the classical one-shore log-majorization mechanism already used in complex-pressure work; it is not the new angular matching.

## Dimension-free triangular estimate from a sign identity

Use the normalized Schatten norm $\|X\|_p=(\operatorname{Tr}|X|^p/N)^{1/p}$ and unadorned operator norm. On any ordered Schur coordinates define $\mathcal S(X)_{ij}=\operatorname{sgn}(j-i)X_{ij}$, with zero diagonal; $\mathcal D$ is the diagonal projection. Directly, for all complex matrices,
$$
 \mathcal S(X)\mathcal S(Y)+XY=
 \mathcal S(\mathcal S(X)Y+X\mathcal S(Y))+\mathcal D(X)\mathcal D(Y).
                                                                    \tag{3}
$$
Indeed, for the entry path $i,k,j$ put $a=\operatorname{sgn}(k-i), b=\operatorname{sgn}(j-k),c=\operatorname{sgn}(j-i)$. Then $ab+1=c(a+b)$ except when $i=k=j$, where the extra one is exactly the displayed diagonal product. In particular (3) includes the case $i=j\ne k$ with opposite signs.

For a fixed matrix size take $\gamma_p=\|\mathcal S\|_{S_p\to S_p}$. We have $\gamma_2\le1$ by entry squares. Apply (3) to $X^*,X$, use $\mathcal S(X^*)=-\mathcal S(X)^*$, Schatten Hölder, and contraction of diagonal projection (average conjugations by diagonal signs). The result is
$$
 \|\mathcal S(X)\|_{2p}^2\le
  2\|X\|_{2p}^2+2\gamma_p\|X\|_{2p}\|\mathcal S(X)\|_{2p}.
$$
Thus $\gamma_{2p}\le\gamma_p+\sqrt{\gamma_p^2+2}$. For sizes at least two $\gamma_p\ge1$ by a matrix unit, so $\gamma_{2p}\le2\gamma_p+1$ and $\gamma_p\le p-1$ on all dyadic $p\ge2$ (the one-dimensional case is zero). The half-diagonal upper triangular map $\mathcal P=(I+\mathcal S)/2$ consequently has norm $\le p$ on these Schatten classes. This elementary bound suffices; no optimal triangular multiplier constant or noncommutative interpolation theorem is needed.

## A single matching for all Schatten estimates

Let $U_0$ be any unitary and $W$ any possibly defective matrix with $\|W-U_0\|\le1/2$. In a unitary Schur basis write $W$ as an upper triangle $J$. Let $D$ be its diagonal unitary of eigenvalue phases, and $V$ that same unitary in the original basis. The upper triangular $D^*J$ has positive diagonal and is the unique upper Cholesky factor of $J^*J$, **not** of $JJ^*$. Interpolate by the upper Cholesky factors
$$
 R_\theta^*R_\theta=I+\theta(J^*J-I),\qquad 0\le\theta\le1.
$$
They are differentiable by the finite positive-definite Cholesky recursion, and $\|R_\theta\|,\|R_\theta^{-1}\|\le2$. Differentiation gives
$$
 R'_\theta R_\theta^{-1}+
 (R'_\theta R_\theta^{-1})^*
       =R_\theta^{-*}(J^*J-I)R_\theta^{-1}.
$$
The first summand is upper triangular with real diagonal. It therefore equals $\mathcal P$ of the right side. Integration, (3), and $\|W^*W-I\|_p\le(\|W\|+1)\|W-U_0\|_p$ give for every dyadic $p\ge2$
$$
             \|W-V\|_p=\|R_1-I\|_p\le C p\|W-U_0\|_p .                \tag{4}
$$
There is **one** choice of $V$ for all $p$; the argument does not choose a new Schur basis at each order.

To match its angular coordinates to $U_0$, take a Hermitian principal argument $G$ of $VU_0^*$ (either value at $-1$) and follow the real unitary path $e^{i\theta G}U_0$. Piecewise real-analytic lifted eigenangles and normalized eigenvectors along the finite parameter path exist by the spectral-cut Hermitian logarithm and real one-parameter Hermitian diagonalization. Fix their continuation and an arbitrary identification of repeated endpoint phases once and for all, independently of $p$. Each angle moves with derivative a diagonal expectation of $G$. Convex Jensen first in each spectral measure and then over $\theta$ gives the normalized $\ell^p$ bound $\|G\|_p$ for the lifted angular displacements. Since $|x|\le(\pi/2)|e^{ix}-1|$ on $[-\pi,\pi]$, $\|G\|_p\le(\pi/2)\|V-U_0\|_p$. Shortest circle distances can only decrease this. The corresponding complex log radii have $\ell^p$ norm at most $2\|W-V\|_p$ by contraction of the Schur-diagonal projection and $|\lambda|\ge1/2$. In unfolded coordinates we get for **the same matching** and all dyadic $p\ge2$
$$
                       \|d\|_{\ell^p_N}\le C p\,N\|W-U_0\|_p .        \tag{5}
$$
Here and below $\ell^p_N$ uses the probability normalization. Neither a normal eigenbasis of $W$ nor normal-to-nonnormal Hoffman--Wielandt is used.

There is no triangular loss for the radii alone:
$$
        \|(\log|\lambda_j(W)|)_j\|_{\ell^p_N}
                         \le C\|W-U_0\|_p,\qquad p\ge1.                \tag{6}
$$
Indeed exterior power norms give $\prod_{j\le k}|\lambda_j|^\downarrow\le\prod_{j\le k}\sigma_j^\downarrow$ for the singular values $\sigma_j$, with equality at $k=N$ by the determinant. Thus log-moduli are majorized by log-singular-values; convexity of $|x|^p$ bounds their sum. Each $|\log\sigma|\le2|\sigma-1|$. If $E=W-U_0$, on a codimension $k-1$ right-singular subspace we have $\|Ex\|\le\sigma_k(E)\|x\|$, and hence $(1-\sigma_k(E))\|x\|\le\|Wx\|\le(1+\sigma_k(E))\|x\|$. Min-max applied at both ends shows the positive and negative ordered deviations of the singular values from one are each bounded entrywise by $(\sigma_k(E))_k$. Their combined normalized $p$-norm is thus at most $2^{1/p}\|E\|_p$. This proves (6).

## Insert the real dynamical pressure and separate the two displacements

Start at the real unitary $U_0=S(s)$, and make the remaining imaginary step $S(s+it)=e^{-tA_N/N}U_0$. Use the actual averaging time $T$ in the native norm-form source, with $A_T=T^{-1}\sum_{l<T}U_0^l A_N U_0^{-l}$. TRACE416, equation (4), gives for some absolute-on-the-physical-neighborhood $a,C>0$
$$
 \operatorname{tr}_N e^{vT A_T}\le C e^{C v^2 T}\quad (|v|\le a),
 \qquad \|A_T\|\le M .
$$
The real strengths here differ from the literal coupling by $s/N^2$ and are inside its fixed parameter neighborhood. The sign of time in the average does not matter to its spectrum by conjugation and reversal. The formula is an **operator trace** bound, not only an eigenvector-diagonal variance. On the empirical eigenvalue law of $\sqrt T A_T$, Chernoff with exponent proportional to the desired deviation up to $M\sqrt T$ yields a sub-Gaussian tail; beyond that bound it is zero. Consequently $\|A_T\|_p\le C\sqrt{p/T}$ for every $p\ge2$, with a uniform constant, not just for finitely many preselected moments.

The exact similarity from the complex RMS comparison conjugates $S(s+it)$ to a matrix $W$ of the form $(I-(t/N)A_T+\mathcal E)U_0$, with $\|\mathcal E\|\le C t^2 T N^{-2}\exp(C|t|T/N)$ and $\|W-U_0\|\le1/2$. The scalar same-origin choices are not involved in this similarity. Hence
$$
 N\|W-U_0\|_p\le C\{|t|\sqrt{p/T}+t^2T/N\}
                         \le C' b_t\sqrt p
$$
uniformly on the stated range, since $|t|T^{3/2}/N=O(T^2/N)$. Equations (5)--(6) give simultaneous $\|d^{(\rm im)}\|_p\le C b_t p^{3/2}$ and $\|\Im\zeta\|_p\le C b_t\sqrt p$, the latter with the unfolding constant. Bounds on dyadic $p$ imply all tail orders: e.g. for $u$ large choose a dyadic $p$ comparable to a sufficiently small constant times $u^{2/3}$ and apply Markov to $d^{(\rm im)}/b_t>u$. Integrating the resulting stretched-exponential tail gives (1)'s $Y$ bound; similarly gives (2). Finally join this very matching at the real midpoint to a Gaussian real physical matching of $U$ with $S(s)$ from TRACE416. Repeated eigenphases can be paired arbitrarily at this stage. Triangle inequality gives (1). When $s=0$ or $t=0$ omit the corresponding step.

## Entire planar fixed-order factorial hierarchy

Let $q\ge2$ be fixed, and $v_i$ the number of unperturbed eigenangles in the unit bins of the unfolded circle for one fixed bin offset. Put $M_\gamma=N^{-1}\sum_i v_i^q[\log(2+v_i)]^\gamma$. For $b_s,b_t\le1$ and any compactly supported Lipschitz test on the full $q$ ordered positions in the complex plane, the difference between the two factorial expectations with one common uniform horizontal origin is at most
$$
 C_{q,F}\big\{b_s(1+M_{(q-1)/2})+
                   b_t(1+M_{3(q-1)/2})\big\}.                         \tag{7}
$$
In particular boundedness of the larger moment and $|h|=o(\sqrt{\log N})$ suffice for equality of all subsequential full $q$-point limits, including vertical coordinates and coincident eigenvalues with distinct labels. No such input moment is asserted for the literal spectrum.

For details, integrate out the horizontal uniform origin to obtain a kernel depending on the $q-1$ relative horizontal offsets and all $q$ absolute vertical coordinates. The kernel is bounded, compactly supported and Lipschitz, by integrating the translated test over an anchor interval of bounded length. Periodize in the relative horizontal offsets. For large $N$ only bounded microscopic diameters can contribute; periodic repetitions of one physical label cannot cause a new nonzero factorial tuple. Charge each changed ordered tuple to its largest mover $j$. For any nonzero old or new value all its reference partners lie within horizontal distance $C_F+2d_j$ from that mover's reference point. Write $M_i^*$ for the uncentered circular interval maximal average of the reference occupancies. The number of ordered partners is at most $C[(1+d_j)M^*_{i(j)}]^{q-1}$, and the change per tuple at most $C\min(1,d_j)$. Thus the discrepancy is bounded by the particle average of $C(d_j+d_j^{q-1})(M^*_{i(j)})^{q-1}$.

This is the counting argument of TRACE416 with the explicit two different gauges retained. For $\alpha=2$ or $2/3$, $k=1$ or $q-1$, split at $x=(C\log(2+y))^{1/\alpha}$ in $x^k y^{q-1}$ to bound it by $C\{\exp(c x^\alpha)+y^{q-1}[\log(2+y)]^{k/\alpha}\}$, choosing $C$ against the exponent $c$ of (1). Use $d_j\le b_s X_j+b_tY_j$, $(a+b)^{q-1}\le C_q(a^{q-1}+b^{q-1})$, and $b_s,b_t\le1$. The circular maximal bound for $\Phi(y)=y^q[\log(2+y)]^\gamma$ is $\sum_i\Phi(M_i^*)\le C_{q,\gamma}\sum_i\Phi(v_i)$: the greedy interval covering gives $\#\{M^*>u\}\le(6/u)\sum_{v_i>u/2} v_i$ and integration of $\Phi'$ proves the bound for $q>1$. Since $v_i\le M_i^*$ the resulting particle averages give (7). Compact continuous tests follow by approximation, using the bound on masses via compact Lipschitz cutoffs and bounded reference moments. This argument concerns factorial expectations, not an unconditional number-square law.

As a consequence of a stretched $2/3$ matching envelope **alone**, the logarithmic exponent $3(q-1)/2$ cannot be reduced. Adapt the TRACE416 cloud: start on the regular grid, spread $m=\lfloor N^{1/q}\rfloor$ consecutive labels uniformly over microscopic width $w=(\log N)^u$, then compare with the same labels collapsed into distinct width-$N^{-2}$ positions. For a proposed exponent $\gamma<3(q-1)/2$ take $\gamma/(q-1)<u<3/2$. The extra reference bin moment is $O(w^{1-q}(\log N)^\gamma)=o(1)$ for nonnegative $\gamma$; smaller exponents are then covered too. Near the cloud, reference local $q$-tuple mass is $O(m(1+m/w)^{q-1}/N)=o(1)$; the untouched grid has no near-zero distinct offsets. With $b_N=C(w+1)/(\log N)^{3/2}\to0$ and $C$ sufficiently large, $N^{-1}\sum\exp[c(d_j/b_N)^{2/3}]\le C'$ since only the $m$ labels move. The target's collapsed ordered excess has normalized mass tending to one. A compact full test supported at near-zero differences with a unit horizontal origin integral and vertical cutoff detects it. These are comparison point sets, **not** a counterexample to a better factorial condition for the physical family.

## Why the nonnormal exponent is genuinely sharp in the matrix class

Here the matrices actually have the multiplicative form $e^{A_N/N}U_N$ at the **single fixed** parameter $h=-i$. Let $n=N$, $m=\lfloor\sqrt n\rfloor$, and work first on the active $m$-block. Take the Hermitian Toeplitz compression $H_{jk}=i/[\pi(j-k)]$ for $j\ne k$, diagonal zero. It has operator norm at most one, since its bi-infinite convolution is the Fourier multiplier given by a bounded sawtooth normalized by $\pi$ (equivalently directly compute the nonzero Fourier coefficients of the bounded function $(x-\pi)/\pi$ on $0<x<2\pi$, allowing a sign convention). But $\mathcal S(H)$ has all off-diagonal entries $-i/(\pi|j-k|)$. Its operator norm is at least $c\log m$ by the uniform vector and the harmonic series.

Cholesky-factor $I+uH=R(u)^*R(u)$, with positive diagonal, $u=1/n$. Uniformly for $|u|\le1/2$ the factors and their inverses have bounded operator norms. On $m$-blocks, $\|\mathcal P\|_{\infty\to\infty}\le C\log(2m)$: apply the dyadic bound with $p$ comparable to $\log(2m)$ and the elementary $m^{1/p}$ norm comparison. The differentiated Cholesky equation above now gives $\|R'(v)\|\le C\log(2m)$ uniformly for $|v|\le1/2$. Its right side is $\mathcal P(R^{-*}HR^{-1})R$; differentiating once more and using the first bound gives $\|R''(v)\|\le C[\log(2m)]^2$. Therefore, in **operator norm**,
$$
 \begin{aligned}
 R(u)&=I+u\mathcal P(H)+O(u^2\log^2(2m)),\\
 U_0&=R(u)(I+uH)^{-1/2}
      =I+\tfrac u2\mathcal S(H)+O(u^2\log^2(2m)).
 \end{aligned}
$$
The latter is the polar unitary. Its largest eigenangle magnitude is at least $c u\log m$ for large $n$, since it is normal and $\|U_0-I\|\ge c u\log m$. In contrast **every** eigenvalue of $R(u)$ is positive real. Put $A_0=(2u)^{-1}\log(R(u)R(u)^*)$, a Hermitian matrix of uniformly bounded norm because the eigenvalues of $RR^*$ equal those of $I+uH$. The left polar identity gives $e^{uA_0}U_0=R(u)$, not merely a first-order approximation. Extend $U_0$ by identity and $A_0$ by zero on the remaining $n-m$ dimensions, then subtract the real scalar mean $\mu=\operatorname{tr}_n(A_0\oplus0)$ from the generator. This multiplies every target eigenvalue by the same positive factor $e^{-u\mu}$, so all target eigenangles remain zero. For every time-average relative to the reference, or any of its real perturbed parameters, the centered generator remains the sum of an operator of norm $O(1)$ on the same $m$-block and $-\mu I$ with $|\mu|\le C m/n$. Thus for $T\asymp\log n$ its empirical $\operatorname{tr}_n\exp(aT|A_T|^2)$ is bounded for sufficiently small absolute $a$: the active fraction $m/n$ pays for $e^{aCT}$ and the spectator contribution is bounded. This is the operator sub-Gaussian input used in (1), realized by centered bounded matrices, not postulated for some abstract displacement list.

Every matching now has some horizontal unfolded displacement at least $c n u\log m\ge c'\log n$. When divided by the purported physical gauge $b_t=1/\sqrt T$ this is at least $c''(\log n)^{3/2}$. One label alone makes its empirical $\exp(a(d_j/b_t)^\alpha)$ diverge for every fixed $a>0,\ \alpha>2/3$. Thus a stronger uniform stretched exponent is false under the general Gaussian Birkhoff input, even with algebraic-multiplicity matching, a centered Hermitian generator, and fixed imaginary displacement. The construction neither models the literal kick's short trace returns nor asserts that its own exponent cannot improve. There is no contradiction with real-axis Gaussian transport or the radial estimate (2): the failure is entirely in the angular correspondence to a nonnormal comparison matrix.

**Scope and precedence.** The lower-order complex comparison already gives full common-origin moving-pole weak flatness without occupancies. TRACE416/420 and TRACE2251 cover Gaussian *real* transport, and TRACE416 is also credited for its maximal-bin charging and cloud examples. The new input here is dimension-uniform triangular control of matched **complex** eigenvalues via a true Cholesky path, its anisotropic sharp abstract barrier, and actual unbounded fixed-order factorial transfer when the stated occupancy input holds. The proof of the triangular estimate is included to avoid a dependence on identifying an optimal published constant. No unfiltered BGS local statistic is evaluated.
