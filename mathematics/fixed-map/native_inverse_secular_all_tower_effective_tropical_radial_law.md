# The complete effective high-age radial law of the actual inverse-secular polynomial

**An all-tower result at a very different age.** Use the true coefficients \(a_{j,N}\) of \(\det(I-wU_N^*)\) at the literal \(U_N=e^{iN10^{-80}A_N}M_N\), \(N=41^n\), \(n\ge1\). Zeros below are those of \(D^-_{N,s}=\sum_{j=0}^N a_{j,N} e^{\lambda j(N-j)}w^j\), \(\lambda=2\pi^2s/N^2\), *not* unheated spectral radii. Let \(B_N\) be exactly the explicit FM-011/TRACE2276 Archimedean escape budget below, and \(A_N^*=B_N+N\log2\) (not the kick operator). Define
\[
 \epsilon_N(s)=\frac{A_N^*}{2\pi^2s}+\frac{1}{4N^2},\qquad
 \xi_j=\frac{N}{2\pi^2s}\log|w_j|,\qquad
 F_*(v)=\max(0,\min(1,(v+1)/2)).
\]
At every \(n\) and every \(s>0\), counting with multiplicity,
\[
 \sup_{v\in\mathbb R}
 \left|N^{-1}\#\{j:\xi_j\le v\}-F_*(v)\right|\le\sqrt{2\epsilon_N(s)},\qquad
 \left|\frac{L_N(s)}{2\pi^2s}-\frac14\right|\le \epsilon_N(s).       \tag{1}
\]
The same bound holds for strict sublevel counts. In particular along the **entire physical tower**, whenever \(s_N/A_N^*\to\infty\), the scaled radial zero law tends to \(\mathrm{Unif}[-1,1]\), \(m_N(s_N)/N\to1/2\) and \(L_N(s_N)/s_N\to\pi^2/2\). These conclusions evaluate the actual secular observable, not just a conditional criterion. The effective scale is astronomical: it says NOTHING about arbitrary slowly diverging or bounded microscopic ages. The local sign-tube estimates through level 32 at a fixed age are correspondingly a separate, physically better result on finitely many levels.

There is an exact annulus-by-annulus and *phase* statement at a larger explicit age. At \(\lambda\ge4(A_N^*+\log[4(N+1)])\), put
\[
 b_j=-\frac{a_{j-1,N}}{a_{j,N}}e^{-\lambda(N-2j+1)},\qquad j=1,\ldots,N.
\]
Each disk \(|w/b_j-1|<e^{-\lambda/2}\) contains exactly one simple actual root, and all disks are disjoint. Since \(N=2m+1\) and the polynomial is self-inversive, exactly \(m\) roots are inside and one is on the circle. Furthermore
\[
 |L_N(s)-\lambda m(m+1)-\log|a_{m,N}||\le 2N e^{-\lambda/2}.          \tag{2}
\]
Here even the constant-order term is an actual central exterior-power coefficient. This fully resolved limit can also be taken at each individual fixed physical level as \(s\to\infty\).

## A uniform lower floor for every true elementary symmetric character

For clarity, the floor used here is the **same**, unoptimized budget as the registered two-reading result in [the FM-011-budget argument](native_full_unmarked_pin_effective_archimedean_polynomial_escape.md):
\[
\begin{gathered}
 J=N(N-1),\quad d_*=4NN!,\quad Q_*=N!(2000^2d_*)^N,\quad K_*=N2^{14d_*J},
 \quad C_*=(2N^2)^N2^J,\\
 D_*=2Nd_*JQ_*,\quad H_*=(K_*^JC_*)^{d_*},\quad q_*=800Q_*10^{80},
 \quad S_*=6d_*N(N!)D_*,\\
 B_N=3d_*S_*^N\log H_*+(2Nq_*S_*)^{18S_*^N}+Jd_*\log(2K_*).
\end{gathered}
\]
We check that each exterior coefficient fits, rather than treating it as a polynomial of two Heisenberg readings. In the formal torus model \(\mathcal U(X)=\sum_k X_kP_kM_N\), use the matrix \(M_N^{-1}\sum_k X_k^{-1}P_k\), which equals the physical adjoint at the physical phases. Take \(G_j(X)\) to be its order-\(j\) elementary symmetric coefficient with its determinant sign. Its total absolute Laurent degree is \(\le j\le N\le J\). In every allowed coefficient embedding, embedded projectors are orthogonal and the embedded metaplectic matrix is unitary as in FM-011; hence on the independent unit torus \(\lvert\sigma G_j\rvert\le\binom Nj\le2^J\). Fourier coefficient extraction bounds each embedded coefficient by \(2^J\); at most \((2J+1)^N\le(2N^2)^N\) are present. The same \(K\le K_*\) makes all \(KM_N^{-1}P_k\) integral, so \(K^J G_j\) has algebraic-integer coefficients and all embedded coefficient sums are at most \(K_*^JC_*\). By [the simultaneous nonvanishing of every native Schur character, TRACE2209](native_all_secular_schur_nonvanishing_and_exact_register_defect.md), its physical value is nonzero (use the exterior character at power -1, with only a sign difference). Thus the Laurent substitution into the independent exponent coordinates in FM-011 does not annihilate this polynomial.

