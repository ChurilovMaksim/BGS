# Actual boundary Abel pair transfer by signed deletion of every small original Eulerian component

**Native scope.** Use the literal physical U_N along all odd dimensions, the exact complete-edge graph coefficient and compression-completed inclusion-exclusion of source c88c21662a80dc811cb13eef25b85494f5e130b93953fae05ca8f5c8bf5132af, and the actual uniform all-power entrywise and trace estimates of `fixed_power_plane_comb_flatness.md` (SHA 6aec282e66796fde647a0751f005397d9c98cd944d13ed1704c5ef5bb2a957fd; C_0=200) and TRACE113 `fixed_kick_uniform_trace_bound.md` (SHA 6617622fa390938539a9cd4e86fce35d8949a55a6ddb5d9bb22ff63fdc51497b; |p_m|<=C beta^m, beta>1). These have a common sufficiently-large odd N threshold independent of each positive power m. We establish actual deletion at the **zero-contrast pair derivative** of *every* original small connected component, including sparse components. There is no modification of the coefficients of the surviving large original components. This result is independent of positive-contrast Cauchy transfer, pair-energy boundedness, or pair uniform integrability. No value of the surviving giant-support sum is claimed.

Fix s>0, 0<kappa<1/2, A=exp(-s/N), T(v)=exp(v/N), C(v)=A T(v), and

\[
 F_Q(v,z)=\frac{\det(I-C(v)zQ)}{\det(I-AzQ)},\qquad
 L_N(s)=N^{-2}\sum_{m\ge1}A^{2m}|p_m|^2.
\]

Let K_N=floor(kappa log N/loglog N) for large N. Define F^big_N(v,z) by removing from the original full exact complete-edge graph expansion all connected components on <=K_N position labels, irrespective of total edge multiplicity, then using the exact compression-completed formula for this trimmed analytic function. At finite N put D(v)=e^(-v) E_origin |F_U(v,z)|² and D_big(v) likewise with F^big_N, for real v near zero. We prove

\[
 \boxed{\big|L_N(s)-\tfrac12(D_{\rm big}''(0)-1)\big|\le N^{-1/2+\kappa+o(1)}+N^{-1+2\kappa+o(1)}=o(1).}\tag{1}
\]

Equivalently L_N(s) is unchanged up to o(1) by retaining only graph components supported on >K_N labels in this exact original representation, at the pair derivative. All errors are for fixed s and actual original phase; no independent phases or phase-average surrogate is used.

## 1. Exact derivative of graph deletion at the boundary

For labeled connected Eulerian M with k positive row sums n_i and total m, the complete-edge coefficient is

\[
 a_{M,N}(v)=A^m c(M)\det(I-T(v)P_M),\quad c(M)=\frac{\prod_i n_i!}{\prod_{ij}m_{ij}!},\quad (P_M)_{ij}=m_{ij}/n_i .
\]

It multiplies z^m times the product of U edge entries. P_M is row-stochastic, hence has an eigenvalue 1 and every eigenvalue in the closed disk. Therefore a_M(0)=0, and, factoring that eigenvalue out of the characteristic determinant (with algebraic multiplicity, irrespective of diagonalizability),

\[
 |a'_{M,N}(0)|\le N^{-1} A^m 2^{k-1} c(M).\tag{2}
\]

The derivative is zero if there is another unit eigenvalue 1; (2) still holds. Let b_S(v,z) be the complete sum of connected graph activities on each fixed bad support S. The small-support positive cycle majorant (6) of the original source applies on a radius R>1 and in a sufficiently small complex v-neighborhood of zero: for |v| bounded and Re v<s, both source moduli are at most one, and |A^d-C(v)^d|/d<=C/N by the finite geometric factor (fixed v bound). With k<=K_N, the absolute entrywise row sum q=Lk/sqrt N<1/2 for all large N. Thus the small-support b_S are analytic in that neighborhood and on |z|<=1 (indeed beyond). The inclusion-exclusion identity proves analytic F^big_N there using finitely many compression functions, with exactly the specified retained formal coefficients. There is no absolute convergence assumption for the giant graph expansion itself at |z|=1.

