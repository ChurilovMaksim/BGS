# Wide close marks do not see the native different-eigenvalue words

Registered scope: **BGS-TRACE-976**.

Use the original zero-character fixed-strength cat map on \(N=41^n\).
The hard close radius \(\rho_N\to0\) is the actual radius of the wide
Gaussian marker, not necessarily the tracking cutoff. This note extends
the constant-eigenword isolation of [TRACE-965](physical_gaussian_eigenpair_complement.md).
It evaluates a physical Boolean trace on the complement of the
constant different-eigenvalue words; it does not control their
signed phase sum or evaluate the Boolean mask after Haar projection.

## Entropy and the wide-ball mass bound

Apply [Nonnenmacher, Theorem 7(ii) and Section 5.2(3)](https://arxiv.org/pdf/1004.4964).
The native checkerboard matrix has odd diagonal and even off-diagonals,
so it preserves the zero-character deck Weyl parity. Its metaplectic
operator agrees with the specified \(M_N\) up to a global scalar.
Taking \(p=-\tau g/(2\pi)\), the theorem's propagator
\(\exp(-i2\pi N\operatorname{Op}_N(p))M_N\) is the original kick.
The classical map is exactly the required small Hamiltonian
perturbation of the cat; see [FM-001](fixed_model_symmetry_theorem.md).
A global scalar does not affect eigenstates.

In dimension two the theorem gives
\[
 h_{\rm KS}(\mu)\ge\int\log J^u\,d\mu-\lambda_{\max}/2.
\]
The adapted native bounds of [TRACE-614](physical_native_orbit_assignment_entropy.md)
give \(\log J^u\ge\log5\) and \(\lambda_{\max}\le\log6\).
Changing the norm in the unstable Jacobian does not change its
integral for invariant measures. The topological entropy is \(\log(3+2\sqrt2)\) by structural conjugacy.
Writing the invariant atomic component and its nonatomic complement,
entropy affinity and the topological upper bound give total atomic
mass at most
\[
 q_* = 1-\frac{\log 5-\tfrac12\log 6}{\log(3+2\sqrt2)}<0.6.
\]
This does not assert absence of atoms, full support, or QUE.

For the Gaussian frame the Husimi probability of an exact eigenstate
is \(p_\alpha(x)=N^{-1}|\langle\phi_x,\psi_\alpha\rangle|^2\).
Its weak limits are the same semiclassical measures: on every
fixed Fourier mode, Weyl covariance and discrete character
orthogonality give the corresponding ordinary Weyl expectation
times the centered fiducial overlap tending to one
([TRACE-958](physical_native_center_frame_gluing.md)).
Approximation by trigonometric polynomials gives the weak topology.
Along any subsequence with moving centers and shrinking radii,
compactness and the closed-ball Portmanteau bound limit the mass
to an atom of a limiting measure. Thus for every \(q\) strictly
between \(q_*\) and 1, all sufficiently large \(N\)
have \(\sup_{\alpha,x}\sum_{\operatorname{dist}(x,y)\le\rho_N}
p_\alpha(y)\le q\). No effective onset is claimed. This is for
exact eigenstates, not arbitrary superpositions in a spectral window.

## Eigenwords and the native signed remainder

Let \(P_{\rm prod}\) project onto the raw Gaussian lift of
\(\psi_\alpha^{\otimes m}\otimes\bar\psi_\beta^{\otimes m}\),
\(\alpha\ne\beta\). The invariant replica projector annihilates
each word by independent eigenbasis torus phases; this argument
also permits degeneracies. For each close origin \(D_j\), its
expectation in the lifted word is a product of \(m\) identical
two-shore close probabilities. The mass bound above
bounds each probability by \(q\), hence
\[
 \langle\Xi_{\alpha\beta},D_j\Xi_{\alpha\beta}\rangle\le q^m,
 \qquad \|D_j\Xi_{\alpha\beta}\|\le q^{m/2}.
\]
A product limit also gives a better asymptotic upper
bound \(q_*^2\) for the two-shore close probability
itself: product Husimi limits \(\mu\otimes\nu\) have diagonal mass
\(\sum_x\mu(\{x\})\nu(\{x\})\) bounded by the product of their
atomic masses. The simpler \(q\) suffices here.

For \(L_m=\sum_jD_j\), the trace correction on \(P_{\rm prod}\)
costs at most \(N(N-1)m q^m\) for the exact cyclic operator \(R\).
The one-link tracking error \(\epsilon_N\) bounds
\(\|R_g-R\|\le2m\epsilon_N(1+\epsilon_N)^{2m-1}\).
In the subtrace multiply by \(\|I-L_m\|\le1+m\) and by only
the rank \(N(N-1)\), not the raw temporal dimension. The wide
tracking error is superpolynomial. Therefore the subtrace is
\[
 \sum_{\alpha\ne\beta}(\lambda_\alpha\overline{\lambda_\beta})^m
       +O_D(N^{-D})=|\operatorname{Tr}U^m|^2-N+O_D(N^{-D}).
\]
The same subspace gives \(N(N-1)\) near-unit singular directions
by the bound on \(L_mP_{\rm prod}\) and minmax. The widened
unprojected one-mark sum equals \(m+O(1)\) per clock by rotation
grouping and the W6 squared mass; its projected linear complement
is \(N-m+O_D(N^{-D})\) by [the growing aperture calculation](native_growing_haar_aperture.md).
Subtracting shows that the other widened noninvariant linear
component is negligible after canonical normalization. This
isolates, but does not estimate, the unknown different-eigenvalue
phase sum.

## The physical hard-Boolean complement of the product subspace

Let \(W_{\rm hard}=1-\prod_j(1-D_j)\) be the actual full-clock hard
union in the widened raw frame. The raw pointwise inequality
\(0\le W_{\rm hard}\le L_m\) gives
\[
  0\le \langle\Xi_{\alpha\beta},W_{\rm hard}\Xi_{\alpha\beta}\rangle
       \le m q^m .
\]
This step is before any Haar insertion. Since \(R\) is diagonal
on these lifted eigenwords, it follows that
\(\big|\operatorname{Tr}(R W_{\rm hard}P_{\rm prod})\big|
\le N(N-1)m q^m\). Replacing \(R\) by \(R_g\) in this restricted
trace costs at most \(N(N-1)\|R_g-R\|\). Consequently
\[
 \operatorname{Tr}\big[R_g(I-W_{\rm hard})P_{\rm prod}\big]
     =|\operatorname{Tr}U^m|^2-N+O_D(N^{-D}) .
\tag{5}
\]
The total *unprojected* wide Boolean complement is
\(|\operatorname{Tr}U^m|^2-m+O(1)\) per clock: here the wide
full-clock mark groups exactly to true rotations and ignores
only the exponentially small proper-period squared mass.
Subtracting (5) evaluates the signed trace on the raw orthogonal
complement:
\[
 \operatorname{Tr}\big[R_g(I-W_{\rm hard})(I-P_{\rm prod})\big]
       =N-m+O(1).
\tag{6}
\]
Thus this specified physical Boolean sector contributes \(-4/3\)
in the canonical normalization. It is the complement of the
off-diagonal constant eigenword projection, not the full
Haar-invariant projection. No estimate for its intersection
with that other projector is asserted.

If instead all constant words including the \(N\) diagonal
ones are included in the projection, the same computation gives
the entire \(|\operatorname{Tr}U^m|^2\) for the corresponding
eigenword subtrace and \(-m+O(1)\) for its complement. The
diagonal sector contributes \(N\) up to arbitrary inverse powers,
explaining the change from \(-4/3\) to \(-4\) between these two
splits. These constants are not additive.
