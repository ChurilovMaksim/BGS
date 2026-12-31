# Fixed-winding native quantum holonomies are projectively multiplicative to an error strictly below the Heisenberg square-root threshold

**Actual physical statement.** In the scalar-free ordinary-deck convention of `native_exact_all_clock_deformed_weyl_holonomy_and_frame_growth.md` (SHA ff4dcfdc7c8655ab6e7a71b1dc0fd1002903470a00ade957a8b2c767537bc73a), keep the literal fixed kick and odd dimensions. Write $H_N(z)$ for those exact homoclinic unitaries, $B=L$ for their exact routing matrix, and $G_N(z)$ for the ordinary deck Weyls. For every fixed finite set of labels (uniformly on any fixed integer box), one has
\[
 \boxed{\ \|H_N(z)H_N(w)-e(-\det(z,w)/(2N))H_N(z+w)\|_{op}
       \le C_{z,w}(1+\log N)^2 N^{-b_*},\quad
 b_*={\log\lambda\over 2\log\Lambda-\log\lambda}>.99.\ }            \tag{1}
\]
Here $\Lambda=\lambda e^{C\tau}$ is the actual homogeneous Weyl commutator propagation constant of the earlier TRACE1290 §6, with its explicit finite-symbol $C\le10^6$ (enlarging this constant by an absolute fixed factor where necessary has no effect on the strict $.99$ margin). The same proof gives all bounded relative-base stable and unstable holonomies a comparison error $C(1+\log N)^2N^{-b}$ with $b=\log\lambda/\log\Lambda>.99$. Thus the exact adjoint holonomies $R_z=\operatorname{Ad}H_N(z)$ are multiplicative up to $\varepsilon_N=O((1+\log N)^2N^{-b_*})=o(N^{-1/2})$ on any fixed label list, and so are every fixed tensor product with any independent prescribed signs. This improves the previously available fixed-label principal-symbol/Egorov comparison rate for this specific **algebraic relation**; it does not assert an equally good principal symbol approximation to the nonsmooth conjugacy itself. The square error times a Heisenberg number of clocks tends to zero. The actual all-clock covariance is unchanged. No general two-copy broad escape, signed $J_2$ or Sine2 follows by this statement alone.

## 1. Exact log-derivative estimates uniformly over real translated centers

Use $U(x)=K(Lx)M$, $K(v)=\exp(iN\tau A(v))$, and $A(v)=\sum_k g_k e(k\cdot v/N)W_N(k)$ with the coordinate signs as in the source (the linear coordinate transform in $k\cdot v$ has fixed bounded norm and is immaterial to derivative estimates). This is the exact scalar-free translated kick; $U(0)=U_N$. All real $x,v$ are allowed. The earlier homogeneous commutator seminorm $\mathfrak d(C)=p_1\|[W_{e_1},C]\|+p_2\|[W_{e_2},C]\|$ satisfies $\mathfrak d(\operatorname{Ad}U(x)^{\pm1}C)\le\Lambda\mathfrak d(C)$, for an arbitrary translated center $x$. Indeed the bare axis propagation is exactly $\lambda$ and the translated finite Fourier coefficients have the same absolute magnitudes, so the exact inhomogeneous commutator/Gronwall proof (TRACE1290 §6 (13)–(16), the later all-base extension) has the identical constant. Likewise each fractional-time kick and its inverse preserve the seminorm with factor $e^{C|t|}$. In particular no symbol estimate on a growing-time propagator is used.

For $F_a(v)=N\partial_a A(v)$, direct Fourier differentiation gives, uniformly real $v$ and arbitrary matrix $C$,
\[
 \|F_a\|\le C_0|a|,\quad \mathfrak d(F_a)\le C_0 |a|/N,\quad
 \|[F_a,C]\|\le C_0|a|\mathfrak d(C),\quad
 \|\partial_b F_a\|\le C_0|a||b|/N.                                 \tag{2}
\]
For the second assertion use the exact finite Weyl commutator with an elementary axis, whose phase difference costs $O(|k|/N)$ on the fixed support. For the third, telescope a fixed label as integer powers of the two axes and use the finite Fourier sum. There is no assumption on $C$ beyond being a matrix.

