# Quantitative de-annealing at a growing product of projection phases

**Registry:** BGS-TRACE-1886. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**General theorem and exact scope.** This is a general finite-unitary result, extending the single rank-one pin theorem to a dimension-dependent phase family and to arbitrary projection ranks. It distinguishes a quantitative regime where an annealed spectral law genuinely forces the unperturbed physical pin from one where an unquantified mixture cannot be used. No annealed error estimate for the actual BGS map is asserted.

Let $U_N$ be any $N$-dimensional unitary, let $ r=r_N\ge1$, and take orthogonal projections $ P_j$of ranks $ k_j\ge1$. For $ s\in\mathbb T^r$, set
\[
U_{N,s}=e^{2\pi i s_r P_r}\cdots e^{2\pi i s_1P_1}U_N .
\]
The projections can depend on $N,U_N$, and, for the common-zero-pin statement below, on the sampled phase vector $ s$and ancillary randomness. Every realization has the same unperturbed pin $ U_{N,0}=U_N$. All unfolded point processes have circumference $ N$, with multiplicity retained, under a single uniform common origin.

## 1. Exact rank-weighted transport

For a fixed projection $P$ of rank $k$ and fixed unitary $V$, the positive interpolation $ V_t=e^{2\pi i tP}V$has monotonically moving lifted eigenangles; their total (in the unfolded coordinate) moves exactly $ Nk\Delta t$on an increasing phase interval of length $\Delta t$. One proof is to first take simple eigenvalues, where the derivative of each ordinary eigenangle divided by $2\pi$ is $\langle v,Pv\rangle\ge0$, with sum $\operatorname{Tr}P=k$. The same transport inequality without a simplicity assumption follows by decomposing $ P$into $ k$ mutually orthogonal rank-one projections, whose phase factors commute: the noncyclic rank-one interlacing argument (fixed spectator eigenspace retained) gives the bound successively for each factor. Multiplicities are not discarded; the determinant also gives the total lifted motion.

Write $L_{N,s}(f)=\mathbb E\exp(-\langle f,\xi_{N,s}\rangle)$ for nonnegative $f\in C_c^1(\mathbb R)$; the expectation is over the common origin. For a monotone lifted matching $ x_i\to y_i$, averaging $|f(x_i-T)-f(y_i-T)|$ over $T$ and all periodic copies is at most $|x_i-y_i|\|f'\|_1/N$. The exponential on the nonnegative axis is one-Lipschitz. Thus one phase change $ s_j\to t_j$ gives
\[
 |L_{N,s}(f)-L_{N,t}(f)|
  \le \|f'\|_1\sum_{j=1}^r k_j d_{\mathbb T}(s_j,t_j). \tag{1}
\]
For the product, change one factor at a time: after conjugating by the fixed factors on its left, it is exactly a single projection phase of the same rank. Formula (1) requires the same projections in both tuples. If projections depend on $s$, compare each realized tuple to the zero tuple with those same realized projections, which gives the same right side and the common pin. No independent-origin approximation appears.

## 2. Dimension-dependent extraction

