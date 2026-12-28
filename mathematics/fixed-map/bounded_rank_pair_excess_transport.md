# Bounded rank transports the entire pair excess, including the canonical scalar

**Companion to TRACE-2025.** Let $U_N,V_N$ be unitaries of the same dimension, with $\operatorname{rank}(V_N-U_N)\le r$. Count all labels with their multiplicities on the length-$N$ unfolded circle; denote their period measures by $\mu_U,\mu_V$ (one period, mass $N$ each). For every complex $k\in W^{1,1}(\mathbb R)$ take its continuous representative, periodize it as $k_N(x)=\sum_{j\in\mathbb Z}k(x+jN)$, and define the full pair readout including the diagonal by
$$
   \Gamma_U(k)=\frac1N\int\!\!\int k_N(x-y)\,d\mu_U(x)d\mu_U(y).
$$
All results here also apply to the factorial pair readout, since its removed diagonal $k_N(0)$ is identical for the two spectra.

* **Unconditional absolute bound:** $|\Gamma_V(k)-\Gamma_U(k)|\le r\|k'\|_1$ at every dimension. It does not involve the size of either pair energy. The order $r$ cannot be reduced in general even for simple spectra and the project's precise scalar.
* **Common-limit cancellation:** If $r$ stays fixed and both spectra converge weakly under their uniform origin to the **same** stationary point-process law of intensity exactly one, then $\Gamma_V(k)-\Gamma_U(k)\to0$ for every such $k$. No second-moment bound or uniform integrability of local count squares, even in the limiting process, is required. This is convergence of a signed difference against each fixed regular kernel, **not** total-variation convergence of pair measures or an estimate against arbitrary discontinuous or $N$-dependent tests.
* **Literal consequence:** In the setting of TRACE-2025, if the original pinned unmarked weak sine law holds, then uniformly over all moving fixed-aperture rotations $B\in U(r)$,
$$
            V_N(D_E(B)U_N)-V_N(U_N)\longrightarrow0 .
$$
Thus the simultaneous assertion of pinned weak Sine$_2$ and the scalar limit $8/3$ is equivalent, for one almost surely frozen physical aperture, to independently Gaussian-matrix-marked sine and the same scalar limit at **one moving boundary** $B_N$. This is an absolute $o(1)$ difference, even if neither scalar is bounded when only the weak law is assumed. The common value $8/3$ is not deduced from weak convergence. No growing-rank uniform $o(1)$ is asserted.

## Proof of the unconditional bound

Write $V U^*$ as a product of at most $r$ rank-one phase rotations: it is unitary and diagonalizable, and the number of its eigenvalues different from $1$, with multiplicity, is $\operatorname{rank}(V-U)$. For each factor the number of eigenangles in a half-open circular interval changes by at most one. For clarity decompose relative to the port into its cyclic subspace, where the active poles are simple with positive residues, and its orthogonal complement, on which the operation leaves the spectrum untouched. For a nonidentity phase $e^{2\pi i s}$ with $0<s<1$, the active new points satisfy the cotangent equation $\sum_j w_j\cot(\pi(t-\theta_j))=\cot(\pi s)$ in turns, with exactly one solution in each cyclic open gap by strict decrease and the pole limits. This also handles a single active pole with one full-turn gap. The difference of the two active counting staircases is a step function taking two neighboring integer values, giving the interval discrepancy at most one, including endpoints with the same half-open convention. Static multiplicities add identically. Telescoping the factors gives discrepancy at most $r$ for **every** arc, as in [TRACE-1884 §1](native_rank_budget_transport.md). In particular the periodic primitive of $d\mu_V-d\mu_U$ has oscillation at most $r$, since the difference of its values at any two cuts is a directed half-open interval discrepancy. Subtract the midpoint of its range to bound its absolute value by $r/2$; this centering does not change its distributional derivative.

