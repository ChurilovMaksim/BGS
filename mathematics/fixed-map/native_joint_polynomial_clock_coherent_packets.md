# Simultaneous high-rank native generator packets at genuinely different polynomial clocks, with exact multi-time isometries

Use the original fixed zero-twist $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, on $N=41^n$ and any actual full orthonormal $A_N$ eigenbasis $(e_i)$, with the TRACE1380 logarithmic horizon $L\asymp\log N$. Other dimensions are covered only conditional on that same prefix. Take any fixed number $s$ and degree bound $D$, and the independent-modulo-constants polynomial family $P_1,\ldots,P_s$ from the joint polynomial-clock theorem (reviewed source SHA 7c0f0ee1fdfee4a31f8549e0ce08dcc017e79723ccc093810daf0eff71176e61). The nonzero leading coefficient of $P_h=\sum_j h_jP_j$ satisfies $|\operatorname{lc}P_h|\le C L^\beta\|h\|_\infty$, fixed $0\le\beta<1$. Use its fixed $\kappa=(1-\beta)/(8(C_D+1))>0$. Let $d$ range uniformly over any consecutive integer window of length $B\ge L$; all bounds are uniform over its position. Set
\[
 M=\lfloor L^{\kappa/(8s)}\rfloor,\quad K=M,\quad r=\lfloor N/L^{3\kappa/4}\rfloor.
\]
For a density-one set of actual base clocks $d$, all but $o(N)$ of the physical generator basis vectors can be partitioned into disjoint coordinate packets $E$ of exactly rank $r$. Write $J_E:E\to\mathbb C^N$ for the original inclusion and $V_h=U_N^{P_h(d)}$, $h\in\mathbb Z^s$. The following properties are simultaneous for each surviving packet:

1. Measuring the joint genuine commuting spectral bins of $(V_{e_1^{\rm std}},\ldots,V_{e_s^{\rm std}})$ on the fixed $K^s$-cube grid of the torus, and retaining the classical bin and an arbitrary reference system, is $o(1)$ in trace norm from uniform bins independent of the reference. This holds for *every* density on $E\otimes R$, through $J_E$, irrespective of entanglement or dimension of $R$. The same packet works for every partition into a fixed or growing number $b=o(K)$ of axis-aligned half-open rectangles (with Haar masses for the comparison), not just grid-aligned rectangles. This is a true joint measurement on a common eigenangle, not an independence statement for the physical eigenvalue spectrum.
2. There is a single isometry $W_E:E\to\mathbb C^N$ making **all** the multivariate moments $W_E^* V_h W_E=0$ for $0<\|h\|_\infty\le M$ exactly zero, and
\[
 \left\|(x_t)_{t\in[0,M]^s}\longmapsto\sum_t V_t(W_E-J_E)x_t\right\|_{\ell^2(E)\to\mathbb C^N}=o(1).
\]
Consequently all $(M+1)^s r$ true time-logical coordinates are exactly isometric after the same preparation change, uniformly over superpositions and any reference. The joint bin statement also holds with the corrected preparation. No claim asserts jointly orthogonal corrected codes from different packets.

For example on one literal Heisenberg band $d\in[N,2N]$, the times can include $d,d^2,\ldots,d^s$ up to any fixed polynomial degree. The rank is a power-logarithmic fraction of the full physical dimension, not just individual input states. The proof does not pre-reweight each scalar row; the uncorrected classical-coordinate packet is directly repaired by a single noncommuting finite family. The single linear-stride theorem of the companion spectral author has a stronger nearly-logarithmic height; the new assertion here concerns simultaneous genuinely nonlinear independent clock axes, joint spectra, and large coherent packets. No Sine-two or deterministic fixed-pin result follows.

## Proof: scalar input and a single simultaneous paving

