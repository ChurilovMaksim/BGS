# Actual uniform short coherent return contraction below one and signed leaf-loop summation

**Native scope.** Use the exact unchanged odd-dimensional $U_N=e^{i\tau N A_N}M_N$, $\tau=10^{-80}$, $h=(2\pi N)^{-1}$ and $F=\Phi_g^{-\tau/(2\pi)}\circ S_0^{-1}$ as in FM013, with the physical midpoint symbol (including the shifted momentum term). Let $g_x$ be the exactly normalized Weyl-Gaussian frame seed translated to the grid $\Gamma_N$ of TRACE556, $q_x(j)=\langle g_x,U_N^j g_x\rangle$. There exist fixed $c_0,\nu>0$ and all sufficiently large odd N such that, for $L_N=\lfloor c_0\log N\rfloor$,
\[
 \max_{x\in\Gamma_N}|q_x(j)|\le
       \sqrt{\frac{2}{5.82^j+5.82^{-j}}}+C N^{-\nu},\quad 1\le j\le L_N,
 \qquad \sum_{j=1}^{L_N}\max_x |q_x(j)|\le .996.                  \tag{1}
\]
The constants and onset may depend on the fixed map; the strict .996 is a conservative eventual constant. This is a uniform individual-state bound, stronger than a phase-space averaged coherent-return estimate. It is not a long-time coherent propagation approximation, a trace cap at linear clocks, or a density/Sine conclusion. The ordinary fixed-time packet calculus is credited to FM013 and its primary contextual source Guillemin–Uribe–Wang, Theorem 1.1 and §5.3 (see FM013 source mapping); the argument below makes the leading-packet error uniform at a sufficiently small logarithmic clock and uses the exact literal expansion margin.

## 1. Explicit singular expansion for the original map

The actual unperturbed inverse cat matrix is $S_0^{-1}$, with eigenvalues $\lambda=3+2\sqrt2$ and $\lambda^{-1}$. In its unit-column eigenvector matrix R, condition number $\sqrt2$, the derivative is $R^{-1} DF R=(I+E)\operatorname{diag}(\lambda,\lambda^{-1})$. FM001 §3.1 gives $\|DX_g\|\le3000$ and flow derivative discrepancy at most $e^{3000|\tau/(2\pi)|}-1$, so $\|E\|\le\sqrt2(e^{3000|\tau/(2\pi)|}-1)<10^{-8}$ (very generous for the literal fixed coupling). In the cone $|v|\le10^{-4}|u|$, the dominant component magnitude after one step is at least
\[
 [\lambda(1-10^{-8})-10^{-8}\lambda^{-1}10^{-4}]|u|
       > (\lambda-10^{-6})|u|,
\]
while the other component is at most $[10^{-8}\lambda+(1+10^{-8})\lambda^{-1}10^{-4}]|u|<2\cdot10^{-5}|u|$. Hence the thin cone remains invariant, uniformly at every point. Start with the unit unstable eigenvector of the bare matrix (slope zero) and iterate along any physical trajectory. At time j its Euclidean length is at least $(1-10^{-4})(\lambda-10^{-6})^j$, because both columns of R have norm one and the other component remains at most $10^{-4}$ of the dominant component. For every $j\ge1$ this is at least $[(1-10^{-4})(\lambda-10^{-6})]^j>5.82^j$. Consequently the largest Euclidean singular value $s_j(x)$ of $DF^j(x)$ satisfies $s_j(x)\ge5.82^j$ everywhere. Its other singular value is $s_j^{-1}$ by area preservation. No eigenvalue claim about arbitrary derivative products or asymptotic Lyapunov theorem is needed.

## 2. Uniform leading-packet norm error on a short logarithmic clock

We use the exact finite sampling map of FM013 §3, $\mathcal P_Nf(x)=N^{-1/2}\sum_{k\in\mathbb Z}f(x/N+k)$ and its intertwining of the finite physical Fourier polynomial $g$ and metaplectic cat, including the ordinary odd midpoint phases. The normalized seed differs from the sampled normalized plane Gaussian at its center only by a norm factor $1+O(e^{-cN})$ and a unit phase (FM013 §2 and TRACE556).

Propagate **only the leading Gaussian packet**: center follows the actual classical Hamiltonian trajectory during each fixed-duration kick, then the actual cat center; carrier action solves the usual scalar action equation cancelling the constant symbol term, and the scaled envelope is the metaplectic image of the initial normalized centered Gaussian under the classical variational derivative. This is the degree-zero member of FM013 equation (6). In coordinates scaled by $\sqrt h$, the constant and linear Taylor terms cancel by the action and center equations; the quadratic Taylor term is solved exactly by this normalized metaplectic envelope. The finite kick residual in the semiclassical $ih\partial_t$ equation begins at cubic order $h^{3/2}$.

