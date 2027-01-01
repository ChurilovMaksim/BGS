# Independent audit of all-permutation cyclic relative Dolbeault determinants

**Verdict:** analytic PASS for the stated fixed-rank smooth acyclic-twist identities. The actual scalar additive curvature modifies heat integrands and cannot be dropped. Generic anisotropic finite-\(p\) native indecomposability is established in the separate source native_generic_anisotropic_holomorphic_stability.md, which is stronger than an unspecified nearby connection perturbation. No uniform signed heat/anti-root comparison is supplied here.

Reviewed source: ../root_chiral/general_elliptic_cyclic_flat_twist_determinant_winding_law.md (exact source at the time of this audit; hash separately recorded). Primary Atiyah 1957 Lemma 22 on PDF p.26/printed p.439 was inspected in the exact primary PDF, SHA256 5ff77d41986ad395e13fb8bd559f02821a7c10d490cac3c248831445f61ee3e8. The sum of \(N^2\) distinct \(N\)-torsion lines is exactly the decomposition there under indecomposable coprime hypotheses.

## Relative metric variation

Fix two unitary flat twists of one holomorphic bundle \(G\), acyclic for its Dolbeault differential \(D\). Their cohomology does not change under a metric path. Let \(P\) be a finite-order holomorphic automorphism commuting with differential and unitary in each metric. The path may be chosen by convex interpolation of the two \(P\)-invariant smooth Hermitian metrics. With the base metric fixed, degree-zero and degree-one insertion matrices \(B_i=h_i^{-1}\dot h_i\) commute with \(P\) and are zeroth-order smooth endomorphisms. The adjoint satisfies
\[
  \dot D^*=-B_0D^*+D^*B_1,\qquad
  \dot L_0=-B_0L_0+D^*B_1D.
\]
Use \(D e^{-tD^*D}=e^{-tDD^*}D\), valid on the Sobolev domains and extended by smoothing, then trace cyclicity to obtain
\[
 \operatorname{Tr}(P\dot L_0e^{-tL_0})
 =\partial_t\big(\operatorname{Tr}(PB_0e^{-tL_0})-
                         \operatorname{Tr}(PB_1e^{-tL_1})\big).
\]
The two twist insertions have identical local smooth symbols and metrics in local unitary flat frames; at fixed rank all heat expansion coefficients coincide. Their difference \(J(t)\) on the right before differentiation is therefore \(O_M(t^M)\) for every \(M\) near zero. All eigenvalues in both acyclic complexes are positive, and the smooth compact metric path preserves a uniform positive lower bound at fixed rank by equivalence of Hilbert norms and minmax; thus \(J(t)\) decays exponentially at infinity. The relative zeta derivative is
\[
 \dot\zeta_{P,\chi}(s)-\dot\zeta_{P,\chi'}(s)
 =-\frac{1}{\Gamma(s)}\int_0^\infty t^s J'(t)dt
 =\frac{s}{\Gamma(s)}\int_0^\infty t^{s-1}J(t)dt.
\]
The integral is entire and \(s/\Gamma(s)=O(s^2)\); its \(s\)-derivative at zero is zero. This proves relative logdet invariance. No separate absolute determinant invariance has been asserted. Nonacyclic twists may have an additional large-time insertion: the same proof does not give a primed determinant identity there.

For a complex permutation with roots of unity, decompose into its eigenspaces (each smoothly invariant, holomorphically invariant and mutually orthogonal under invariant metrics) or keep the bounded insertion \(P\) in the heat trace. Both give the same linear weighted zeta derivative.

## Finite torsion counting and scalar determinant

Reference flat metrics on the torsion lines give an orthogonal splitting, with tensor permutation invariant by construction, so the prior relative-metric formula transfers its nonconstant twist dependence to the actual metric. A cycle assignment with lengths \(\ell_1,\ldots,\ell_c\) gives scalar twist shift \(\sum_j\ell_j a_j\). Nonconstant Fourier coefficient shifts multiply by the corresponding character, with each finite sum \(N^2\) exactly on \(N\mid\ell_j b\), and zero otherwise. The map to \(N\)-torsion characters has image \(g_\pi X^\wedge[N]\) and fibre size \(N^{2(c-1)}g_\pi^2\); sign reversal of the target does not alter this subgroup. Hence the exact root formulas (1) and (2) are valid for all permutations at fixed dimension. In particular for odd \(N\), Sym²F and Λ²F differ holomorphically by F: unequal pairs contribute equally to both, diagonal pairs are the line squares, and doubling permutes the odd torsion group.

The scalar Laplacian Mellin normalization was checked independently. On a flat torus of area \(A\), any common \(\bar\partial\)-normalization multiplies the dual quadratic form by some \(q>0\). Its b-th twist coefficient of the scalar heat trace is \(A(4\pi q t)^{-1}e^{-|b|_g^2/(4qt)}\) by ordinary Poisson summation on the dual lattice. For \(b\ne0\) the local counterterm is constant in the twist and disappears. At large \(t\), the absolute twist-averaged scalar heat trace is exactly \(A/(4\pi q t)\), sufficient for integrability in \(dt/t\); at small \(t\) the nonzero-winding Gaussian sum is exponentially small, after removing the zero term. Thus
\[
  -\frac{A}{4\pi q}\int_0^\infty t^{-2} e^{-|b|_g^2/(4qt)}dt
  =-\frac{A}{\pi |b|_g^2}.
\]
The scalar logdet is locally an integrable logarithmic singularity at the trivial twist, and adding a twist-independent metric constant preserves integrability. This verifies the root normalization; in winding coordinates \(x\) on the native unit lattice, \(v_s,v_u\) orthonormal means area \(1/|\det(v_s,v_u)|\).

## Limits and actual anisotropy

The independent generic anisotropy source proves that for each fixed native \(N,p\), one may choose the exact finite-cutoff connection and a constant complex structure \(a_{N,p}\) arbitrarily close to \(1\), without altering the physical real leaf connection. This uses a weak Chern–Weil stability argument, the exact finite stable pure gauge and primitive irrational deck Fourier invariants, and a tracefree analytic Fredholm pencil. Thus the cyclic determinant law is an actual finite-cutoff identity for generic anisotropy, not only a perturbed connection comparison. The limiting operators might have nonacyclic twists at an exceptional parameter; relative zeta log determinants with emerging small eigenvalues cannot be passed to that parameter without a further argument. For fixed times heat traces may instead be approximated with justified perturbation estimates, but the all-time integrand need not retain the exact cancellation pointwise. Finally, the infinite native connection is only a bounded-coefficient limit here; this is not a theorem about its distributional curvature in a Dolbeault determinant. Uniform-in-\(N\) signed anti-pulse/real Wilson comparison remains OPEN.

A finite matrix check of the underlying metric derivative and relative determinants, exact integer deck phase, finite cycle assignment and character factors, and the decomposed Riemann–Roch rank lower bound is supplied in verify_elliptic_chiral_controls.py; it verifies those finite identities only, not the elliptic PDE or classification theorem.