In the polynomial-clock theorem's proof, estimate (3) and its exponent budget apply uniformly to every $0<\|h\|_\infty\le3M$: indeed $3M\le2\lfloor L^{\kappa/(4s)}\rfloor$ eventually. Thus $\operatorname{avg}_{d,i}|\langle e_i,V_he_i\rangle|^2=O(L^{-\kappa})$. Cauchy and at most $O(M^s)=O(L^{\kappa/8})$ modes give
\[
 \operatorname{avg}_{d,i}\sum_{0<\|h\|_\infty\le3M}|\langle e_i,V_he_i\rangle|=O(L^{-3\kappa/8}).
\]
By Markov, all but $O(L^{-\kappa/8})$ of pairs have this sum at most $\delta=L^{-\kappa/4}$. Meanwhile the same joint polynomial-clock theorem gives unsmoothed hard-cube histogram chi-square, hence total variation, tending to zero at $K=\lfloor\sqrt{\lfloor L^{\kappa/(4s)}\rfloor}\rfloor$; this is exactly our $M$ by the integer-floor identity. By a diagonal choice of thresholds $\delta'\downarrow0$, all but $o(1)$ of pairs also satisfy that histogram TV bound $\delta'$. Taking a second Markov inequality gives almost every $d$ with $1-o(1)$ of rows simultaneously good for both statements. Fix one such $d$, denote those rows by $G$, and form the restriction of the actual $V_h$ and actual $K^s$ joint cube PVM projections $Q_a$ to the coordinate space $G$.

Remove the coordinate diagonal of each compressed matrix. Their operator norms are at most two, and Hermitian real and imaginary parts are also bounded. Include both signs of each part. There are $O_s(M^s)$ resulting zero-diagonal Hermitian matrices. Apply Ravichandran--Srivastava, *Asymptotically Optimal Multi-Paving*, arXiv:1706.03737v2, Theorem 1 (published IMRN 2021, 10908--10940, DOI:10.1093/imrn/rnz111). For $m$ zero-diagonal Hermitian contractions on a common coordinate space it gives a partition of the coordinates into at most $18m\eta^{-2}$ pieces with maximum eigenvalue less than $\eta$ for each compressed matrix. Both signs yield full norm, and both quadratures yield full complex norm. Choose $\eta=\epsilon/M^s$, $\epsilon=L^{-\kappa/16}$ (absorbing the fixed norm-two factor), so at most $C_s M^{3s}\epsilon^{-2}=O(L^{\kappa/2})$ initial coordinate pieces suffice. Subdivide each into packets of exact rank $r$, discarding its final remainder; total discarded is $O(L^{\kappa/2}r)=O(NL^{-\kappa/4})=o(N)$. This preserves every compression estimate. No cutoff on the spectra of $U_N$ is introduced.

Thus on each packet $E$, every original cube measurement matrix $A_a=J_E^*Q_aJ_E$ differs from its matrix of original row histogram weights by at most $C\epsilon/M^s$ in operator norm. For every $h$ with $0<\|h\|_\infty\le3M$ each compressed moment $C_h=J_E^*V_hJ_E$ has norm at most $C\epsilon/M^s+\delta$, since every individual good diagonal coefficient is at most $\delta$. The $h=0$ moment is already exactly $I$. Hence
\[
 \gamma=\sum_{\|h\|_\infty\le3M}\|C_h-1_{h=0}I\|\le C(\epsilon+M^s\delta)=o(1).                   \tag{1}
\]
This is the advantage of choosing a smaller power scale in the polynomial theorem: direct paving can use the summed maximum bound with no scalar preliminary repair.

## Complete joint measurement law