For $f\in W^{1,1}(\mathbb R)$ write $A_U^f(X)=\int f_N(X-y)d\mu_U(y)$. The periodization is absolutely convergent and continuous (the sum of unit-bin suprema is at most $\|f\|_1+\|f'\|_1$), its derivative exists in $L^1$ with period integral of the absolute derivative at most $\|f'\|_1$. Periodic integration by parts against the centered primitive gives
$$
             \sup_X|A_V^f(X)-A_U^f(X)|\le(r/2)\|f'\|_1 .
\tag{7}
$$
Replace $k$ by its even part without changing either ordered-pair readout or increasing $\|k'\|_1$. By symmetry their difference is $N^{-1}\int (A_V^k-A_U^k)\,d(\mu_V+\mu_U)$. This proves the unconditional bound, with no background regularity condition on either array.

## Why first-moment convergence suffices for a difference of quadratic tests

For $f,g\in W^{1,1}$ and $\widetilde g(x)=\overline{g(-x)}$, circular convolution or direct period integration gives $\mathbb E_X[A_U^f(X)\overline{A_U^g(X)}]=\Gamma_U(f*\widetilde g)$ (the ordered difference measure is symmetric). Use the **same origin** in comparing the two matrices. If both unweighted weak laws tend to the common limit of intensity one, each finite vector of $A_U^f$, and separately of $A_V^f$, converges in law to the same vector of corresponding linear statistics. Compactly supported continuous truncations follow by vague convergence; the errors in mean are bounded by the omitted scalar $L^1$ tails by exact first intensity, including at the limit. The nonnegative analogous linear statistics of $|f|$ also converge in distribution and have mean exactly $\|f\|_1$ before and after the limit. Hence they are uniformly integrable. This first-moment saturation is why convergence to a process of lower intensity would not do.

Using (7), the absolute difference of the two complex products is bounded by
$$
      (r/2)\big(\|f'\|_1 |A_V^g|+\|g'\|_1 |A_U^f|\big).
\tag{8}
$$
The right side is uniformly integrable at fixed $r$. Extract a joint subsequential limit of both finite field vectors by tightness; their two marginal laws agree. In the limit each real part of the product difference is integrable by (8), as is its imaginary counterpart. Its mean is zero even if the separate products are not integrable: clip the same real observable from each marginal to $[-M,M]$. Their clipped means agree; the difference is bounded by the absolute difference of the incoming real observables, so dominated convergence applies to the difference as $M\to\infty$. Do likewise for the imaginary part. By continuity of the product and uniform integrability of its **difference**, the finite means of the differences tend to zero along this subsequence, hence along the full sequence. This proves cancellation for $k=f*\widetilde g$. For any $k\in W^{1,1}$ use $f=k$ and a smooth, real, even compactly supported unit-mass approximate identity $g_\epsilon$. Then $\|(k-k*g_\epsilon)'\|_1\to0$. Apply the unconditional bound to the remainder and send $\epsilon\downarrow0$ after $N\to\infty$.

## Exact canonical normalization and its sharp-order countertest

With $\widehat f(t)=\int f(x)e^{-2\pi i t x}\,dx$, let
$$
 \psi(x)=e^{3\pi i x}
      \left(\frac{\sin(\pi x/4)}{\pi x/4}\right)^2,\qquad
 \widehat\psi(t)=4(1-4|t-3/2|)_+=\sqrt{w(t)} .
$$
Indeed the unmodulated transform is the convolution of $4\mathbf1_{[-1/8,1/8]}$ with itself, and modulation translates frequency by $3/2$. Both $\psi$ and $\psi'$ are $O((1+|x|)^{-2})$ and $\|\psi\|_1=4$. Thus $k=\psi*\widetilde\psi\in W^{1,1}$, $\|k'\|_1\le\|\psi'\|_1\|\psi\|_1$ and $\widehat k=w$. The coefficients of the periodic filter give exactly
$$
 \Gamma_U(k)=\mathbb E_X|A_U^\psi(X)|^2
  =N^{-2}\sum_{m\in\mathbb Z} |\widehat\psi(m/N)|^2
        |\operatorname{Tr}U^m|^2=V_N(U),
$$
since $w$ is supported at positive frequency. This is the [TRACE-1004 filter identity](weak_sine2_fixed_grid_energy_defect.md); its absolute cross-spectrum cancellation is the new conclusion. TRACE-2025 gives the identical weak sine marginals needed to apply (8) to $U_N$ and each $D_E(B_N)U_N$, of rank discrepancy at most $r$. Sequence selection gives uniformity. For the converse at a single boundary, the marked implication first yields the weak sine law at all boundaries, and then the same absolute scalar difference applies in reverse.

Finally take any $1\le r_N=o(N)$, $U=I$ and $V$ diagonal with $r_N$ entries $-1$ and the rest $1$. Exactly
$$
  V_N(U)-V_N(V)
   =4r_N(1-r_N/N)\,\frac1N\sum_{m\ {\rm odd}}w(m/N)
   =(16/3+o(1))r_N ,
$$
since the last normalized sum tends to $\tfrac12\int w=4/3$. For simple examples replace $I$ by the diagonal $e^{2\pi i j/N^4}$ for $1\le j\le N$ and keep the same sign factor. Both spectra are now simple for all sufficiently large $N$ and the rank difference is unchanged. For $m$ in the support, the change in each trace relative to its two-sign reference is at most $2\pi m\sum_{j=1}^N j/N^4=O(N^{-1})$. As each trace is at most $N$, each scalar changes by $O(N^{-1})$. These arrays lose intensity at the weak origin limit; they demonstrate the scale of the unconditional estimate, not a counterexample to its common-unit-intensity improvement and not a model for the native spectrum.

**Verification scope.** The finite control checks count oscillation with inactive multiplicities and branch cuts, exact rational canonical two-sign energies and the sharp limiting coefficient, and tests why individual quadratic uniform integrability need not follow from a well-behaved difference. Lean covers only its specified finite rational identities; neither check establishes the asymptotic native weak law.