Let $K_t(v)=\exp(iN t A(v))$, and let $D_a^K(v,t)=K_t(v)^*\partial_a K_t(v)$. Exact Duhamel gives
\[
 D_a^K(v,t)=i\int_0^t K_s(v)^*F_a(v)K_s(v)\,ds.                     \tag{3}
\]
In particular for $|t|\le\tau$, its norm, commutator seminorm, and commutator with any $C$ are bounded respectively by $C|a|$, $C|a|/N$, and $C|a|\mathfrak d(C)$, by (2) and the true homogeneous kick bounds. Constants may absorb the fixed $\tau$. Its base derivative obeys $\|\partial_b D_a^K(v,t)\|\le C|a||b|/N$. To check this last estimate without a crude noncommuting exponential derivative, differentiate the integrand in (3) exactly:
\[
 \partial_b(K_s^* F_a K_s)=K_s^*(\partial_bF_a)K_s+
          [K_s^*F_aK_s,D_b^K(v,s)].                                  \tag{4}
\]
The first term has the last bound in (2). For the second, the conjugated finite Fourier test has commutator estimate $C|a|\mathfrak d(C)$ by homogeneous seminorm propagation, and $D_b^K$ has $\mathfrak d(D_b^K)\le C|b|/N$ by (3). Integrate (4). Thus with $D_a(x)=U(x)^*\partial_a U(x)$ the same four bounds hold (with fixed $L,M$ factors):
\[
 \|D_a\|\le C|a|,\quad \mathfrak d(D_a)\le C|a|/N,\quad
 \|[D_a,C]\|\le C|a|\mathfrak d(C),\quad
 \|\partial_bD_a\|\le C|a||b|/N.                                    \tag{5}
\]
The same is true for the reversed local cocycle $\widehat U(x)=U(L^{-1}x)^*$ over $L^{-1}$: its log derivative is a conjugate of $-D_{L^{-1}a}(L^{-1}x)$, with the same uniform seminorm and commutator estimates. Differentiating that conjugation adds another commutator between two log derivatives, controlled by (5); the base derivative retains the last bound. Both forward and reversed arbitrary-center products propagate $\mathfrak d$ by at most $\Lambda$ per date.

## 2. Bounded relative-base flatness to nearly inverse dimension

Write $P_p(x)=U(L^{p-1}x)\cdots U(x)$, $P_0=I$, and its exact left logarithmic derivative
\[
 \Omega_p(x;a)=P_p(x)^*\partial_aP_p(x)
       =\sum_{j=0}^{p-1}P_j(x)^* D_{L^ja}(L^jx)P_j(x).               \tag{6}
\]
For $a\in E^s$ and any real $b$, differentiate one term with respect to the base along $b$. With $J_j=\partial_b P_j P_j^*$, the expression is exactly
\[
 P_j^*\{\partial_{L^j b} D_{L^j a}(L^j x)+[D_{L^j a}(L^jx),J_j]\}P_j .                              \tag{7}
\]
The first term has norm $\le C |a||b|/N$, since $|L^j a|\le C\lambda^{-j}|a|$ and $|L^j b|\le C\lambda^j |b|$. The right logarithmic derivative $J_j$ is a sum, $0\le k<j$, of $U(L^k x)D_{L^k b}(L^k x)U(L^k x)^*$ conjugated by the actual later products of length $j-1-k$. From (5) and homogeneous seminorm propagation its kth contribution has seminorm at most $C |b|\lambda^k \Lambda^{j-k}/N$. Using the exact third bound of (5) for its commutator with $D_{L^j a}$ gives
\[
 \|\partial_b\Omega_p(x;a)\|\le {C|a||b|\over N}
          \sum_{j<p}\big(1+\sum_{k<j}(\Lambda/\lambda)^{j-k}\big)
 \le C|a||b| (1+p)^2N^{-1}(\Lambda/\lambda)^p .                     \tag{8}
\]
This is uniform in arbitrary real base $x$ and does not lose a growing norm from multiplying relative factors. The exact same argument over the reversed cocycle treats $a\in E^u$.

