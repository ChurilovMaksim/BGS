# The stationary circular Dyson flow withstands any vanishing-rank adversarial deletion

**Finite theorem.** On a circle of integer circumference \(N\ge6\), take a stationary circular Dyson system \(Z\) of \(M\) eigenvalues at inverse temperature two, \(N/2\le M\le2N\). In unfolded time the diffusion coefficient is one and the drift kernel is \(k_N(x)=(\pi/N)\cot(\pi x/N)\); equivalently the group time on \(U(M)\) at time \(u\) is \(4\pi^2 M u/N^2\). After seeing the entire initial spectrum, delete *any* \(k<M\) of its labels, by any possibly randomized rule independent of future Brownian innovations conditional on the start. Run the genuine circular Dyson flow \(Y\) of the remaining \(M-k\) labels at the **same unfolded diffusivity and circumference**. There is a synchronous coupling, aligning the retained labels on continuous real lifts from their identical initial positions, such that for every finite \(S\),
\[
 E\sup_{0\le u\le S}\frac1N\sum_{i\ {\mathrm{retained}}}|Y_i(u)-Z_i(u)|
 \le C S\big[(k/N)^{1/4}+(k/N)^{1/2}\big].                     \tag{D1}
\]
For zero deletions the discrepancy is zero. In particular any \(k=o(N)\) gives vanishing average discrepancy at every fixed horizon, without a logarithmic loss or regularity restriction on the chosen subset. This is neither a maximum discrepancy for tagged labels nor a guarantee on unbounded correlation observables.

## A signed long-range force estimate for every changing subset

At each deterministic time the full law is CUE on that circumference, with constant intensity \(\rho=M/N\). For a configuration \(z\) and any subset \(D\) of \(k\) labels, let
\[
 A(z,D)=N^{-1}\sum_{i\notin D}\left|\sum_{j\in D} k_N(z_i-z_j)\right|.
\]
We show \(E\max_{|D|=k} A(Z,D)\le C[(k/N)^{1/4}+(k/N)^{1/2}]\). Maximization is allowed *at that time*, despite the dependence between marks and positions. Taking absolute values before summing over distant deleted indices would unnecessarily cost a diverging harmonic sum.

Use the \(N\) ordinary half-open unit bins on the circle. Write \(h_b\) for all counts, \(g_b\) for deleted counts, so \(0\le g_b\le h_b\) and \(N^{-1}\sum g_b=\delta=k/N\). For target-bin \(b\) and source-bin \(c\) of cyclic separation \(r\ge2\),
\[
 k_N(z_i-z_j)=k_N(b-c)+O((1+r)^{-2})
\]
by the derivative bound on the segment from \(b-c\) of length at most one (the circular distance is 1-Lipschitz). The total far contribution to \(A\) is at most
\[
 N^{-1}\sum_b h_b\big( |(Hg)_b|+(J*g)_b\big),
\]
where \(H\) is discrete convolution with \(k_N(b-c)\) cut to \(r\ge2\), and the fixed nonnegative circulant kernel \(J_d=C(1+\operatorname{dist}_N(d,0))^{-2}\) has uniformly bounded sum. The crucial fact is \(\|H\|_{\ell^2\to\ell^2}\le C\) uniformly in \(N\). For the convolution using *all* nonzero bins, elementary Fourier diagonalization gives the multipliers \(-i\pi(1-2m/N)\), \(1\le m<N\), and zero at \(m=0\). Indeed, with \(\zeta=\exp(2\pi i/N)\), multiplying \(\cot(\pi d/N)\) by \(\zeta^{-d}-1\) gives \(-i(1+\zeta^{-d})\). This yields the first multiplier from the vanishing constant mode (oddness) and the difference between successive ones by a geometric sum. Omitting the two adjacent bins is a uniformly bounded perturbation. Thus the far contribution is bounded by \(C\|h\|_{2,\rm av}\|g\|_{2,\rm av}\), using circle averages. Deterministically
\[
 \|g\|_{2,\rm av}\le \delta^{1/4}\left(N^{-1}\sum h_b^3\right)^{1/4}
\]
by Cauchy on \(g^{1/2}g^{3/2}\). The CUE projection kernel has diagonal \(\rho\le2\); all fixed bin moments are bounded by Gram-Hadamard on factorial determinants, uniformly in each location. Hölder therefore bounds the expected far expression (even its maximum over all subsets) by \(C\delta^{1/4}\).

