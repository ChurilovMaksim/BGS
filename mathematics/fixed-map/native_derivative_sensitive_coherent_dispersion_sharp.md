# Derivative-sensitive coherent dispersion in a genuine forward word

The uniform coherent dispersion theorem of the immediately preceding paper (source SHA a99ee7660b53a6317b02a974635c67ef71aa4f9bd084b89937ab461dde59736f) can be sharpened to the actual local expansion rate without assuming nonlinear Gaussian propagation. Keep its literal $U_N$, normalized exact packets $G_z$, ordinary Weyl conventions, and arbitrary deterministic forward word $Y_m$ with $m$ true dates and prescribed Weyl marks. Write $g$ for that word's true classical map and $s_m(x)=\|Dg(x)\|_{op}$ in ordinary Euclidean coordinates. Then for some system-only $a,C>0$,
$$ \boxed{\quad |\langle G_y,Y_mG_x\rangle|\le C s_m(x)^{-1/2}
          \le C'5^{-m/2},\qquad 1\le m\le a\log N,\quad x,y\in X_N .\quad} \tag{1}$$
In particular the exponent has the square-root hyperbolic stretching scale, not a cutoff loss such as $5^{-m/3}$. The expansion is that of the true nonlinear word at the actual input center; no averaging or replacement by the bare cat is involved. The maintained cone proof gives $c5^m\le s_m(x)\le C\Lambda_*^m$ for some fixed finite $\Lambda_*>1$ (upper bound from a one-date derivative norm bound). On a plane linear metaplectic stretch of an isotropic Gaussian this derivative exponent is the correct order; no corresponding native lower bound is claimed.

## Exact Gaussian-smoothed anti-Wick testing at the shrinking scale

Let $\mathcal A_N(b)=N^{-1}\sum_z b(z)|G_z\rangle\langle G_z|$ be the exact finite coherent-state quantization on the full grid $X_N$. For real $0\le b\le1$ it is a positive contraction. Unlike a rough comparison of this operator with $\operatorname{Op}_N(b)$, retain the Gaussian smoothing in its ordinary Weyl symbol. Define the smooth periodic Gaussian kernel $\gamma_N(w)=N\sum_{n\in\mathbb Z^2}\gamma(\sqrt N(w+n))$, with $\gamma(u)=2e^{-2\pi|u|^2}$ as in the previous paper. Its Fourier multiplier is $e^{-\pi|k|^2/(2N)}$.

For every ordinary integer character $e_k(w)=e^{2\pi ik\cdot w}$, the exact Weyl coefficient of $\mathcal A_N(e_k)$ is $\overline{\langle G_0,W_N(k)G_0\rangle}$ at $W_N(k)$, with zero other Weyl coefficients. Indeed taking the normalized trace against $W_N(l)^*$ gives $N^{-2}\sum_z e^{2\pi i(k-l)\cdot z}\overline{\langle G_0,W_N(l)G_0\rangle}$, which vanishes unless $l\equiv k\bmod N$. One can choose the operator $W_N(k)$ itself in the orthonormal Weyl basis of residue representatives, its possible scalar alias phase included, giving the asserted exact multiplier. The ordinary coordinate convention is the same one as the preceding theorem, with the Weyl translation center phases explicitly fixed. The all-deck Poisson identity proved there gives $\langle G_0,W_N(k)G_0\rangle=e^{-\pi|k|^2/(2N)}+O(e^{-cN})$ for $|k|_\infty\le N/4$; elsewhere its modulus is at most one. Summing all ordinary Fourier labels *before* aliasing, we obtain for any fixed $K>0$ and smooth $b$,
$$ \|\mathcal A_N(b)-\operatorname{Op}_N(b*\gamma_N)\|
 \le C e^{-cN}M_0(b)+C_K N^{-K}M_K(b).                                  \tag{2}$$
This is a low-label Gaussian multiplier with a high-label absolute tail, not an unrestricted non-aliased equality. In particular no $N^{-1}r^{-2}$ error appears at $r\asymp N^{-1/2}$ when the Gaussian smoothing is kept.

Let $a_{y,r}=\chi((w-y)/r)$ be the preceding paper's positive periodic ball cutoff, one on the radius-$r$ lifted ball and zero outside radius $2r$, $N^{-1/2}\le r<1/10$. Put $b=a_{y,r}*\gamma_N$. Exact convolution by a probability gives $\|\partial^\alpha b\|_1\le\|\partial^\alpha a_{y,r}\|_1\le C_\alpha r^{2-|\alpha|}$. Although $b$ need not be compactly supported, for any of the word pullbacks $f$ (possibly including a partial Hamiltonian interval) area preservation and the chain rule imply $\|\partial^\alpha (b\circ f)\|_1\le C_\alpha e^{C_\alpha m} \sum_{|\beta|\le|\alpha|}\|\partial^\beta b\|_1\le C_\alpha e^{C_\alpha m}r^{2-|\alpha|}$. Consequently integration by parts and absolute Fourier shells give $M_K(b\circ f)\le C_K e^{C_Km}r^{-K}$ in every fixed order. The preceding theorem's exact sine-bracket/Duhamel argument (using this $L^1$ estimate for every partial pullback, not presuming support of the smoothed symbol) gives Egorov error $CN^{-2} e^{Cm}r^{-3}$. Combining (2), this Egorov estimate, and the preceding paper's actual Gaussian Weyl expectation formula (its eq. (9)), we have
$$ \left|\langle Y_m G_x,\mathcal A_N(a_{y,r})Y_m G_x\rangle
 -\iint a_{y,r}(g(x+u/\sqrt N)+v/\sqrt N)\gamma(u)\gamma(v)\,du\,dv\right|
 \le C e^{-cN}e^{Cm}+C_KN^{-K}e^{C_Km}r^{-K}+CN^{-2}e^{Cm}r^{-3}. \tag{3}$$
The two Gaussian integrations are just the exact reference test and explicit classical Gaussian smoothing of the cutoff. They are not independent quantum-history randomness. By $r\ge N^{-1/2}$ and a sufficiently small fixed upper logarithmic time $m\le a\log N$, take $K=4$ and reduce $a$ so the right side is $O(\Lambda_*^{-m})$, uniformly throughout this radius corridor. This is possible since every fixed exponential growth constant is finite while the last term is at most $C N^{-1/2}e^{Cm}$ and the middle at most $C_K N^{-K/2}e^{C_Km}$. The actual symbol and generator are unchanged, with all raw alias signs retained as in the preceding theorem.

## A sharp derivative-sensitive local detection bound

Write $R=r\sqrt N\ge1$. Restrict the integral of (3) to $|u|\le S=\sqrt{K_0(m+1)}$ for a fixed sufficiently large $K_0$, and $|v|\le\sqrt N/8$. The omitted Gaussian masses are $O(e^{-c S^2}+e^{-cN})=O(\Lambda_*^{-m})$ by choice of $K_0$. This proof uses Gaussian reference coordinates, not Gaussian propagation of the nonlinear state. Reduce $a$ further so $C e^{Cm}S/\sqrt N<1/8$ and $C e^{Cm}S^2/\sqrt N\le1$ for every $m\le a\log N$ at large $N$; here the fixed $C^2$ growth of the true word is used. Work in a lift near the actual input $x$. The target cutoff $a_{y,r}(g(x+u/\sqrt N)+v/\sqrt N)$ can be nonzero only for a bounded number of target deck centers $y+n$. Indeed the variation of $g$ over the admitted input ball is below $1/8$, the Gaussian shift $|v|/\sqrt N$ below $1/8$, and the target cutoff radius $2r<1/5$. All possible decks thus lie in a fixed bounded neighborhood of the lifted $g(x)$. For each fixed $v$ and each admitted deck $n$, Taylor's formula with the scaled remainder bound implies
$$ |Dg(x)u-v_n+v|\le 2R+1\le3R,\qquad v_n=\sqrt N(y+n-g(x)). $$
Projection to a maximally expanded left singular vector forces the corresponding component of $u$ (in its right singular direction) into a one-dimensional interval of length at most $6R/s_m(x)$, with arbitrary center depending on $v,n$. The Gaussian one-dimensional marginal is bounded in density. Thus the conditional integral over $u$ for every such $v$ is at most $CR/s_m(x)$, and integrating $v$ preserves this bound. Since $s_m(x)\le C\Lambda_*^m$, both the discarded tails and the errors in (3) are $O(s_m(x)^{-1})$. We obtain the actual positive measurement estimate
$$ \boxed{\quad \langle Y_mG_x,\mathcal A_N(a_{y,R/\sqrt N})Y_mG_x\rangle
                           \le C R/s_m(x),\quad
                  1\le R<\sqrt N/10.\quad}                              \tag{4}$$
This is a detector bound on the true word, uniform in every output center; for very large R the nontrivial range ends as usual when the right side reaches one. It is not inferred by squaring a pointwise overlap and summing an unsigned orbit count.

## Removing the last loss by an exact positive dyadic measurement partition

First the all-deck Gaussian formula of the preceding theorem, before dropping its noncentral terms, gives for *any* physical mesh difference $z-y$
$$ |\langle G_y,G_z\rangle|\le C e^{-cN\operatorname{dist}(z,y)^2}.     \tag{5}$$
Indeed use a centered representative of each Weyl difference coordinate with $|k_i|\le N/2$. In the absolute deck sum each $|k_i+\ell N|\ge|k_i|$. Reserve half of each Gaussian exponent for the factor $e^{-c |k_i|^2/N}$ and sum the remaining one-dimensional shifted Gaussian deck tails, uniformly bounded (including the seam case). The exact center-label orientation preserves the ordinary torus distance up to fixed constants. Summing (5) squared against the exact mesh POVM, for any $R\ge1$,
$$ N^{-1}\sum_{\operatorname{dist}(z,y)>R/\sqrt N}|\langle G_y,G_z\rangle|^2
                      \le C e^{-c'R^2}.                               \tag{6}$$
For example count the grid points in each annulus of scaled integer radius $j$ by $C N(j+1)^2$, then sum its Gaussian tail; the polynomial factor is absorbed by reducing the exponent. The last large annuli on the torus have no larger counts than this bound.

Let $J$ be the largest integer with $2^J/\sqrt N\le1/20$ (for finitely many small dimensions adjust constants). Use the exact positive measurement partition $E_0=\mathcal A_N(1_{\{d(z,y)\le1/\sqrt N\}})$, $E_j=\mathcal A_N(1_{\{2^{j-1}/\sqrt N<d(z,y)\le2^j/\sqrt N\}})$ for $1\le j\le J$, and $E_*$ for the complementary exterior. Each is a positive contraction and they sum to $I$ exactly by the finite frame resolution, even at grid and torus seams. Each inner $E_j$ is below $\mathcal A_N(a_{y,2^j/\sqrt N})$ by positivity, so (4) gives $\langle Y_mG_x,E_jY_mG_x\rangle\le C2^j/s_m(x)$. On the other hand $\langle G_y,E_0G_y\rangle\le1$ and (6) gives $\langle G_y,E_jG_y\rangle\le Ce^{-c'4^{j-1}}$ for $j\ge1$. The last complementary mass is at most $Ce^{-c''N}$ because $2^J/\sqrt N>1/40$.

Apply the Cauchy–Schwarz inequality separately with each positive effect's square root, in the exact identity resolving $\langle G_y,Y_mG_x\rangle$ by this partition. Thus
$$ \begin{split}
 |\langle G_y,Y_mG_x\rangle|
 &\le \sum_{j=0}^J \langle G_y,E_jG_y\rangle^{1/2}
                         \langle Y_mG_x,E_jY_mG_x\rangle^{1/2}
                       + C e^{-c''N/2}\\
 &\le C s_m(x)^{-1/2}\left(1+\sum_{j\ge1}2^{j/2}e^{-c'4^{j-1}/2}\right)
                       + C e^{-c''N/2} .
 \end{split} $$
The numerical series converges and the last exponential is absorbed by the same derivative bound at short logarithmic clocks. This completes (1). Notice that the loss in the earlier smooth cutoff norm argument is removed by retaining the exact Gaussian anti-Wick smoothing and then summing **positive** detector shells with their true Gaussian self-tails. This neither replaces the propagator by a metaplectic nonlinear ansatz nor drops coherent phase errors at an unresolved clock.

The preceding all-center spectral/graph-excision consequences follow unchanged (with improved correlation constants). The derivative-sensitive bound and local positive detector volume are the new conclusions. They concern arbitrary prescribed forward histories of the literal fixed map only in the stated short-logarithmic corridor; they do not prove the unmarked Heisenberg-time canonical form factor or Sine-two.