For a stable displacement $a$, define the finite relative transport $S_p(x+a,x)=P_p(x)^*P_p(x+a)$ as in the prior all-periodic-center source. Along $t\mapsto x+ta$ it solves the exact right-generator ODE
\[
 \partial_t S_p(x+ta,x)=S_p(x+ta,x)\Omega_p(x+ta;a),\qquad S_p(x,x)=I .                              \tag{9}
\]
Compare the same ODE at another base $y$ with displacement $a$. By unitarity, the norm difference at $t=1$ is at most the integral of the generator differences. The mean-value bound (8) therefore gives $C|a||x-y|(1+p)^2N^{-1}(\Lambda/\lambda)^p$. The original exact norm tails of the stable transports in the scalar-free gauge are $C|a|\lambda^{-p}$, uniformly in the base, by the Lipschitz bound on $U(x)$ and the contracting relative displacement. The same holds for unstable transports $T_p$ over the reversed cocycle. Choosing $p=\lfloor \log N/\log\Lambda\rfloor$ yields
\[
 \|S_N(x+a,x)-S_N(y+a,y)\|\le C|a|(1+|x-y|)(1+\log N)^2 N^{-b},
 \quad b=\log\lambda/\log\Lambda,                                  \tag{10}
\]
with the analogous $T_N$ estimate on the unstable line. This estimate is nontrivial for bounded or sufficiently slowly growing $|x-y|$ and fixed $a$; no uniform convergence for arbitrary growing bases is asserted by (10).

## 3. Exact factor commutators and fixed-label multiplication

