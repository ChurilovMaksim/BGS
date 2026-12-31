# Dimension-free convex transport from conditional mean-polynomial roots to genuine circular Dyson particles

**Scope.** The initial matrix may be arbitrary, deterministic or random (including the literal fixed native unitary on every odd level). Condition on that matrix. The stochastic matrix is genuine common unitary Brownian heat, not refreshed physical propagators. The deterministic comparison consists of all roots of the radially centered conditional mean characteristic polynomial. We prove dimension-free Gaussian convex-order transport to the actual heated eigenvalues, then a nearly lossless two-sided Palm count-tail transfer. This does not assert equality of the deterministic and stochastic local laws at a fixed positive time, or any unheated BGS limit.

## 1. Exact deterministic polynomial trajectory and common time

Use the normalized unitary Brownian motion \(B_t\) with \(E B_t=e^{-t/2}I\) and its matrix Itô normalization
\[
 dB_t=i\,dH_t B_t-\tfrac12 B_tdt,\qquad
 dH_{ab}dH_{cd}=N^{-1}\delta_{ad}\delta_{bc}dt .
\]
Let \(P_U(z)=\det(zI-U)\), with roots \(e^{2\pi i a_i/N}\). Put \(t=4\pi^2s/N\). The polynomial
\[
 Q_{U,t}(z)=e^{t/2}E[P_{B_t U}(e^{-t/(2N)}z)\mid U]
\]
is monic. In the coefficient of \(z^{N-j}\) it multiplies the coefficient of \(P_U\) by \(\exp[-t j(N-j)/(2N)]\). Indeed the degree-\(j\) exterior matrix Itô drift is
\(-j/2+j(j-1)/(2N)=-j(N+1-j)/(2N)\): the \(j\) single slots each contribute \(-1/2\), and the noises in each distinct pair contract to minus the transposition divided by \(N\), hence plus \(1/N\) on the exterior space. This derives the coefficient formula without assuming a random initial spectrum.

In unfolded angle \(x\) on the circle of length \(N\), remove the constant determinant phase and the factor \(e^{\pi i x}\) from the polynomial to obtain the real trigonometric product \(F_0(x)=\prod_i 2\sin(\pi(x-a_i)/N)\). The coefficient transform above, up to a nonzero constant scalar, is exactly \(F_s=e^{-(s/2)\partial_x^2}F_0\): frequency \(2\pi(j-N/2)/N\) has multiplier \(\exp[2\pi^2 s(j-N/2)^2/N^2]\), and the scalar is the common \(\exp(-\pi^2 s/2)\). More explicitly,
\[
 \exp[-t j(N-j)/(2N)]
 = e^{-\pi^2s/2}\exp[2\pi^2s(j-N/2)^2/N^2].
\]
The highest unfolded Fourier frequency is \(\pi\); no factor \(N\) is inserted into \(s\) a second time.