Let $Q$ be a stationary point-process law and $c=L_Q(f)$, and put $ K=\max(1,\|f'\|_1)$. Assume the phase marginal is Haar on $\mathbb T^r$(independent uniform coordinates), with arbitrary conditional law of the projections in the common-pin variant. Write $\overline P_N$ for the annealed stationary law, $G(\xi)=e^{-\langle f,\xi\rangle}$, and
\[
  A_LG=L^{-1}\int_0^L G(\theta_t\xi)\,dt,\qquad
  \epsilon_N(L,f)=\mathbb E_{\overline P_N}|A_LG-c|^2 .
\]
Here $\theta_t$ is spatial translation, not a phase interpolation. For the physical pin error $M=|L_{N,0}(f)-c|\le1$, stationarity of every component and Jensen, followed by (1), yield
\[
             M^{r+2}\le 4 K^r r! \left(\prod_{j=1}^r k_j\right)\epsilon_N(L,f).       \tag{2}
\]
Indeed all phase vectors in the weighted $\ell^1$ ball
$\sum k_j d(s_j,0)\le M/(2K)$ have pin-comparison error at most $M/2$, for every permitted realization of the apertures. Its exact Haar volume is
$2^r(M/(2K))^r/(r!\prod k_j)$: since the radius is at most $1/2$ and $k_j\ge1$, the ball is a union of $2^r$ Euclidean orthant simplices without overlap except null faces. Each of these component laws has $|\mathbb E A_LG-c|\ge M/2$. Integrate the square.

For fixed projections, the same inequality holds for the maximum error over all phases, by translating the selected maximizing ball. When projection randomness is independent of phase, it holds for the expectation-over-projections law at every phase, by (1) and Jensen after that average. It does not claim uniform individual apertures for an arbitrary phase-dependent mixture.

For the intensity-one Sine$_2$ reference law $Q$, let $ R$be the diameter of $\operatorname{supp}f$ and $\overline\Delta_N(h)=|L_{\overline P_N}(h)-L_Q(h)|$. As in the single-rank proof, the Fredholm positive-contraction block determinant yields nonpositive covariance between the two nonnegative bounded Laplace tests on disjoint supports (Hadamard--Fischer, with finite compressions and trace-norm convergence). Hence $\operatorname{Var}_Q A_LG\le2R/L$. Expanding the normalized square and using stationarity gives the computable upper bound
\[
\epsilon_N(L,f)\le \frac{2R}{L}+2\overline\Delta_N(f)
 +\frac2{L^2}\int_0^L(L-u)\overline\Delta_N(f+f_u)\,du.\tag{3}
\]
The proof uses bounded tests only; neither pair moment nor uniform integrability of unbounded observables is assumed.

In particular, fixed $r$ and fixed ranks give weak pin convergence from weak annealed convergence to an ergodic reference, by first fixing $L$ and then using the mean ergodic theorem as $L\to\infty$. For growing rank-phase families, a sufficient quantitative regime for each fixed test $ f$ is
\[
 \frac{\log(1/\epsilon_N(L_N,f))-\log(r_N!)-\sum_{j=1}^{r_N}\log k_j-r_N\log K}{r_N+2}\longrightarrow +\infty .\tag{4}
\]
If $\epsilon_N(L_N,f)\le C_f N^{-\gamma}$ with $\gamma>0$ and all $k_j=1$, this holds for $ r_N\log(2+r_N)\le (1-\eta)\gamma\log N$for any fixed $\eta>0$. More generally a rank-product log budget $\sum_j\log k_j$ is charged explicitly. Uniform local intensity gives tightness; dense nonnegative compactly supported smooth Laplace tests identify the full point-process law. Thus the original deterministic pin (with all eigenvalues, all dimensions and the actual coupling kept) would inherit Sine$_2$ from these quantitative annealed inputs. Those inputs have not been proved for BGS.

## 3. Sharp metric limitation and finite rank obstruction

The exponent $r+2$ and factorial-volume scale in (2) cannot generally be improved using only a Lipschitz modulus and integral squared deviations. Indeed for $0<M/K<1/2$ the phase function
$h(s)=(M-K\sum_jk_jd(s_j,0))_+$ is $K$-Lipschitz for the weighted distance, attains $ M$ at zero, and its exact second moment is
\[
\int_{\mathbb T^r} h(s)^2\,ds=
\frac{2^{r+1} M^{r+2}}{K^r(r+2)!\prod_j k_j}.
\]
This follows by integrating the simplex radial volume, and is a sharp-power test for the *abstract phase-metric* argument, not an assertion that such a function is a native spectral Laplace observable. In (2), one may instead choose $K_2=\max(2,\|f'\|_1)$ and integrate the entire tent, since $M/K_2\le1/2$. This gives an alternative full-tent coefficient (take the minimum with (2)) $ M^{r+2}\le K_2^r(r+2)! (\prod_j k_j)\epsilon_N/2^{r+1}$, with the same asymptotic phase budget.

There is also a simple actual finite-unitary control against an unqualified fast-annealing interpretation. For $U_N=I$ and $\sum_j k_j=o(N)$,
$\operatorname{rank}(U_{N,s}-I)\le\sum k_j$ for every phase and every aperture by telescoping the product. At least $N-\sum k_j$ eigenvalues still equal one. Under a uniform common origin, the probability of observing this entire atomic pile in a fixed bounded interval is $O(1/N)$, and the expected number from all other eigenvalue labels is $ O(\sum k_j/N)=o(1)$. The local law tends to the empty process, not Sine$_2$, although the prelimit mean intensity is one. This control is nonnative, and prevents replacing (4) by an assertion that arbitrary low-rank randomization itself proves a local limit.

**Dependencies and boundaries.** The product result is internal elementary rank-one/finite-unitary transport + Jensen + exact simplex volume. The ergodic example and Sine Fredholm comparison use the same precisely identified reference facts as TRACE1877 (Soshnikov, arXiv:math/0002099v4, Section 1 Theorem 2 formula 1.28 and Section 3 Theorem 7). The general projection ranks and $N$-dependent phase dimension are new in this packet. No lower bound on the actual native error in (3), no uniformity in an unbounded test class, no convergence of unbounded pair observables, and no solution of BGS are asserted.