For a density $\rho$ on $E\otimes R$, write $p_{ia}$ for row histogram weights. The unnormalized reference output for bin $a$ is $\operatorname{Tr}_E[(A_a\otimes I_R)\rho]$. Replacing $A_a$ by its diagonal changes this output in norm by at most $\|A_a-\operatorname{diag}(p_{ia})\|$: test against any reference contraction and use $\|\rho\|_1=1$. The diagonal contributions are mixtures of positive reference blocks $\rho_{ii}$ with sum $\rho_R$, and their trace-norm error from uniform is at most $\sum_i\operatorname{Tr}\rho_{ii}\sum_a|p_{ia}-K^{-s}|\le2\delta'$. Summing the compression error over $K^s=M^s$ bins yields $C\epsilon+2\delta'=o(1)$. For any half-open rectangular partition with $b$ rectangles the cells whose closures meet a partition boundary number at most $C_s b K^{s-1}$. Their true probability (for any input) is at most $C_s b/K+o(1)$ and Haar volume at most $C_s b/K$. Coarsening other fine cells gives the exact label; redirecting the flagged cells changes the classical-reference state by at most twice their probability. This proves the claimed arbitrary rectangle partitions when $b=o(K)$.

## Exact multivariate noncommutative correction

The $V_h$ are the genuine commuting group representation of the additive lattice: $V_hV_u=V_{h+u}$ and $V_h^*=V_{-h}$. This identity follows directly from $P_{h+u}=P_h+P_u$, even if the sampled times are huge or negative. Let $Y=(Y_u)$ on $[-M,M]^s$, $Y_{-u}=Y_u^*$ and list norm $\|Y\|_1=\sum_u\|Y_u\|$. Put $X(Y)=\tfrac12\sum_u V_{-u}J_EY_u$. The required moment equations are
\[
 \Phi(Y)_h=(J_E+X)^*V_h(J_E+X)-1_{h=0}I=0,
 \qquad \|h\|_\infty\le M.
\]
The constant term has list norm at most $\gamma$. The linear part is $\tfrac12\sum_u(C_{h-u}Y_u+Y_u C_{h-u})$ by reindexing the adjoint half; the identity contribution is exactly $Y_h$. Its residual has list norm at most $\gamma\|Y\|_1$ after summing in $h$ at fixed $u$. The quadratic part is $\tfrac14\sum_{u,v}Y_u^*C_{h+u-v}Y_v$; for each $u,v$ the translated subsum of $C$ lies in $[-3M,3M]^s$ and sums in norm to at most $1+\gamma$. Hence
\[
 \|Q(Y)-Q(Y')\|_1\le (1+\gamma)(\|Y\|_1+\|Y'\|_1)\|Y-Y'\|_1/4.
\]
A contraction on the symmetry-preserving closed ball $\|Y\|_1\le2\gamma$ (small $\gamma$) is obtained by subtracting constant, linear residual and quadratic part; its Lipschitz bound is $\gamma+(1+\gamma)\gamma<1/2$. Its fixed point yields $W_E=J_E+X(Y)$ satisfying all exact equations, including isometry at zero. This argument is the multivariate version of the independently reviewed stride-packet correction; no new dependence on the number of frequencies arises because the sums are translated over the genuine additive grid.

The extended synthesis map for $V_kJ_E$, $k\in[-M,2M]^s$, has norm at most $\sqrt{1+\gamma}$ by the block Schur bound using (1) on its differences. The change of synthesis for times $t\in[0,M]^s$ is precisely this extended synthesis acting on the vector convolution $x\mapsto(\tfrac12\sum_uY_ux_{k+u})_k$, where $x$ is extended by zero. Its $\ell^2(E)$ norm is at most $\|Y\|_1\|x\|_2/2$ by the triangle inequality and translation isometries. Thus the original inclusion, not a rowwise reweighted intermediate, is within $O(\gamma)$ on every coherent time-logical superposition of the exact corrected isometry. The exact zero nontrivial moments give isometry of that new joint synthesis. Tensoring with an ancillary identity preserves all operator norms, and $\|W_E-J_E\|=o(1)$ implies trace-distance difference of prepared states at most $2\|W_E-J_E\|$, preserved under the joint measurement. This proves the result with a common preparation.

The full code dimension is less than $N$ for large $N$ by the rank/exponent choices. The true eigenangle-to-joint-phase map is a one-dimensional map from the original circle, and a finite spectrum yields an atomic joint measure. Neither continuous-resolution TV nor fine local level repulsion of the unpowered spectrum is asserted. The actual unmarked scalar energy and signed remainder remain open.
