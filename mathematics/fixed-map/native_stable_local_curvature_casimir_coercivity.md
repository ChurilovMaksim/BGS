# Locally stable physical curvature limit, positive Casimir and nowhere measure regularity

Retain the actual stable/unstable adjoint connection and the hypotheses, variable names and choice of scaled flat mollifier of native_brownian_log_resolution_projective_curvature, frozen SHA256 ba5c830ccc0efb5f4dad7ab94355f025014fe92b3a0e63a3a08202cda6276dcf. All claims in this note are at a sufficiently large **fixed** physical $N=41^n$, with literal kick $10^{-80}$. Write $d=N^2-1$, $m=\lfloor\log_\lambda(1/\ell)\rfloor$, and let $\sigma_N>0$ be the variance *per real coordinate* there, for the chosen invariant inner product on $\mathfrak{pu}(N)$. A fixed **measurable projective chart** below can be any measurable choice of frame, for example piecewise smooth flat frames. This does not imply a limit at a specified individual base point.

**Theorem.** The log-resolution Brownian law of the smoothed true curvature holds in any such fixed physical frame, without independently sampling a frame, and stably with respect to the Haar base. Precisely, for every bounded measurable base weight $a(b)$ and bounded continuous path statistic $\Phi$, the integral of $a(b)\Phi$ of the process in that fixed frame tends to
$$
          \left(\int a(b)\,db\right)\mathbb E[\Phi(\sigma_N W)] .
                                                                    \tag{1}
$$
This includes restriction to every fixed measurable positive-area subset and yields the full *vector*, not only its radial norm. At a single scale the covariance endomorphisms converge weakly in every finite $L^p$ ($1\le p<\infty$):
$$
 \frac{(J_\ell\mathcal C)\otimes(J_\ell\mathcal C)}{2m}
                  \ \rightharpoonup\ \sigma_N^2 I_{\mathfrak g}.       \tag{2}
$$
Here $u\otimes u$ is the real quadratic endomorphism; the statement is intrinsic. If $\pi$ is any fixed unitary representation of the projective group and $D_\ell=d\pi(J_\ell\mathcal C)$, then
$$
  (2m)^{-1}D_\ell^*D_\ell
    \ \rightharpoonup\ \sigma_N^2\,\Omega_\pi,\qquad
  \Omega_\pi=\sum_{a=1}^d d\pi(e_a)^*d\pi(e_a),                     \tag{3}
$$
where $(e_a)$ is any real orthonormal Lie algebra frame. This Casimir is a positive scalar on each nontrivial irreducible component and zero precisely on the invariant space. For the genuine one-adjoint on traceless matrices, when the Lie norm is the $N^{-2}$-normalized HS superoperator norm squared, that scalar is exactly $N^2$. Thus the weak energy is strictly positive in every fixed nonzero complementary smooth direction on every open subset where it does not vanish. This goes beyond a nonzero norm of the total curvature without silently claiming norm convergence of the multiplication operators.

**Stable de-randomization.** In the compact symbolic extension $S$ of the preceding proof write the interpolated process using the actual lifted sum of the bounded equivariant drift $F$ over $[-m,m)$. There the global division is by $\sqrt{2M}$ at process times $m=\lfloor Mt\rfloor$. Applying $S$ to the initial point changes each such sum by at most $2\|F\|_\infty$, including after interpolation, because only its endpoints change. The uniform error in (5) of that source costs $O_N(M^{-1/2})$ after scaling. Thus for each bounded Lipschitz path statistic the pulled-back scalar integrand $q_M$ has $\|q_M\circ S-q_M\|_\infty\to0$. Its law without extra weights converges by the preceding FCLT. If $a$ is any bounded measurable weight on the **whole base-plus-frame extension**, invariance gives
$$
 \left|\int a\,q_M-\int \left(K^{-1}\sum_{j=0}^{K-1}a\circ S^{-j}\right)q_M\right|
   \le \|a\|_1 K\|q_M\circ S-q_M\|_\infty
$$
for each fixed positive $K$. Ergodicity makes the Cesàro weight tend in $L^1$ to its mean. Take $M\to\infty$ first and then $K\to\infty$. This proves stable independence of the limiting Brownian process from every fixed measurable initial base-plus-frame variable. Tightness permits bounded continuous statistics too: approximate on a fixed compact set in path space by a bounded Lipschitz function (uniform continuity and finite nets); the bounded tail is arbitrarily small. At a single arbitrary scale, not just $\lambda^{-m}$, the bounded error in the same bilateral formula gives the same conclusion.