For fixed stable $s$ and unstable $u$, the centered finite transports $S_p(s,0)$ and $T_p(u,0)$ are products of relative factors of the form
\[
 E_j=\operatorname{Ad}(U_0^{-j})(U_0^*U(L^j s)),\qquad
 F_k=\operatorname{Ad}(U_0^{k})(U_0 U(L^{-k-1}u)^*) .                 \tag{11}
\]
(The product order follows by incrementing $P_p$ and the reversed propagator; if one's definition of the unstable product starts at $k=1$ the harmless shift changes only constants.) For a genuine relative factor $A=U(x)^*U(x+a)$, integrating its logarithmic derivative in (5) along $t a$ shows $\|[A,C]\|\le C_0|a|\mathfrak d(C)$ for any $C$, by the unitary variation-of-constants equation for that commutator. Apply to fixed axis tests to get $\mathfrak d(A)\le C_0|a|/N$. The reverse relative factor $U(x+a)U(x)^*$ and the adjoints have the same two estimates by the reversed local cocycle (or integrate the corresponding right logarithmic derivative). Hence (11), transport of the seminorm, and conjugation by the common clock give
\[
 \|[E_j,F_k]\|\le C |s||u| N^{-1}(\Lambda/\lambda)^{j+k}.             \tag{12}
\]
Explicitly undo the clock $-j$ of $E_j$ from both matrices. The $F_k$ relative factor then has been conjugated through $j+k$ bare physical dates, so its seminorm is at most $C |u|\lambda^{-k}\Lambda^{j+k}/N$; the relative commutator bound for the other factor contributes $C|s|\lambda^{-j}$. Exact unitary product telescoping in (11) gives $\|[S_p(s,0),T_p(u,0)]\|\le C|s||u|p^2N^{-1}(\Lambda/\lambda)^{2p}$. The geometric norm tails add $C(|s|+|u|)\lambda^{-p}$. Choosing $p=\lfloor\log N/(2\log\Lambda-\log\lambda)\rfloor$ proves
\[
 \|[S_N(s,0),T_N(u,0)]\|\le C_{s,u}(1+\log N)^2 N^{-b_*}.           \tag{13}
\]
For any fixed ordinary integer Weyl $G_z$, the same argument with its elementary seminorm $\mathfrak d(G_z)\le C_z/N$ and one sum over (11), or the already proved TRACE1290 exact homogeneous fixed-anchor commutator estimate, gives $\|[S_N(s,0),G_z]\|+\|[T_N(u,0),G_z]\|\le C_{s,u,z}(1+\log N)N^{-b}$ after cutoff $p=\lfloor\log N/\log\Lambda\rfloor$. Adjoints have identical commutator bounds.

Same-leaf composition is exact for relative transports. In particular $S_N(s+t,0)=S_N(t,0)S_N(s+t,t)$ for stable $s,t$; (10) replaces the second factor by $S_N(s,0)$ at the stated $N^{-b}$ logarithmic error. Swapping the roles of the labels gives the desired order, so $S_N(s,0) S_N(t,0)=S_N(s+t,0)+O_{s,t}((1+\log N)^2N^{-b})$. The identical statement applies to the unstable transports $T_N$ on their line. For $z=s_z-u_z$, $H_N(z)=S_N(s_z,0)G_N(z)T_N(u_z,0)^*$ is the exact previous family. Use (13) and the fixed ordinary-deck commutator estimates to reorder the six factors of $H_N(z)H_N(w)$ to the order $S(s_z)S(s_w)G_zG_w T(u_z)^*T(u_w)^*$, with total error $C_{z,w}(1+\log N)^2N^{-b_*}$. Then use the just proved same-leaf products and the exact ordinary-deck scalar $G_zG_w=e(-\det(z,w)/(2N))G_{z+w}$ in this convention. The result is (1). Every comparison is a product of finitely many unitary factors, so no additional norm-growth loss occurs. By testing pairs $z,-z$ we also have $H_{-z}=H_z^*+O_z((1+\log N)^2N^{-b_*})$, consistently with the exact scalar $G_zG_{-z}=I$. Uniformity on arbitrary fixed finite lists follows by taking the maximum of these constants.

## 4. Consequence for exact clocked mixed-sign observations

On the two adjoint tapes let $D_z=R_z\otimes R_z^{-1}$, or any fixed signed tensor of this type. Since the preceding scalar disappears under $\operatorname{Ad}$, (1) gives $D_{z+w}=D_zD_w+O_{z,w}(\varepsilon_N)$ and $[D_z,D_w]=O_{z,w}(\varepsilon_N)$, also for the inverse-signed factors by reversing product order (the same commutator estimate controls that reversal). For the exact common tape evolution $Q=(\operatorname{Ad}U_0)^{\otimes2}$, $QD_zQ^*=D_{Lz}$ without error. Thus for the fixed axes and the fixed integral matrix $L$, one-step clock transport is a multiplicative hyperbolic relation to **error $o(N^{-1/2})$ in operator norm**. This may be used in a noncommutative log/first-exit argument, unlike a weaker unspecified power symbol approximation whose squared error need not be summable over $m\asymp N$. A proof of such an argument must still justify logarithms on broad projected states, their noncommutative support transport, and how the resulting constraints exclude all two-copy complement. The present theorem does not assume any of these missing steps. Finite tests/Lean kernels below certify only the displayed finite algebraic identities and optimization inequalities, not the native asymptotic or the entire BGS conjecture.

**Dependencies.** Exact scalar-free H and its covariance, relative stable/unstable product tails, and ordinary deck conventions: previous deformed-Weyl proof SHA ff4dcfdc7c8655ab6e7a71b1dc0fd1002903470a00ade957a8b2c767537bc73a and periodic-center scattering source SHA1f0ac9b837d08a5a45713e1931ab80d7fb8454b1759ac8eb94052f25a104ed09. Exact homogeneous axis commutator propagation and all-base translated-relative Duhamel: TRACE1290 §6 (13)–(19), actual all-base extension, and `native_holonomy_subcritical_multiplicativity_and_critical_curvature.md` for the preceding contracting-factor commutator bound, rederived at (12). The new step is the mixed derivative (8) of the entire finite log derivative, not an Egorov estimate for a growing-time translated propagator; this gives (10) and the near-inverse-dimension multiplication rate. Classical smoothness of the structural conjugacy is not invoked.