On ordered real lifts \(\mathcal C_N=\{y_1<\cdots<y_N<y_1+N\}\), the zeros \(y_i(s)\) from a simple start satisfy
\[
 y_i'=b_i(y):=\sum_{j\ne i} k_N(y_i-y_j),\qquad
 k_N(u)=\tfrac\pi N\cot(\pi u/N).                                    \tag{1}
\]
One direct construction is the forward ODE (1). Its center is constant, and the log absolute sine Vandermonde increases since \(b\) is its gradient. On bounded time intervals its coordinates are bounded by the fixed center and the circular chamber; a first collision would send the log Vandermonde to \(-\infty\), impossible because all other distances have bounded log sine above. Thus the solution is global. At a root \(F''/(2F')=b_i\) by differentiating the product. Hence the product formed from the ODE roots solves the stated backward heat equation up to scalar: the discrepancy is a trigonometric polynomial with all \(N\) zeros; its highest Fourier coefficient fixes its scalar, since degree \(N\) in \(e^{2\pi ix/N}\) gives no additional zeros. The product's highest coefficient stays constant because the sum of the lifts stays constant. This identifies the roots of \(Q_{U,t}\) with (1), including their distinct ordering for simple starts. For repeated starts, approximate inside the same closed chamber. The deterministic flow is Euclidean contractive by the pairwise monotonicity proved below, so has a uniform-in-time ordered-lift limit; the polynomial coefficients and roots converge identically. The limit therefore identifies the mean polynomial roots without any simplicity assumption on \(U\).

For actual heated roots \(X_i(s)\) on the same ordered cyclic lifts and starting list \(a_i\), the circular Dyson equation under this normalization is
\[
 dX_i=dW_i+b_i(X)ds .                                               \tag{2}
\]
The \(W_i\) are independent Brownian motions. This normalization follows from matrix unitary heat, or the circular Dyson equation in the maintained TRACE2480 source; rescale angles by \(N/(2\pi)\) and time by \(s=Nt/(4\pi^2)\). The singular equation is well defined for collisions at the start; see Cépa--Lépingle, *Brownian particles with electrostatic repulsion on the circle*, ESAIM PS 5 (2001), 203--224, equations (1.1),(2.10), Theorem 2.2 pp. 207--209, Corollary 2.4 (2.53)--(2.55) p. 214 and Theorem 3.1 pp. 214--215 (https://www.numdam.org/item/PS_2001__5__203_0.pdf); scalar Brownian rescaling puts their parameter in (2.53) at the noncolliding unitary value \(\gamma=1\). Centering \(X\) by its common random translation simply replaces the Brownian covariance by \(I-\mathbf1\mathbf1^T/N\); the common-origin point-process law is unchanged. We use both uncentered variance \(v=1\) and centered variance \(v=1-1/N\). For \(N=1\), the latter is zero and all assertions use the degenerate Gaussian.

## 2. Gaussian convex-order transport, no crowding assumption

Couple (1) and (2) from the identical ordered lifts and set \(D_i=X_i-y_i\) (using centered \(X\) if chosen). For every differentiable convex scalar \(\varphi\),
\[
 \begin{split}
 \sum_i\varphi'(D_i)(b_i(X)-b_i(y))
  &=\sum_{i<j}(\varphi'(D_i)-\varphi'(D_j))
                  (k_N(X_i-X_j)-k_N(y_i-y_j))\le0.                 \tag{3}
 \end{split}
\]
All pair differences of ordered lifts lie in the same interval \((-N,0)\), and \(k_N\) is decreasing there. The difference of the arguments is \(D_i-D_j\); convexity gives the opposite sign. This works even for lifts with substantial common winding and at an arbitrarily small cyclic seam. For two deterministic or synchronous stochastic trajectories, taking \(\varphi(r)=r^2/2\) gives pathwise \(\ell^2\) contraction. This also supplies the repeated-start approximation for both trajectories, using the same Brownian motions at all approximating starts and the matrix heat root law by continuity.

Let \(G\sim N(0,1)\). For every finite convex function \(f:\mathbb R\to\mathbb R\) (or a nonnegative extended convex function obtained by monotone approximation),
\[
 \boxed{\quad {1\over N}\sum_i E[f(D_i(s))\mid U]\ \le\ E f(\sqrt{vs}\,G).\quad}       \tag{4}
\]
First prove for convex Lipschitz \(f\). Test the time-dependent convex function \(\varphi(u,r)=E f(r+\sqrt{v(s-u)}G)\) for \(0\le u<s\). Its backward heat derivative cancels the diagonal Itô diffusion, including in the centered covariance case because the statistic is a sum of scalar functions. Its drift is nonpositive by (3). Localize before singular gaps or unbounded coordinates; integrate to \(s-\epsilon\), take off the stopping times and then \(\epsilon\downarrow0\). For clarity, subtract a fixed supporting affine function from \(f\); the summed affine expectation is unchanged (the center difference has mean zero), the resulting functions are nonnegative, so Fatou justifies removal of stopping even without assuming higher moments. Smoothing Lipschitz terminal data and the limit in time are justified by the uniform Lipschitz bound and Gaussian convolution. Extend to general finite convex \(f\) by increasing convex Lipschitz suprema of its supporting affine functions, then monotone convergence after subtracting one support. Repeated starts follow by the contractive continuous approximation above and Fatou/convex approximants. This proves (4) conditional on any starting spectrum, without a lower gap bound or random coupling of initial data.

In particular, for \(0\le\lambda<1/(2vs)\) when \(vs>0\),
\[
 {1\over N}\sum_i E|D_i(s)|^{2r}\le (2r-1)!!(vs)^r,
 \quad
 {1\over N}\sum_i E e^{\lambda D_i(s)^2}\le (1-2\lambda vs)^{-1/2}.                 \tag{5}
\]
The right sides are respectively 0 for positive moments and 1 for the exponential at \(vs=0\). In the uncentered case the constants have sharp small-time leading values at every fixed simple start: the drift difference is continuous and vanishes at time zero before the first local exit, so \(D_i(s)/\sqrt{s}\) converges in law to a standard Gaussian. This claim concerns a fixed \(N\) as \(s\downarrow0\), not a uniform small-gap expansion. Equations (4)--(5) are all-dimensional, finite-clock inequalities, not a purported identification of the two spectra.

For any nonnegative \(C_c^1\) test \(g\) on the unfolded real line, use its periodic sum on the length-\(N\) circle. If \(o\) is independent uniform common origin,
\[
 E\big|\sum_i g_{\rm per}(X_i-o)-\sum_i g_{\rm per}(y_i-o)\big|
 \le \|g'\|_{L^1(\mathbb R)}\sqrt{vs}.
\]
Indeed integrate the absolute single translated difference over one circle and telescope along its real-lift displacement. The same bound holds for the difference between the bounded positive Laplace readouts, by \(|e^{-a}-e^{-b}|\le|a-b|\) for \(a,b\ge0\). A unit interval has translation \(L^1\) cost at most \(2|D_i|\). Thus the result supplies a dimension-uniform comparison at vanishing microscopic age without any count assumption. It need not vanish for fixed \(s>0\).

## 3. Two-sided nearly lossless high-count tails

Fix \(p>1\) and a finite time cap \(H>0\), \(0\le s\le H\). Let \(A,B\) be the respective counts in a unit window with uniform origin under the actual heated and mean-polynomial-zero spectra, in either order. The origins used for the two marginals may be independent. There are constants \(c,C>0\) depending only on \(p,H\) such that, for \(R\ge1\),
\[
 E[A^p\mathbf1_{A\ge R}]\le
 C E\!\left[B^p(1+\log_+ B)^{(p-1)/2}
      \mathbf1_{B\ge c R/(1+\sqrt{1+\log R})}\right]+CR^{-3}.      \tag{6}
\]
Here \(0^p(1+\log_+0)^{(p-1)/2}=0\). In particular uniform integrability of the weighted \(p\)-th powers on one side suffices for \(p\)-UI on the other; any bounded \(p+\epsilon\) moment suffices. Uniform bounds at all positive count powers transfer in both directions. This improves the generic power loss \(2p-1\to p\) for the comparison between the heated spectrum and its deterministic mean roots, not for the comparison with the original unheated start.

Proof: from (5), averaging over labels,
\[
 {1\over N}\sum_i P(|D_i(s)|>r)\le\sqrt2 e^{-r^2/(4H)} .             \tag{7}
\]
For each side partition the circle into \(N\) unit bins with its own uniform offset. The initial-side (the side labeled \(A\), not time zero) occupied bins partition labels; a bin with \(n\ge1\) labels has dyadic index \(j=\lfloor\log_2 n\rfloor\). Choose \(r_j=1+\sqrt{4H(p+2)(j+1)\log2}\). Call a label good if its real-lift displacement is at most \(r_j\). If at least \(n/2\) labels in a bin are good, they arrive in an arc of length at most \(1+2r_j\), which meets at most \(J_j=\lceil1+2r_j\rceil+2\) bins of the other partition (or all \(N\) if this length is larger than one turn). Bins of TOTAL other-side occupancy below \(n/(4J_j)\) can hold fewer than \(n/4\) good labels of this block. At least \(n/4\) qualifying labels therefore belong to bins with occupancy \(B_i\ge n/(4J_j)\). We have \(J_j\le C_{p,H}(1+\sqrt{1+\log n})\le C'_{p,H}\sqrt n\). It follows for qualifying labels that \(\log n\le C_{p,H}(1+\log_+B_i)\) and
\[
 n^p\le C_{p,H}\sum_{i\,\mathrm{qualifying}}
             B_i^{p-1}(1+\log_+B_i)^{(p-1)/2}.
\]
The threshold for \(n\ge R\) is at least \(c R/(1+\sqrt{1+\log R})\), since that function of \(R\ge1\) is increasing. Across all such bins every label is counted at most once. Sum, divide by \(N\), and use the exact identity \(\sum_i B_i^{p-1}h(B_i)=\sum_{\rm bins} B^p h(B)\). Taking the independent uniform offsets gives the first term of (6), without assuming independent block successes or labels.

If fewer than \(n/2\) are good, at least \(n/2\) are bad, and \(n^p\le2(2^{j+1})^{p-1}\#\{\mathrm{bad\ labels\ in\ bin}\}\). Upon summing all such bins at each \(j\ge \lfloor\log_2 R\rfloor\) and dividing by \(N\), (7) bounds their expected total by
\[
 2\sqrt2\sum_{j\ge\lfloor\log_2R\rfloor} 2^{(j+1)(p-1)}2^{-(p+2)(j+1)}
 \le C R^{-3}.
\]
This proves (6). Nothing in the argument distinguishes transporting \(X\to y\) from \(y\to X\); replacing displacements by their negatives gives both directions.

## 4. Consequence for the literal fixed map and limits

For the actual \(U_N=e^{iN10^{-80}A_N}M_N\), this supplies a deterministic polynomial probe for the count-moment premise of the genuine fixed positive microscopic Dyson retrospective route. At any one bounded positive \(s\), if the mean-polynomial roots have a uniform \(3+\epsilon\) unit-window moment bound (or uniformly integrable log-weighted third powers), the genuine heated third powers are uniformly integrable by (6). Together with the separate genuine heated weak Sine₂ hypothesis and TRACE2489's backward Palm transfer, this yields unheated pair UI and the original canonical \(8/3\), hence \(J_2\to-4/3\) along the native tower. The needed deterministic root moment bound and the genuine heated weak Sine₂ hypothesis are **not obtained here**. Conversely genuine heated all-moment control provides all fixed count moments for the deterministic mean roots at bounded age. No such transfer is asserted at a diverging microscopic time with constants fixed.

The classical circular Dyson SDE, deterministic log-sine gradient flow and exterior Casimir identity are antecedents; no priority claim for them. The new submitted comparison is full scalar convex order (4) for all finite starts between deterministic conditional-mean roots and true common heat, and the symmetrically applied logarithm-weighted same-power count transport (6). The finite replay and Lean kernels certify finite pairing/convex-drift and bin-count inequalities only, not the stochastic or analytic proof.