Passing to the chosen physical frame multiplies the lifted process by an initial orthogonal matrix $J(x,h)$ independent of scale, comprising the symbolic gauge, initial projective frame and fixed physical frame. Approximate $J(x,h)$ in operator norm by a simple measurable orthogonal-valued function using a finite net of its compact range. For each of its fixed pieces, stable independence applied to the piece indicator times the given base weight gives the law of that fixed rotation of Brownian motion, which is exactly the same isotropic law. The error for bounded Lipschitz $\Phi$ tends to zero with the net mesh by tightness of the sup norm (split at any large fixed norm bound). This proves (1); it does **not** condition a Haar frame at a single probability-zero value. Uniform integrability of each positive moment at one time follows from the bounded-remainder and subgaussian estimates of the previous source, and is unaffected by any orthogonal chart. This proves weak covariance convergence against bounded measurable tests of all entries by truncation, and in every finite $L^p$ by uniform higher moments and dual approximation. The argument works for signed or complex scalar weights by linearity.

**Directional consequences.** For (3), take the fixed fibrewise linear image of (2) in a physical chart. The Casimir commutes with the action because changing real orthonormal frame leaves the sum unchanged. Its quadratic form is $\sum_a\|d\pi(e_a)w\|^2$, vanishing exactly on infinitesimal invariant vectors, the same as the full invariants for the connected group. Its eigenspaces are invariant, proving scalarity on irreducibles. For the one-adjoint, each orthonormal inner superoperator $e_a$ has $\operatorname{Tr}_{\operatorname{End}(E)}(e_a^*e_a)=N^2$ by the chosen normalization, and annihilates the scalar line. There are $d$ such generators and the complex traceless component has dimension $d$. Taking traces in (3) therefore gives exactly $N^2$ on that component. Integrating (3) against $a(b)W(b)W(b)^*$ with $a$ bounded and fixed $W\in L^{2+\epsilon}$ proves the exact energy limit
$$
 \frac1{2m}\int a\,\|D_\ell W\|^2\,db
        \longrightarrow \sigma_N^2\int a\,\langle W,\Omega_\pi W\rangle\,db .
                                                                    \tag{4}
$$
In particular this holds on every fixed positive-measure region. No claim for unrestricted scale-dependent tests, or uniform multiplication-operator coercivity from weak convergence, is used.

There is also a **local distributional statement**. In any open patch take a fixed smooth real covector field $v(b)$ on the Lie bundle. On any smaller nonempty open region containing a point where $v\ne0$, the scalar distribution $\langle v,\mathcal C\rangle$ cannot be a locally finite measure throughout that region. In fact (1) at one time, its uniform integrability, and simple approximation of $v$ give on any compact positive-area test patch there
$$
 \frac{\int a(b)|\langle v(b),J_\ell\mathcal C(b)\rangle|\,db}{\sqrt{2m}}
       \longrightarrow \sigma_N\sqrt{2/\pi}\int a(b)\|v(b)\|\,db
                                                                    \tag{5}
$$
for fixed nonnegative bounded $a$ supported compactly inside the smooth chart. Choose such a test compactly inside a hypothetical measure neighborhood where $v\ne0$. Smoothly extend a cut-off $v$ locally past that compact patch without changing it in a neighborhood. If the contracted distribution had finite variation on this neighborhood then its mollification would have a locally uniformly bounded $L^1$ norm on the patch. Yet
$$
   J_\ell\langle v,\mathcal C\rangle
         -\langle v,J_\ell\mathcal C\rangle=O_{N,v}(1)
$$
uniformly on the patch: $\mathcal C$ is a sum of first flat derivatives of bounded fields and a bounded bracket. Integrating each derivative by parts costs either the bounded derivative of $v$ times a kernel of $L^1$ norm one, or the kernel derivative of $L^1$ norm $O(\ell^{-1})$ times the difference of $v$ at two points $O(\ell)$ apart. Compact support avoids remote boundary contributions. This contradicts (5). The same proof for $d\pi(\mathcal C)W$ for a fixed smooth complementary section $W$ and a local smooth fibrewise test gives nowhere-local measure regularity of its vector-valued curvature on the set where $\Omega_\pi W\ne0$: choose one covector at any such point whose contraction does not vanish as a functional of the Lie algebra, and extend locally. The difference between smoothing curvature before and after the smooth-connection bracket is $o_N(1)$ as previously.

**Literature and scope.** Scalar expanding-base precedents for square-root logarithmic Gaussian fluctuations must not be confused with novel claims here. A. de Lima and D. Smania, “Central limit theorem for generalized Weierstrass functions,” Stochastics and Dynamics 19 (2019), [primary paper, arXiv:1508.02033v4](https://arxiv.org/abs/1508.02033), [journal DOI](https://doi.org/10.1142/S0219493719500023): Theorem 1.6 proves a normalized Newton-quotient CLT for a scalar twisted cohomological equation over an expanding circle map, Corollary 1.7 and Theorem 1.8 give related roughness and iterated-logarithm assertions. Those precedents neither give this bilateral nonabelian distributional curvature nor its physical Casimir. The ergodic asymptotic-invariance argument is the usual Eagleson principle for stable limit laws; a direct proof is supplied, so no additional limit theorem is used. Pointwise independence between distinct base points is not asserted. In particular no asymptotic coercivity estimate uniform in $N$ on moving high-rank modes follows from this fixed-level result.