The dependence on j in this leading construction is explicit. All classical derivatives of the fixed finite Fourier symbol are bounded; the derivative of one kick and its inverse are uniformly bounded on the fixed duration, and the bare matrix is fixed. Thus the product variational derivative and its inverse during a j-step segment have norm $\le C_1^{j+1}$, by the variational equation or product estimate. For a scaled normalized metaplectic Gaussian envelope $a_j$, every fixed Schwartz seminorm is therefore $\le C_s e^{C_s j}$. Indeed each position or derivative operator conjugates under the metaplectic action to the corresponding linear combination of position and derivative with coefficients bounded by the variational matrix/inverse; expand any fixed product of such operators on the original Gaussian and use unitarity to bound its L² norm. Standard one-dimensional Sobolev embedding (or the elementary $\|f\|_\infty^2\le2\|f\|_2\|f'\|_2$ on Schwartz functions) gives the weighted supremum seminorms, increasing the fixed order by one. The argument applies also to the partial-time envelope inside each kick; the bounds are independent of its center and scalar carrier phase.

For clarity about the residual estimate at this growing clock, each finite Fourier mode after recentering/rescaling acts as a scalar times the exponential of $i\sqrt h$ times a fixed linear combination of envelope position and derivative. Taylor with integral remainder through degree two bounds its omitted term in every needed fixed Schwartz seminorm by $C h^{3/2}$ times finitely many higher seminorms of the envelope. Translation/modulation by the bounded shifts in the integral remainder preserve each such seminorm up to a fixed multiplicative constant, by the elementary product and translation rules. Summing the fixed finite Fourier support and substituting the preceding seminorm bounds gives $C h^{3/2}e^{Cj}$, uniformly in the center and partial kick time. No unbounded Taylor operator is estimated against arbitrary states. The sampling estimate in FM013 §3 applies to the residual envelope itself: the sampled finite norm is bounded by a fixed weighted supremum seminorm, uniformly in center by summing the decaying mesh weights (and taking absolute values of the modulation phases). Hence its finite-dimensional semiclassical residual is also $C h^{3/2}e^{Cj}$. Exact finite-dimensional unitary Duhamel divides by h and integrates over the fixed kick duration. The cat step intertwines exactly, with no error. Telescope over all j unitary steps: the resulting actual state differs in finite Hilbert norm from its sampled leading packet by at most
\[
                         C\sqrt h\,e^{C'j}.                      \tag{2}
\]
This is the leading-only norm approximation, not the higher-order trace estimate of FM013; the growing constants used here are all controlled by fixed seminorm orders and the linear variational derivative, not by assuming an arbitrary fixed-j remainder stays uniform. In particular choose a sufficiently small fixed $c_0>0$ so (2) is at most $C N^{-\nu}$ for $1\le j\le c_0\log N$ with some $\nu>0$.

## 3. Gaussian overlap and the strict sum

FM013 equation (10) gives the normalized plane Gaussian overlap with final center displacement d and covariance derivative $J=DF^j(x)$:
\[
 \sqrt2\det(I+JJ^{\mathsf T})^{-1/4}
    \exp[-d^{\mathsf T}(I+JJ^{\mathsf T})^{-1}d/(2h)].
\]
The dimension-two determinant is $(s_j+s_j^{-1})^2$, so the prefactor is $\sqrt{2/(s_j+s_j^{-1})}$. Torus sampling gives the sum of these plane overlaps over integer phase-space images with unit phases, by Poisson summation (FM013 §§3–5, odd metaplectic convention). At a given pair of centers choose one representative displacement d with each coordinate in $[-1/2,1/2]$. Every other image $d+k$, $k\ne0$, satisfies $|d+k|\ge1/2$ and $|d+k|\ge c|k|$ for a fixed c. Since $\|I+JJ^{\mathsf T}\|\le C e^{Cj}$, their total absolute contribution is bounded by $C\exp(-cN e^{-Cj})$ whenever $Ne^{-Cj}\ge1$ (sum the two-dimensional Gaussian lattice tail). Possible ties of representatives at a torus seam do not matter: tied alternatives have displacement at least $1/2$ and are included in this exponentially small bound. Decrease $c_0$ if required; the alias error is then superpolynomial uniformly at these j. Use the single representative term with exponential at most one, the explicit singular value lower bound, the seed normalization and (2) to prove the first inequality of (1). In particular all these bounds are uniform over the discrete frame labels, with no average over them.

Set $l=5.82=291/50$. The exact infinite sum is bounded by replacing every term except the first by the larger geometric term:
\[
 \sum_{j\ge1}\sqrt{2/(l^j+l^{-j})}
 \le\frac{\sqrt2}{\sqrt l-1}-\sqrt{2/l}+\sqrt{2/(l+l^{-1})}<.994.  \tag{3}
\]
For purely rational certificate, use $\sqrt2<1.414214$, $\sqrt{l}>2.412467$, $\sqrt{2/l}>.586210$, and $\sqrt{2/(l+l^{-1})}<.577745$, each checked by squaring positive rationals. The resulting rational expression is below .994. The residual sum $CL_N N^{-\nu}$ tends to zero, giving the conservative .996 in (1). The strict smaller-than-one constant relies on the true actual expansion being close enough to $3+2\sqrt2$ and retaining the exact squeezed overlap prefactor, not just the coarse cone bound $5^j$; at bare $\lambda$, the cruder geometric sum $\sqrt2/(\sqrt\lambda-1)$ is exactly one.

## 4. Uniform all-start coherent return cap and actual leaf-loop contraction

For each frame label x, let $\nu_x$ be the genuine scalar spectral probability measure of $U_N$ in $g_x$, with Fourier coefficients $q_x(j)$ (sign convention immaterial to modulus). Its Fejér convolution of order $L_N$ is bounded above by $1+2\sum_{j\le L_N}|q_x(j)|\le3$, by (1). The Fejér lower envelope on an arc of size $c/L_N$ centered at the evaluation angle then gives $\nu_x(I)\le C(|I|+1/L_N)$ for every arc I, uniformly x. The positive convolution $\mu_x=\nu_x*\check\nu_x$ has the identical arc cap and Fourier coefficients $|q_x(j)|^2\ge0$. For any block of H consecutive integer clocks, these nonnegative coefficients and the Fejér kernel of order $2H$ (shifted to the block start with a unit scalar character) bound the sum by $2\int F_{2H}\,d\mu_x$. Using $F_{2H}(\theta)\le C\min(H,1/(H\theta^2))$ and the arc cap on shells of width $1/H$ gives
\[
     \sup_x\sup_{M\in\mathbb Z}\frac1H\sum_{j=M}^{M+H-1}|q_x(j)|^2
             \le \frac{C}{\min(H,L_N)},\qquad H\ge1.              \tag{4}
\]
This is an all-clock time **average**, obtained without long-time Gaussian propagation. It is not a pointwise small long-time return bound or spectral count on the microscopic scale.

In the memory construction of the companion Euler-core source put $E_x=|g_x\rangle\langle g_x|/N$ and $B_j=\sum_x q_x(j)E_x$. The exact opening/closing contraction across an internally unrestricted coherent return of length j is
\[
 O^*(U_N^j\otimes I)O=\sum_xE_xU_N^jE_x=N^{-1}B_j.                \tag{5}
\]
By the exact tight frame, $\|B_j\|\le\max_x|q_x(j)|$ (compression of the diagonal operator on the frame label space). Thus for arbitrary short-loop scalar weights $|a_j|\le1$,
\[
 \sum_{j=1}^{L_N}\|B_j\|\le .996,
 \qquad \big\|\sum_{j=1}^{L_N} a_j O^*(U_N^j\otimes I)O\big\|
        \le .996/N.                                             \tag{6}
\]
Also $B_j^*B_j\le\sum_x|q_x(j)|^2E_x$ by the same compression or Schwarz for the unital frame map; (4) makes the operator norm of its average $\le C/\min(H,L_N)$. These statements hold on every input, including a tensor spectator.

A marked leaf loop means precisely a pair of successive occurrences of its own label block, with no intervening constrained equality/mask operations, and only unrestricted chain propagations between them; it then has the contraction (5). For any finite family of disjoint such leaf segments on a serialized graph, sum independently over their lengths $1\le j\le L_N$ (or any subset of these joint choices) with arbitrary bounded scalar weights. If the remaining physical/memory operators have norm at most one, the product norm estimate and summation of its absolute upper bounds give $(.996/N)^p$ for p loops, multiplied by whatever additional bounds apply to the rest of the graph. This retains a strict multiplicative constant relative to the generic $1/N$ per unrestricted return, while every long variable stays unapproximated. The estimate does not extend to an arbitrary internally injective or primitive-restricted chain: such a chain requires the separate equality exclusion expansion, whose merged partitions may destroy the leaf condition. It also does not claim that actual near-Planck orbital encounters reduce to these leaf operators. Without an evaluation of the occurrence counts and signs of the remaining Heisenberg graphs, (1)–(6) do not settle the native density or Sine₂ law.
