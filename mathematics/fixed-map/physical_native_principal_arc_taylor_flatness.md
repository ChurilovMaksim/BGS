# Finite physical seam arcs: a linear-order flatness theorem

**BGS-TRACE-499 (scoped).**

Let `Phi_l(t_1,...,t_l)` be the principal (unwrapped) physical Dirichlet arc channel defined in the [arc-echo theorem](physical_native_mixed_dirichlet_arc_echo.md), now giving its edge kicks separate real parameters. Each Fourier representative is still an actual unitary, so this channel is unital and trace preserving for every real parameter vector. Let D be the completely depolarizing channel, D(X)=(Tr X)I/N. Let lambda=3+2 sqrt(2), H=ceil(log_lambda(16N))+2, and define
\[
   h=1+\min\{\lfloor (N-1)/72\rfloor,\;\lfloor(\ell-2H-4)/51\rfloor\}.
\]
Suppose the second floor is nonnegative. At zero kick Phi_l=D. Every positive total-degree Taylor coefficient below h vanishes exactly. For a common complex parameter t the continued channel therefore obeys, in diamond norm,
\[
   \|\Phi_\ell(t)-\mathcal D\|_\diamond
       \le \sum_{k\ge h}\frac{x^k}{k!},\quad x=2NG\ell |t|,
       \qquad G=\sum_n |\widehat g_n|<2.
\]
If x/h≤1/4 this is at most 2(e/4)^h. The positive-order cutoff is conservative: the (N-1)/72 constraint can be dropped for the unwrapped channel using the all-history Fourier selection, but is kept here so all claimed Taylor coefficients involve only unaliased physical forces. The independently proved real-parameter alias correction transfers the channel estimate to the actual principal coordinate-shadow bin with its separate exponentially small error. This gives geometric finite Heisenberg-band mixing under the displayed scale condition; it does not give depolarization in the literal fixed-coupling N→∞ limit or estimate nonprincipal arcs.

## Proof: an integer reset edge selected before summing the histories

Fix a Taylor multi-index k_j of total order k, with t_j shared between the two colors. In all histories in this coefficient, the centered signed force in interior slot i is a specific predicted integer H_i from the adjacent ordered insertions (choose a common sign for the tridiagonal equation). A mode has absolute row coefficient |4p-3q|≤36 and absolute column coefficient |q|≤1. Therefore |H_i|≤w_i=36 k_i+k_{i+1}, and the sum of w_i is at most 37 k. The imposed order cutoff implies no centered alias. For canonical integer boundary differences A,B, the principal label is exactly the existence of the unique integer solution d with those endpoints and the exact forced Dirichlet equation. This follows directly by subtracting the affine zero-force interpolant and the real Green inverse from the actual position-difference word, as in the Dirichlet label identity. A lift satisfying the integer equation is automatically congruent to that history’s difference labels precisely when the principal character selector is one.

Write G_l for the positive Dirichlet inverse of 6I-S-S^{-1}. If u_0=0, u_1=1, u_{j+1}=6u_j-u_{j-1}, the absolute value of each lifted difference is bounded by the deterministic envelope
\[
   J_i=(G_\ell w)_i+(N-1)(u_{\ell-i}+u_i)/u_\ell.
\]
The column sums of G_l are at most 1/4 by its positive Neumann series and symmetry. At the sites H≤i≤ell-H, the harmonic boundary term is below 1/4 by affine hyperbolic decay. Thus at most (37/3)k trimmed sites can have J_i≥1. A four-consecutive-site patch in the trimmed interval with J_i<1 exists as soon as its length exceeds 4(37/3)k+3: otherwise each four-site block contains a bad site. The bound ell-2H-4≥51k suffices. The four lifted differences on this patch must be exactly zero. Use its middle edge j→j+1 as a reset. This edge has k_{j+1}=0, since w_{j+1}≥36k_{j+1}, the diagonal Green is at least 1/6 and J_{j+1}<1. The cut depends on the multi-index but not on the insertion modes or endpoint labels.

Conversely, an integer principal lift on each of the two remaining subarcs, with the new cut differences d_j=d_{j+1}=0, obeys the same majorant J on its own sites. Restriction to a subinterval decreases the positive Dirichlet Green, by its nonnegative path expansion, and decreases the original harmonic endpoint allowance by the maximum principle. In particular both neighboring interior differences must be zero. Sewing the two subarc lifts across the bare middle edge therefore preserves the full forced equations at both new endpoints; conversely restriction of any global principal lift gives those two subarc lifts. This is a true bijection of the retained histories with matching endpoints, including their ordinary complex matrix weights. The middle bare factor on the two equal-position endpoints is |M_N(x,y)|^2=1/N. It therefore implements D, not a phase-averaged surrogate. The original chosen multi-index coefficient is exactly that of
\[
      \Phi_{\rm right}\circ\mathcal D\circ\Phi_{\rm left}=\mathcal D.
\]
The identity holds for all real independent parameters because both principal subarc maps are unital and trace preserving. Thus every such positive Taylor coefficient vanishes, and the zero coefficient is D by the same argument (or the bare endpoint theorem).

Extend each edge by X↦exp(iNt_j A)X exp(−iNt_j A), not by conjugating a complex parameter. The diamond norm of its generator is at most 2NG, where translated trigonometric Weyl factors all have norm one. The total degree-k coefficient on the diagonal t_j=t is bounded by (2NG ell)^k/k! in the product and in its finite average. Summing from h proves the norm estimate. The real-parameter error to the actual shadow is the alias estimate of the preceding theorem, which is not an assertion of exact equality at all orders.
