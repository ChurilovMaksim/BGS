# Fixed-profile overcrowding for Sine₂ and the exact moment threshold for count-word information

**Companion to BGS-TRACE-1880.** Independent scoped mathematical review and finite controls are separate. Mandatory integrated-head checks remain required.


Companion to BGS-TRACE-1880. Conditioning in this statement concerns the reference only; the fixed-map local information estimate is **not** known. In particular Sine₂'s own overcrowding asymptotic is not evidence that the actual spectrum satisfies any such tail.

**Uniform fixed-partition profile theorem.** Fix a bounded interval \(I=[0,b]\) and partition it into finitely many intervals of fixed positive lengths. Write \(w=(w_1,\ldots,w_L)\) for any specified integer count in every cell, \(k=\sum w_j\), \(q(w)\) for the corresponding probability under unit-intensity Sine₂. Uniformly over all such compositions, including ones supported in a single cell or with intermediate cells empty,
\[
 -\log q(w)=k^2\log k+O_I{}_{\!,\mathrm{partition}}(k^2),\qquad k\to\infty. \tag{7}
\]
The usual one-interval total-count leading coefficient is known, including at general beta: Holcomb–Valkó, [arXiv:1506.07117](https://arxiv.org/abs/1506.07117). Here we prove uniform control of **prescribed complete profiles**, rather than infer a lower bound for each profile from an estimate for their sum. The cells and their widths are fixed throughout (7). No priority claim is made.

**Proof.** Write \(M=k(k-1)/2\), \(G_k=\prod_{j=1}^{k-1}j!\), \(\Delta(x)=\prod_{i<j}(x_j-x_i)\). The continuous Gram determinant identity (expand the two determinants and permute the variables) is
\[
 \rho_k(x)=\det[K(x_i,x_j)]
  =\frac{1}{k!}\int_{[-1/2,1/2]^k}
      |\det[e^{2\pi i x_i y_j}]|^2\,dy.
\]
Use the normalized unitary HCIZ formula,
\[
 |\det[e^{2\pi i x_i y_j}]|
 =\frac{(2\pi)^M|\Delta(x)\Delta(y)|}{G_k}
 \left|\mathbb E_U e^{2\pi i\,\mathrm{Tr}(XUYU^*)}\right| ,
 \quad X=\mathrm{diag}(x),\ Y=\mathrm{diag}(y).
\]
See Colin McSwiggen, [arXiv:1806.11155, (1.3) and §4](https://arxiv.org/pdf/1806.11155#page=2) for the normalized identity and derivations. The imaginary parameter follows by analytic continuation in the scalar multiplying \(X\) (after clearing its Vandermonde factor). This is an integral identity for a Fourier minor of the **reference**, not randomization of the physical map. The modulus of the Haar factor is at most one. For \(x\in I^k,\ |y_j|\le1/2\), both Vandermondes are at most \(\max(1,b)^{M}\) (that for \(y\) is at most one). Since \(\log G_k=\sum_{d=1}^{k-1}(k-d)\log d=\frac12 k^2\log k+O(k^2)\), this gives a uniform \(\rho_k\le\exp(-k^2\log k+O_b(k^2))\). Finally \(q(w)\le\Pr(C_I\ge k)\le\mathbb E {C_I\choose k}=(1/k!)\int_{I^k}\rho_k\), giving the desired upper bound on probability.

For a matching lower bound one needs control of phase cancellation, not continuity of the determinant at a single frequency tuple. When \(k\ge2\), for independent normalized complex Haar \(U\),
\[
 \operatorname{Var}\mathrm{Tr}(XUYU^*)
  =\frac{\mathrm{Tr}(X-\bar x I)^2\,\mathrm{Tr}(Y-\bar y I)^2}{k^2-1}.
\]
Indeed subtract scalar parts. Each row of \(U\) has squared moduli with the uniform Dirichlet law on the simplex (normalize iid complex Gaussian coordinates). Their equal-index and distinct-index second moments are respectively \(2/[k(k+1)]\) and \(1/[k(k+1)]\), by elementary beta integrals. The real diagonals of \(UY_0U^*\) are exchangeable, sum to zero, have common variance \(\mathrm{Tr}(Y_0^2)/[k(k+1)]\), and their distinct covariance is minus this variance divided by \(k-1\). Summing against centered \(x_i\) gives the formula. Choose \(0<d=d_b<1/2\) sufficiently small independently of \(k\), for instance \(d=1/[20\pi(1+b)]\). For all \(y_i\in[0,d]\), \(\operatorname{Var}\le k^2b^2 d^2/(k^2-1)\); the centered real-part bound \(\cos t\ge1-t^2/2\) makes the Haar modulus at least \(1/2\).

Let \(a_*>0\) be the smallest cell width. If a cell must contain \(c\) points, place \(c\) ordered, disjoint subintervals about the fractions \(1/(c+1),\ldots,c/(c+1)\) of the cell, each of radius \(a_*/[8(k+1)]\). Any choices \(x_j\) in these ordered boxes have \(x_j-x_i\ge c_0(j-i)/k\) for \(c_0>0\) depending only on the partition (across adjacent cells the margins also add). Likewise restrict each \(y_j\) to successive, disjoint boxes in \([0,d]\) of width at least \(c_d/k\), separated so \(y_j-y_i\ge c'_d(j-i)/k\). Then \(\Delta(x)\ge(c_0/k)^M G_k\ge \exp(-C k^2)\) and the analogous bound holds for \(\Delta(y)\). The frequency volume \((c_d/k)^k\) and \(1/k!\) contribute only \(O(k\log k)\) to the logarithm. HCIZ and the Haar lower bound therefore give \(\rho_k(x)\ge \exp(-k^2\log k-Ck^2)\) uniformly on the ordered spatial product boxes.

To impose *exact counts with no other points in the whole window*, use the Janossy density \(j_k=\det(1-K_I)\det J_I(x_i,x_j)\), \(J_I=K_I(1-K_I)^{-1}\). The fixed determinant is positive and the pointwise matrices \(J_I[x]-K_I[x]\) are positive semidefinite by the kernel-section Gram argument in the main proof. Thus \(j_k(x)\ge\det(1-K_I)\rho_k(x)\). Integrating it over the \(k\) disjoint placement boxes (one point per box, no others) is a lower bound for \(q(w)\). Their volume again has logarithm \(O_{a_*}(k\log k)\). This proves (7) uniformly, without using an unconditioned total-count estimate in place of profile attainment.

**Exact consequence for the native information criterion.** The following are equivalent for arbitrary deterministic intensity-one circular spectra (hence are a legitimate proposed test for the native family):

1. On some dyadic refining, physically expanding schedule as in (2), \(D(P^c_{N,a_N,L_N}\|Q^c_{a_N,L_N})=o(R_N)\).
2. The random-origin fields converge weakly to Sine₂, and at every fixed bounded interval \(I\) the random variables \(C_I^2\log(2+C_I)\) under \(P_N\) are uniformly integrable.
3. On a sufficiently slow such schedule, the absolute count-word KL itself tends to zero.

The forward implication \(1\Rightarrow2\) is the binary projection, NA and overcrowding estimate (5) of the main proof. Testing integral \(b\) suffices for arbitrary bounded intervals by containment and stationarity. To prove \(2\Rightarrow3\), keep the grid fixed. No endpoint atoms gives coordinatewise convergence of all count-word probabilities. The reference has full support including the finitely many low-count words. By (7), every word satisfies \(-\log q(w)\le C_{a,L}(1+k^2\log(2+k))\). After truncating at total count \(K\), the finitely many terms \(p_N(w)\log(p_N(w)/q(w))\) converge to zero; on the complement use the upper bound \(p_N(w)(-\log q(w))\) and the stated uniform integrability. This proves \(D\to0\) at each fixed grid, even though the count alphabet is not finite. Diagonalize over grids as in the main proof. The last implication \(3\Rightarrow1\) is immediate. Thus one count statistic recovers weak *and* actual pair limits without silently equating weak Sine₂ with quadratic UI; it detects a precisely identified stronger tail class.

**Sharp negative control separating the pair target from count entropy.** Starting with any deterministic simple spectra with weak Sine₂ limit and locally uniformly integrable squared counts, replace \(k_N=\lfloor\sqrt{N/\log N}\rfloor\) labels by distinct points in one interval of length \(o(1)\), avoiding original labels. A compact window of fixed length \(b\) sees any changed point with probability at most \(2 b k_N/N\), hence the weak law persists. Removing points does not increase counts and the added cluster's local contribution \(Y_N\) satisfies \(\mathbb E Y_N^2\le (b+o(1))k_N^2/N=o(1)\); the modified quadratic counts remain UI. Hence its full compact pair tests and canonical \(8/3\) persist. But a unit window contains the entire cluster with probability \((1-o(1))/N\), so for every fixed \(K\) its \(C_1^2\log(2+C_1)1_{C_1>K}\) expectation has liminf at least \(1/2\). Condition 2, and therefore 1, fails. This concerns other deterministic spectra, not the actual map.

For existence of the starting arrays, use independent sine blocks as in the subcritical construction (block lengths of order \(\sqrt N\) suffice). The block interiors approximate each fixed finite family of bounded local tests in probability by independence, and the seam fraction tends to zero. Total count can be corrected with \(o_P(N)\) edits as there. For additions choose distinct sites from a translated unit grid, so each unit window gains at most two points. For a uniform origin, the uncorrected unit count, even across a seam, is dominated in third moment by the sum of two unit sine counts; its expected cubic moment is bounded uniformly in \(N\). The corrected conditional empirical cubic moment is likewise bounded in expectation. With probability at least \(1/2\) it is at most twice a fixed bound, while finitely many local test discrepancies meet any fixed tolerance with probability tending to one. Diagonalizing over a countable convergence-determining set of bounded local tests yields deterministic arrays simultaneously converging weakly with uniformly bounded cubic moment on unit windows. Stationarity and a unit-interval cover give quadratic UI on all bounded intervals.