For equal or adjacent bins, the cyclic distance \(d_{ij}=\operatorname{dist}_N(z_i-z_j,0)\) is at most two and \(|k_N(z_i-z_j)|\le C/d_{ij}\). Put \(H_j=\sum_{i\ne j, d_{ij}\le2}1/d_{ij}\). The near part is at most \(C\delta^{1/2}(N^{-1}\sum_j H_j^2)^{1/2}\) for *every* subset. To check its mean, condition in the reduced Palm sense on a CUE point \(y\). The conditional first/factorial second densities of the other points are determinants of the Schur-complement projection kernel
\[
 K^y(v,w)=K(v,w)-K(v,y)K(y,w)/\rho.
\]
This is immediate from the determinant block formula for correlation densities divided by \(\rho\). Write the original Fourier projection as a Gram matrix of evaluations in \(M\) consecutive modes, chosen centered up to a global gauge. The diagonal \(K^y(y+d,y+d)\) is the squared norm of the component orthogonal to the evaluation at \(y\), hence is at most \(C\min(d^2,1)\): use its difference from the evaluation at \(y\) and \(|e^{2\pi i\ell d/N}-1|\le 2\pi|\ell d/N|\), with \(M/N\le2\). The second conditional density is at most the product of those diagonals. Expanding \(H_j^2\) under this conditional law bounds its mean by
\[
 C\int_{|d|\le2}\min(d^2,1)|d|^{-2}\,dd
 +C\left(\int_{|d|\le2}\min(d^2,1)|d|^{-1}\,dd\right)^2<\infty .
\]
Integrating in \(y\) against \(\rho\,dy/N\) proves \(N^{-1}E\sum H_j^2\le C\). No negative-moment independence of neighboring gaps or repulsion bound for a specially chosen removed point was used.

## Synchronous dynamics

Use the full process's retained independent coordinate Brownian drivers for the reduced one; conditional on the initial label choice these are standard independent future drivers. For each retained pair the two directed differences stay in the same interval between consecutive cotangent poles on the matched real lifts, by noncollision and equality at time zero. Hence the internal drift, when paired against the signs of the displacement differences in the derivative of \(\sum_i|Y_i-Z_i|\), is nonpositive by monotonicity of the cotangent there. More explicitly each pair contributes \([\operatorname{sgn}\Delta_i-\operatorname{sgn}\Delta_j][k_N(Y_i-Y_j)-k_N(Z_i-Z_j)]\le0\) by the matching period interval. Use a smooth convex approximation to absolute value for ties. The omitted labels drive a signed external force only, so integration gives
\[
 N^{-1}\sum_i|\Delta_i(u)|\le \int_0^u A(Z(v),D)\,dv.
\]
The time-uniform statement follows by nonnegativity, stationarity of the *full* flow and the maximum-over-subsets estimate. In particular the small-trajectory error survives arbitrary initial deletion rules, not merely independent thinning. If a further force on the retained \(Y\)-equations is present, one adds its normalized integrated absolute magnitude to this bound. This extension is used only on the separated cloud event in the companion; no generic stability claim for arbitrarily strong new forces is implied.

The finite Dyson SDE/noncollision convention is the established TRACE2486 §1; the cotangent matrix calculation, singular near-force control, and selection-independent estimate are proved here. Stationary CUE is a comparison ensemble, not the native kicked propagator.
