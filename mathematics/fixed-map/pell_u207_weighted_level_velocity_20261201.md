# A fixed-coupling Pell void bound from weighted level velocities

At the literal \(\tau=10^{-80}\), in the single finite dimension \(N=u_{207}\) and for a uniformly chosen origin, the probability of no level in an interval of one mean spacing exceeds \(0.414\). For the intensity-one \(\mathrm{Sine}_2\) process it is below \(0.186\). This is a finite deterministic comparison, not an asymptotic failure of universality. It differs from the previously maintained [spherical transfer certificate](pell_u207_spherical_certificate_20261129.md), which bounds an individual normalized second-return trace.

## Weighted finite-dimensional transport

Let \(M^s=e(\beta)I\), \(\nu=N\tau\), \(V_y=e^{iyA}M\), and take any finite nonnegative weights \(w_a\) on integer clock times with \(\sum_a w_a=1\). In the normalized Hilbert--Schmidt norm put
\[
 C=\left\|\sum_a w_a M^a A M^{-a}\right\|_{2,N},\qquad
 E=\sum_a w_a\sum_{j\in J_a}\|[A,M^j A M^{-j}]\|,
\]
where \(J_a=\{1,\ldots,a\}\) for \(a>0\), \(J_0=\varnothing\), and \(J_{-b}=\{0,-1,\ldots,-(b-1)\}\) for \(b>0\).
For \(V_y\), any orthonormal eigenbasis has the same diagonal of \(A\) and its \(w\)-weighted average under \(\operatorname{Ad}_{V_y}^a\). Duhamel and a telescoping of positive powers gives norm error at most \(|y|\sum_{j=1}^a\|[A,M^j A M^{-j}]\|\) for each positive \(a\). For negative powers use \(\operatorname{Ad}_{V_y}^{-1}=\operatorname{Ad}_{M}^{-1}\operatorname{Ad}_{e^{-iyA}}\); the same telescope then places the commutator indices at \(J_a\). The squared sum of diagonal entries is bounded by the squared Hilbert--Schmidt norm, so its root-mean-square is at most \(C+|y|E\).

On a real compact parameter interval, eigenangle branches may be chosen locally analytically by the Hermitian spectral perturbation theorem applied to logarithms of disjoint local spectral clusters. The phase derivative on such a branch is \(2\pi\dot{\theta}_j(y)=\langle \psi_j,A\psi_j\rangle\); degeneracies are included using the analytic eigenvector branches. Stitch the local labels along the interval, which is sufficient for the integral. The circular displacement at the end is no more than the path length. Minkowski and direct integration give
\[
 R:=\left(N^{-1}\sum_j\|s\theta_j(V_\nu)-\beta\|_{\mathbb T}^2\right)^{1/2}
 \le \frac{s|\nu|}{2\pi}\big(C+|\nu|E/2\big).
\]
There is no assumption \(s|\nu|\ll1\). If a set of origins of measure \(h\) sees a level in its interval of normalized length \(L/N\), write \(q(u)=\|su-\beta\|_{\mathbb T}\). The integral of \(q^2\) on that set is at least \(h^3/12\), since \(q\) has density 2 on \([0,1/2]\) and its smallest values minimize the integral. Cover the same set by the \(N\) intervals of origins supplied by individual levels; on one such interval \(q(u)\le q(\theta_j)+sL/N\). Summing those positive integrals and applying the root-mean-square triangle inequality gives
\[
 \mathbb P_u(X_L=0)\ge 1-\big[12L(R+sL/N)^2\big]^{1/3}.
\]
It does not use a count moment matching assumption.

## Exact literal certificate

At \(s=207\) take weights \(1/198\) at \(-98,\ldots,98\), and \(1/396\) at each of \(-99,99\). The exact arithmetic of the maintained \(u_{207}\) certificate gives \(M^s\) scalar. On the raw modular Weyl labels, the [exact replay](../../computations/verification/replay_pell_u207_level_velocity_20261201.py) independently reconstructs all 32 nonzero Gaussian-rational coefficients of \(A\) and checks all 207 distinct clock-lag correlations, including modular aliases. The only nonzero correlations \(c_j=\operatorname{tr}_N(A M^j A M^{-j})\) are
\[
 c_0=66033/160000,\qquad c_{1}=c_{-1}=-7/2000000
\]
with indices taken modulo \(s\). The sign of the clock orientation does not change this table. Compute \(C^2=\sum_{a,b}w_aw_b c_{a-b}\) exactly. With \(\lambda=3+2\sqrt2\), the operator norm of the classical matrix iterates is at most \(\sqrt2\lambda^{|j|}\). The raw Weyl commutator bound \(2\pi |\det(v,w)|/N\), the squared maximum label norm 82 and the coefficient modulus sum give
\(\|[A,M^j A M^{-j}]\|\le1100\lambda^{|j|}/N\); the replay checks the strict rational margin. Instead of bounding all clock errors by the largest one, sum their actual weights against their own nested clock bounds. The replay uses an exact rational upper bound on this weighted \(E\), an upward square root for \(C\), and a two-sided Machin bracket for \(\pi\). It verifies \(12(R+s/N)^2<(1-0.414)^3\) for the upper estimate on \(R\).

For the sine process, with \(X_1\) its unit-window count, \({\bf1}_{X_1=0}\le (X_1-1)(X_1-2)/2\) and \(\mathbb E X_1=1\). The two-point determinant therefore bounds its void probability by
\[
 \tfrac12-\int_0^1(1-z)(\sin(\pi z)/(\pi z))^2\,dz.
\]
Integrating the squared nonnegative lower approximation \(1-\pi^2z^2/6\) for the sine ratio only on \(0\le z\le3/4\) gives the replayed upper bound below \(0.186\). In particular the finite probability difference is greater than \(0.228\).

**Provenance.** The velocity-to-void method and its prior \(0.407\) symmetric-window finite application are from §15 of the submitted 1 December edge-interference note (SHA-256 872d92c821a0ff8047218227a7f1dde90db02b076ea0cd167017ce9425fe94aa). The unequal weights, separately averaged commutator cost, all-lag raw arithmetic replay and \(0.414\) bound are this integration's refinements. No result here keeps the bound as \(N\to\infty\) at the same nonzero physical coupling.