At v=0 every b_S(0,z)=0 and every F_Q(0,z)=1, even for nonnormal principal compressions. Hence, differentiating the finite compression formula, every family containing two or more bad components vanishes, and the single-family derivative of its completing compression vanishes as well. Exactly,

\[
 \partial_v(F_U-F^{{\rm big}}_N)(0,z)=\sum_{1\le |S|\le K_N} b'_S(0,z)=:B_N(z).\tag{3}
\]

We bound the ordinary coefficient l¹ norm ||B_N||_1=sum_m |[z^m]B_N| after the signed position sum for sparse components.

## 2. All-edge-density deep components: absolute derivative sum

The derivative at v=0 of the full small-support cycle exponential is simply its logarithm derivative, since its constant-in-v value is one. The logarithm is sum_{m>=1}(A^m-C(v)^m) z^m Tr Q^m/m. At zero its derivative is -N^-1 sum_{m>=1}A^m z^m Tr Q^m. Coefficientwise in the formal edge variables this means the absolute sum of differentiated connected coefficients with exactly m edges on S is bounded by the positive cycle weight

\[
 N^{-1}A^m\operatorname{Tr}(|U_S|^{[m]})\le (k/N) q^m,
 \qquad q=Lk/\sqrt N,
\]

where |U_S| is entrywise modulus, its power is ordinary matrix power, and allowing smaller supports inside S only increases the bound. There are no disconnected derivative coefficients (each component itself has zero value at v=0). Summing m>=2k−1 gives at most (k/N)q^(2k−1)/(1−q). Summing supports using binom(N,k)<=(eN/k)^k yields

\[
 \|B_N^{\rm dense}\|_1\le C\sum_{k=1}^{K_N}(k/N)(eN/k)^k(Lk/\sqrt N)^{2k-1}
 \le N^{-1/2+\kappa+o(1)}.\tag{4}
\]

The powers of N are -1/2 and powers of k are k in each summand, exactly as in the earlier dense deletion proof. This includes every singleton, with unbounded edge multiplicity, and the tail bound concerns all m.

## 3. Unrestricted weighted-graph contraction, including quotient graphs

Let G be any finite connected Eulerian directed multigraph with positive degrees, m edges, and each edge carrying a positive integer clock length. Write M_total for the sum of those lengths (initially M_total=m). For each assignment of all graph vertices to arbitrary physical labels, including coincidences, multiply the corresponding entries of U raised to the indicated edge powers, and sum over all assignments. This unrestricted signed sum has modulus <=C D^M_total, with fixed D>=max(200,beta,1), by the following direct contraction.

Whenever a vertex v has degree one (indegree=outdegree=1, with multiplicities), its two incident edges cannot be a self-loop unless it is the entire connected one-vertex graph. Otherwise sum its label exactly. Two incident edges with clock lengths r,t concatenate into one directed edge, of clock length r+t, by exact U^r U^t=U^(r+t). This includes coinciding predecessor/successor vertices, yielding a loop in that case. The connected Eulerian property on remaining vertices and all their degrees are preserved. The total clock M_total is unchanged. Iterate while such a vertex exists, except a solitary loop at the only vertex. If all vertices form a degree-one directed cycle, the final result is directly p_(M_total) (including the one-loop case), bounded by TRACE113. In every other case the process ends with a nonempty connected core on k' vertices, each indegree=outdegree>=2, so m'>=2k' remaining edges (loops and multiplicities included). By actual entrywise all-power flatness, the product is bounded in modulus by 200^M_total N^(-m'/2) per assignment. There are N^k' unrestricted assignments. Thus the full signed sum is bounded by 200^M_total, proving the claim in all cases. These contractions are unmarked and use no completion-kernel approximation; this is precisely where (3), specific to zero contrast, is indispensable.

For an abstract labeled connected Eulerian M on k vertices and m ordinary edges, now impose **all distinct labels**. The partition-lattice inclusion-exclusion identity says the distinct-label sum equals sum over partitions pi of [k] of mu(pi) times the unrestricted sum for the quotient M/pi, where mu(pi)=product over blocks B of (-1)^(|B|−1)(|B|−1)!. Indeed for each original assignment whose equality partition is rho, the sum over pi refining rho is one for rho discrete and zero otherwise, by the cycle-sign sum of permutations within each block of rho. Each quotient remains connected Eulerian with positive degrees and total m (loops created by identifications are allowed). Therefore the unrestricted estimate proves