For explicit accounting, the substitution exponents are bounded by \(JQ_*\), joint field degree by \(d_*\), number of independent coordinates by \(N\), their algebraic exponent conjugates by \(2N\), and the actual integrality denominator by \(q_*\) from above (an upper bound, not a purported denominator itself). Take the field norm of the **coefficients** of \(K^JG_j\) with variables unchanged, clear negative exponents by a monomial of unit physical absolute value, and obtain a nonzero integer polynomial of total degree \(\le D_*\), coefficient bound \(\le H_*\). At the same unit-modulus physical coordinates its absolute value is \(\le (2K_*)^{Jd_*}|a_{j,N}|\) by the trivial torus bounds on the other embeddings. [Roy, *Une version effective du théorème de Lindemann–Weierstrass*, Theorem 1.1](https://arxiv.org/pdf/1607.00579), with the model's arithmetic data checked in [FM-011](frozen_effective_gap_floor.md), now gives
\[
  e^{-B_N}\le |a_{j,N}|\le\binom Nj,\qquad 0\le j\le N.             \tag{3}
\]
Constant normed polynomials (if encountered) have absolute value at least one before the division; the endpoints already have absolute value one. No bound of order one for the interior coefficients has been presumed.

## Convex potential on every radius without root conditioning

For \(r=2\pi^2s/N\) set \(h(v)=(2\pi^2s)^{-1}\int\log|D^-_{N,s}(e^{rv+i\theta})|\,d\theta/(2\pi)\). Jensen gives \(h(v)=N^{-1}\sum_j\max(v,\xi_j)\) because the leading coefficient has absolute value one. For each radius the scaled elementary coefficient of order \(j\) is bounded by \(\binom Nj\) times the Mahler measure on that radius: expand it as a sum of products of roots and replace each root modulus by its maximum with one in the properly radially scaled polynomial. Conversely its circle log Mahler integral is at most the logarithm of its coefficient absolute sum. Using (3) and \(\sum_j\binom Nj=2^N\), it follows that \(h\) lies between
\[
 M_N(v)-A_N^*/(2\pi^2s)\quad\text{and}\quad M_N(v)+N\log2/(2\pi^2s),
 \quad M_N(v)=\max_{x\in\{0,1/N,\ldots,1\}}[x(1-x)+vx].
\]
The continuous envelope \(M\) is respectively \(0,(1+v)^2/4,v\) in the three regions split at \(-1,1\). Its derivative is \(F_*\) and is \(1/2\)-Lipschitz. Completing the square at an interior vertex, or using the exact endpoint maximizer, gives \(0\le M-M_N\le1/(4N^2)\) **uniformly** on the full real line. Thus \(\|h-M\|_\infty\le\epsilon_N(s)\). The left and right derivatives of \(h\) are respectively the strict and closed sublevel counts divided by \(N\). For any \(d>0\), convex secant bounds on both derivatives and the Lipschitz derivative of \(M\) give errors at most \(2\epsilon_N(s)/d+d/4\). Put \(d=\sqrt{8\epsilon_N(s)}\) and evaluate also at zero to obtain (1). No root separation is used here.

## Resolving every individual disk

Fix \(j\) and \(w=b_j(1+u)\). Divide \(D^-_{N,s}(w)\) by its nonzero degree-\((j-1)\) term. The two consecutive terms at indices \(j-1,j\) then give precisely \(-u\). For any other term, put \(\ell=k-(j-1)\notin\{0,1\}\). The exponent after geometric centering differs from the base by \(-\lambda\ell(\ell-1)\) exactly; (3) bounds every absolute coefficient ratio by \(e^{A_N^*}\). On \(|u|=e^{-\lambda/2}<1/2\), its relative modulus is consequently at most
\[
 \exp[(1+|\ell|)(A_N^*+\log2)-\lambda\ell(\ell-1)]
 \le e^{-(\lambda/2)\ell(\ell-1)}\le e^{-\lambda}.
\]
Here \(1+|\ell|\le3\ell(\ell-1)/2\) at integer \(\ell\ne0,1\), and the chosen lower bound on \(\lambda\) leaves slack. Their total \((N+1)e^{-\lambda}< e^{-\lambda/2}\), so Rouché gives exactly one root in each disk; the normalization is analytic there. Consecutive central radii have ratio \(\ge e^{2\lambda-2A_N^*}>4\), making every disk disjoint. At odd \(N=2m+1\) the first \(m\) disks are strictly inside, the last \(m\) strictly outside, and the central root is on the circle by reciprocal self-inversivity and exhaustion. Jensen's outer-root sum then telescopes: the last \(m\) exponents sum to \(\lambda m(m+1)\), their log coefficient ratios to \(\log|a_{m+1,N}|=\log|a_{m,N}|\), and each logarithm of the relative deviation is bounded by \(2e^{-\lambda/2}\). This gives (2).

The new conclusion here is the effective true-tower radial law including a quantitative distribution bound and completely resolved coefficient-ratio limit; Roy's theorem, Jensen's formula, generic tropical polynomial localization, and the native prior nonvanishing result are dependencies, not novelty claims. Neither finite Lehmer-type positivity nor this high-age profile evaluates the signed physical Heisenberg band.
