# Analytically warped soft colors: full signed profile TV for actual finite-time dynamics

This companion extends the periodic tower profile theorem from exact residue groups to soft colors transported by any fixed analytic torus diffeomorphism $\Phi$, in particular the actual literal nonlinear physical map $F^t$ for any fixed integer t. A color is assigned separately at every graph visit with positive weights summing to one. The result is a full signed color-profile comparison, not independent coloring of actual primitive orbits or a long-time pin theorem.

Use the same Gaussian Weyl-Gabor frame, $N=41^n$, d,q,L as in the periodic theorem with $1/2<\delta<1$, and $M=N/d=\sqrt{NL}$ an integer. Let $s=s_N$ be any integer tending to infinity with $s=o(d)$ (e.g. $\lfloor\sqrt d\rfloor$), and $Q=s^2$. The classical Fejér kernel $K_s(u)=s^{-1}|\sum_{j=0}^{s-1}e^{2\pi iju}|^2$ is nonnegative, integral one, degree s−1, and its Fourier coefficients $1-|j|/s$ vanish for $|j|\ge s$. For $c\in(\mathbb Z/s)^2$ define
\[
 a_c(y)=s^{-2}K_s(M\Phi_1(y)-c_1/s)K_s(M\Phi_2(y)-c_2/s),\quad
 B_c=\sum_{x\in(\mathbb Z/N)^2}a_c(x/N)E_x.
\]
The a_c are nonnegative and sum exactly to one pointwise by finite character orthogonality for degrees <s. Therefore the $B_c$ are positive and sum exactly to I. **Theorem:** there exists $c_\Phi>0$ with
\[
 \max_c\|Q B_c-I\|\le e^{-c_\Phi L}
\]
for large N. Consequently every full signed profile-TV assertion of the periodic tower theorem, including fixed products with different analytic maps on different probe arrays and its macro extension, holds with Q soft colors and $e^{-c'_{\Phi} L}$ error. If a single probe uses this coloring, each visit to x is marked by $\sum_c v_c a_c(x/N)$; expansion assigns a color per visit, not permanently per fine label. One can share v across several probes even when their $\Phi$ differ; the scalar comparator uses the pooled total visit count. This does not claim simultaneous near-tightness of the product color partition $a_{c_1}^{\Phi_1}(x)a_{c_2}^{\Phi_2}(x)$ on the same visit.

## 1. Analytic nonstationary Fourier bound with no small-divisor claim

Fix a real-analytic diffeomorphism $\Phi:\mathbb T^2\to\mathbb T^2$ with integral degree matrix and its real lift equal to that linear map plus a periodic real-analytic function. On the compact real torus its derivative has uniform positive minimum singular value and finite maximum singular value; its periodic correction extends analytically to some fixed complex strip. Constants in what follows may depend on this fixed map and strip. For nonzero integer $\ell$ and $k\in\mathbb Z^2$ consider
\[
 b_k=\int_{\mathbb T^2}e^{2\pi i(M\ell\cdot\Phi(y)-k\cdot y)}dy.
\]
Let $R=M|\ell|+|k|$, normalize the real phase by R, and denote it φ. There exist fixed $0<c_1<C_1$ such that if $|k|<c_1 M|\ell|$ or $|k|>C_1 M|\ell|$, its gradient has a uniform positive lower bound on the real torus by the derivative singular-value bounds. The normalized higher derivatives and gradient are uniformly bounded on a fixed complex strip because the vector coefficients $M\ell/R,k/R$ have norm at most one. After reducing the strip by a fixed amount the analytic denominator $\nabla\phi\cdot\nabla\phi$ is bounded away from zero there: it is positive on the real torus, and uniform complex derivative bounds make its variation in a sufficiently narrow strip smaller than half that lower bound. Thus $b(y)=\nabla\phi/(\nabla\phi\cdot\nabla\phi)$ is a periodic analytic vector field uniformly bounded on that strip. On the real torus $b\cdot\nabla e^{2\pi iR\phi}=2\pi iR e^{2\pi iR\phi}$. Although φ has a linear lift term, its exponential is periodic because M,ℓ,k and the degree matrix are integer; b is periodic. Repeated integration by parts gives
\[
 b_k=(-2\pi iR)^{-j}\int e^{2\pi iR\phi}(\operatorname{div}(b\,\cdot))^j1\,dy .
\]
Use j equally spaced nested complex strips between the original positive width and half that width. Each application of $g\mapsto\operatorname{div}(bg)$ loses at most a factor $C j$ in supremum norm by the analytic Cauchy estimate on the next smaller strip; bounded b and derivatives can be absorbed in C. Hence $|b_k|\le (Cj/R)^j$ for every positive integer j; choosing $j=\lfloor cR\rfloor$ with small c proves
\[
 |b_k|\le C e^{-cR}\quad\text{outside }c_1M|\ell|\le|k|\le C_1M|\ell|.          \tag{1}
\]
No statement is made in that comparable-frequency intermediate band except the trivial $|b_k|\le1$. In particular no nonstationary assertion about a sum of multiple transported phases is used.

## 2. Discrete anti-Wick aliases and Gaussian suppression

For the frame on the exact discrete grid write $\mathcal A_N(u)=\sum_x u(x/N)E_x$. The ordinary Weyl Fourier identity follows from the same conjugation character as the periodic-color theorem: for a single Fourier character $e^{2\pi i k\cdot y}$, $\mathcal A_N(e_k)$ is one Weyl operator (with the matching symplectic index modulo N) multiplied by the ambiguity coefficient of $g_0$, up to a unit scalar from the ordinary convention. Thus its norm is bounded by $C e^{-c|k|_N^2/N}$, including all discrete aliases exactly. For any absolutely summable Fourier series u, by linearity
\[
 \|\mathcal A_N(u)\|\le C\sum_{k\in\mathbb Z^2}|\widehat u(k)|e^{-c|k|_N^2/N}.                 \tag{2}
\]
Apply this to $u=e^{2\pi iM\ell\cdot\Phi(y)}$ for $0<|\ell|_\infty<s$. Because $s=o(d)$, eventually $C_1 M|\ell|<N/4$ uniformly. On the intermediate band in (1), every frequency has actual centered representative itself, at distance at least $c_1 M$ from zero, so the Gaussian weight in (2) is at most $e^{-c' M^2/N}=e^{-c'L}$ and the number of such lattice frequencies is $O(N^2)$. In the lower band the exponential (1) gives $O(N^2 e^{-c M|\ell|})$; in the upper band summing (1) over all k gives $O(e^{-c'M|\ell|})$, even for representatives near nonzero multiples of N where the Gaussian alias factor might equal one. This handles the discrete high aliases rather than silently using a continuous symbol estimate on the sampled grid. Since $M\ge L$ and L is a positive power of N,
\[
 \|\mathcal A_N(e^{2\pi iM\ell\cdot\Phi})\|\le C N^2 e^{-c'' L}
\]
uniformly for all the needed nonzero harmonics. The Fourier expansion of $Q a_c$ in its Φ coordinates has constant one and at most $(2s-1)^2-1$ nonzero harmonics with coefficients of modulus ≤1. Summing this polynomial count proves $\|Q B_c-I\|\le e^{-c_\Phi L}$ after reducing the exponent.

## 3. Complete signed profile comparison

Use $T(v)=\sum_c v_c B_c$ for $|v_c|\le1$. Since $a_c\ge0$, $\sum a_c=1$, its exact frame diagonal multiplier has modulus at most one and T is a contraction. Near-tightness in §2 gives $\|T(v)-\bar v I\|\le e^{-c_\Phi L}$ uniformly on the whole Q-dimensional polydisk, including zero mean. The determinant-log interpolation with no inverse of T, coefficient Cauchy bounds, joint conjugate shore extension and macro physical/edge-degree recording now apply verbatim as in the periodic tower theorem. In graph language every actual outgoing fine-label visit supplies one linear combination $\sum_c v_c a_c(x/N)$; its expansion by color per visit is exact at each finite degree. The number of all profiles through physical degree BN is $\binom{\lfloor BN\rfloor+Q}{Q}\le\exp[O(Q\log N)]$ with $Q\le q=o(L/\log N)$. Thus the full signed TV relative to the actual scalar coefficient times the appropriate multinomial is exponentially small. Product probes with differing fixed analytic maps have their own matrices satisfying the same bound, and can share auxiliary v arrays as described, by fixed-factor telescoping. This establishes every stated extension.

The literal F of this project is analytic and its fixed iterate or inverse is an analytic diffeomorphism of the torus (Hamiltonian flow composed with the integral hyperbolic linear map). Hence this genuinely warps the phase-space coloring by actual dynamics without a surrogate map. It is not uniform in t growing with N: the analytic strip and derivative constants in (1) can deteriorate, and the alias restriction can fail. The color variation has period of order $1/M$ in Φ-coordinates, strictly smaller than the Planck width, so this theorem by itself does not identify a fine profile with that of a completed physical shadow orbit. The exact complementary problem remains long-time signed phase interference, including simple giant cycles.
