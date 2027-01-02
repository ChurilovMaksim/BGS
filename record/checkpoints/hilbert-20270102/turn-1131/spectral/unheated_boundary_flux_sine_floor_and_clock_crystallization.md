# The unit-Sine boundary-flux floor and crystallization at the passive minimum

Companion to exact finite d55dee8b square-gap census and 217f1d91 closed force/flux identity. Work on any deterministic simple circular spectra, radian unfolding $g=N\Delta\theta$, common uniform origin, $N\to\infty$. Let $B_N=D_N'(0+)$ be the one-port flux (dimension fixed in taking each derivative). Then:

* Weak convergence of the unheated local process to unit Sine$_2$ forces $\liminf_N B_N\ge1$, without any pair/UI or no-loss assumption beyond that weak convergence.
* If $B_N-(N-1)(2N-1)/(3N^2)\to0$, the unheated local process instead converges to the randomly translated clock of radian spacing $2\pi$. This is an asymptotic stability result, not only the exact static minimizer or a claim that weak clock alone forces minimal flux.

The word "floor" in the first assertion is sharp for ensembles/suitable deterministic representatives; it does not assert a deterministic source converging weakly to Sine has finite or convergent boundary flux.

## 1. Positive truncation is enough for the Sine obstruction

For a compactly supported nonnegative continuous $0\le \chi\le1$ of nonzero integral in the radian-unfolded line, and an even nonnegative continuous $f$ of compact support away from 0 with $f(u)\le u^{-2}$, the uniformly translated point process $\Xi_N$ satisfies, for $N$ large relative to these fixed supports,
\[
 \mathbb E\sum_{x\ne y\in\Xi_N}\chi(x)f(y-x)
   =\frac{\int\chi}{2\pi N}\sum_{j\ne k} f\bigl(N\,\operatorname{princ}(\theta_k-\theta_j)\bigr).
\]
Here the sum on the line is over distinct labels of the periodic process; the compact support of $f$ prevents comparisons to a different lift of the same label. By $\csc^2(d/(2N))\ge 4N^2/d^2$, the positive pair term in (1) of 217f1d91 dominates this quantity times $8\pi/\int\chi$. On the configuration space the quadratic compact probe is continuous where the limit is simple (indeed a product-integral minus a diagonal integral) and nonnegative. Truncating its value and applying weak convergence thus gives the requisite liminf with no unbounded moment exchange. The Sine$_2$ two-point density in radian units is $(2\pi)^{-2}(1-[2\sin(u/2)/u]^2)$. Increase the compact cutoffs to $1/u^2$ off the diagonal to obtain the pair-energy lower bound
\[
  \frac{2}{\pi}\int_{\mathbb R}
      \frac{1-[2\sin(u/2)/u]^2}{u^2}\,du=\frac23 .
\]
Indeed the squared sinc is the characteristic function of the difference of two independent uniform $[-1/2,1/2]$ variables. This difference has mean absolute value $1/3$, and $\int_{\mathbb R}(1-\cos(vu))du/u^2=\pi|v|$ by elementary integration (Abel damping or one integration by parts). Tonelli applies. Add the finite flux constant $(N-1)(N-2)/(3N^2)\to1/3$.

For sharpness on a Haar circle ensemble, the normalized determinantal pair intensity in raw angular difference is $[N^2-|\sum_{j=0}^{N-1}e^{ij\theta}|^2]/(2\pi)^2$. Substituting it into the exact finite flux identity gives $\mathbb E B_N=(N-1)/N$: expand the squared modulus, and use that the angular average of $(1-\cos(j\theta))/\sin^2(\theta/2)$ is $2j$ (squared Dirichlet polynomial). The same ensemble has rooted unheated weak unit-Sine law. To see the asserted deterministic sharpness without a global eigenvalue concentration assumption, the rooted bounded local CUE tests self-average: for any finite set of compact-window tests, the two independent common origins are, after rotation, separated by a uniformly random raw angle. With probability $1-o(1)$ it is at raw distance $\ge N^{-1/2}$ from zero; on fixed radian-unfolded windows all off-block normalized CUE kernels are $O(N^{-1/2})$ and each block converges to the Sine kernel up to harmless row/column phases. On bounded unions the correlation-series Laplace functionals converge by dominated determinant/Hadamard bounds. This gives vanishing variance for each bounded local Laplace test. Thus for each fixed tolerance a large-probability subset of CUE samples matches any finite list of rooted Sine tests. The liminf floor just proved implies that on such increasingly accurate tests the probability $B_N<1-\epsilon$ tends to zero (otherwise select a deterministic countersequence by diagonalization). Nonnegativity and $\mathbb E B_N\to1$ then yield $B_N\to1$ in probability. Select a deterministic representative with convergence of a growing determining list and $B_N\to1$. No claim that all individual realizations share every infinitesimal tail.

## 2. At the minimal flux almost every rooted neighborhood is a clock

For every forward cyclic label lag $1\le l<N$, the raw increasing angular differences $\Delta_{j,l}\in(0,2\pi)$ have mean $2\pi l/N$. The function $f(t)=\csc^2(t/2)$ is strictly convex there (two derivatives, or $f''=f\cot^2(t/2)+f^2/2>0$). Thus the nonnegative excess over the clock in each separate lag sum is controlled by the total inverse-square energy excess. If the flux tends to the minimum, this total divided by $N^3$ tends to zero by the finite identity; the $l=1$ contribution alone implies
\[
 \frac1N\sum_j 4/g_j^2\le
 \frac1{N^2} f(2\pi/N)+o(1)\longrightarrow \frac1{\pi^2}.
\]
Jensen gives the reverse inequality since the mean $g$ is exactly $2\pi$. The positive strictly convex tangent-plane gap
$h(g)=4/g^2-4/(2\pi)^2+8(g-2\pi)/(2\pi)^3$
therefore has vanishing empirical mean. It is uniformly positive away from a neighborhood of $2\pi$, tends to infinity at zero, and grows linearly at infinity. It follows that $N^{-1}\sum_j|g_j-2\pi|\to0$ (away from a fixed small neighborhood $|g-2\pi|\le C_\eta h(g)$; inside it use the neighborhood radius).

For any fixed finite run of neighboring label gaps, the exceptional fraction of starting labels with at least one deviation exceeding $\eta$ tends to zero by the union bound. Under a **uniform spatial root**, the enclosing gap is length-biased, not uniform in label. For any exceptional index set $E$ its root probability is at most $|E|/N+(2\pi N)^{-1}\sum|g_j-2\pi|$, still negligible. Given the occupied interval its within-gap fraction is uniform. Choose the run long enough for any prescribed compact observation window when all gaps are within a fixed small tolerance of $2\pi$. On its good event couple to a $2\pi$-clock with that same uniform within-gap fraction; the bounded number of nearby locations differ by $O(\eta)$. Let $\eta\downarrow0$ to obtain the weak common-origin clock law. In particular approach to the passive minimum is incompatible with weak native Sine. A sparse exceptionally small gap can preserve a clock weak law while destroying the flux converse; the one-sided nature is necessary.