\[
 \big|\sum_{\text{distinct labels }i_1,\ldots,i_k}\prod_{r,t}U_{i_r i_t}^{m_{rt}}\big|\le C D^m\sum_\pi|\mu(\pi)|= C k! D^m.\tag{5}
\]

The last equality counts permutations of [k] by their cycle partitions: there are product_B (|B|−1)! permutations with exactly those cycle supports. This identity is used before absolute estimates on M, so the signed cancellation includes all repeated-edge and loop quotient strata.

## 4. Sparse signed derivative sum, including all fixed critical types

For size k use all abstract labeled matrices M and all distinct position tuples and divide by k!: each physical graph has one abstract matrix for each of its k! labelings, irrespective of automorphisms. This cancels the exact k! from (5). For any m, the combinatorial coefficient sum is bounded by

\[
 \sum_{\substack{M\ {\rm connected,Eulerian}\\ n_i>0,\ \sum n_i=m}}c(M)
 \le \sum_{n_1+\cdots+n_k=m,\ n_i>0}\prod_i\left(\sum_{\sum_j m_{ij}=n_i}\frac{n_i!}{\prod_j m_{ij}!}\right)
 =\binom{m-1}{k-1}k^m\le2^m k^m.\tag{6}
\]

The right side only discards restrictions, so row multinomial theorem proves it. Combining (2), (5), (6), and A^m<=1, then summing the remaining sparse and critical range k<=m<=2k−2 (k>=2), gives

\[
 \|B_N^{\rm sparse}\|_1\le (C/N)\sum_{2\le k\le K_N}\sum_{k\le m\le2k-2}2^{k-1}(2Dk)^m
 \le N^{-1+2\kappa+o(1)}.\tag{7}
\]

In the last inequality log of each numerator term is <=2K_N log K_N+O(K_N)=(2kappa+o(1))log N, and the count of terms is N^{o(1)}. This includes all fixed critical graphs as well as strictly sparse graphs. In particular no flatness of arbitrary weighted matrix products, no averaged finite-feature approximation with growing size, and no small-contrast derivative limit from an interior estimate is used.

## 5. Exact passage to the actual Abel energy without pair UI

Since F_U(0,z)=F^big_N(0,z)=1 and both functions have constant z coefficient one identically in v, all v derivatives of positive order have zero origin mean. Direct finite-N differentiation at real v=0 gives

\[
 D''(0)=1+2\,\|\partial_v F_U(0,\cdot)\|_{L^2}^2=1+2L_N(s),
 \qquad D_{\rm big}''(0)=1+2\,\|\partial_v F^big_N(0,\cdot)\|_{L^2}^2.
\]

Here \([z^m]\partial_v F_U(0,z)=-N^{-1}A^m p_m\), of modulus at most A^m<=1 exactly by unitarity. Thus, writing b_m=[z^m]B_N, the inner-product difference is controlled coefficientwise, not by an uncontrolled global L² norm:

\[
 |L_N(s)-\tfrac12(D_{\rm big}''(0)-1)|\le2\sum_m|b_m|+\sum_m|b_m|^2\le2\|B_N\|_1+\|B_N\|_1^2.
\]

Apply (4),(7), proving (1). For each fixed s this rate is actual; the corresponding normalized Fourier coefficients of the pair derivative are changed by an o(1) l¹ amount. As an optional stronger-cutoff but altered representation, the original short-cycle log deletion at H=floor(c log N) with c log beta<1 removes at this derivative exactly the m<=H true p_m with total l¹ O(beta^H/N)=o(1). Then every remaining component has >=H+1 edges; deleting all supports k<=H/(2+eta) by the same positive derivative tail as in (4) costs exp(−c' log²N). This latter route changes giant graph weights in the full v-dependent ratio, unlike (1); neither route computes the surviving giant Abel pair contribution. In particular the CUE value (1−exp(−2s))/(4s²), J2, and Sine₂ remain unproved.
