# Independent audit of the three-moment full-adjoint affine-selector companion

**Audited SHA:** 4af6c9d746333b8358322ec086401025bd5191630c05d4b71439678f8d5ca43d, native-three-moment-full-adjoint-inverse.md. **Verdict: PASS.** This is a genuine linear full-adjoint matching result from three full operator-valued compatible *one-step* moments, conditional on the already audited three-moment coefficient inverse and positive reference parity amplitudes. It is not inference from Heisenberg means, nor a retrieval of the full adjoint from the compressed feature tensor alone: the mixed tensor contraction uses the complete last operator slot. I checked the selector matrix orientation, inverse row bound, tensor contraction norm and exact constants explicitly.

## 1. Reference affine selectors and stable exact row inversion

The ideal parity affine functionals are
\[
  \ell_y(a)=\tfrac14\Big(1+\sum_{\chi\ne0}\chi(y)
             \frac{\langle g_\chi,a_\chi\rangle}{\|g_\chi\|^2}\Big).
\]
On the input score orbit \(g^z\), four-character orthogonality gives \(\ell_y(g^z)=\delta_{yz}\). Their linear parts lie in orthogonal parity blocks, so their Euclidean operator norms are at most \(\sqrt3/(4\kappa)\le1/(2\kappa)\). The actual response features \(f_z=F(g^z)\) differ from ideal input points by at most \(e_*M\) by the earlier exact series theorem. Thus the matrix \(J_{yz}=\ell_y(f_z)\) satisfies max absolute row deviation \(\|J-I\|_{\infty\to\infty}\le2e_*M/\kappa<1/2\): indeed \(21C_{\rm inv}M^2e_*\le1/2\), \(C_{\rm inv}\ge6/\kappa\) imply this expression is at most \(1/(126M)\). All signs and dimensions are fixed; no equivariance of F is used or needed. Neumann series in the absolute-row norm gives \(\|J^{-1}\|_{\infty\to\infty}\le2\).

The selector definition with *left* multiplication, \(\tilde\ell_y=\sum_{y'}(J^{-1})_{yy'}\ell_{y'}\), is correct: evaluating at each f_z gives the corresponding entry of \(J^{-1}J\). Its constant term has magnitude at most 1/2 and linear norm at most \(1/\kappa\). This handles the actual possibly non-equivariant feature points, including any high-order wrapped Weyl terms.

## 2. Affine lift to full adjoint operator and mixed contraction

The response formula \(F(a)=L_N^\dagger(P_{T_a}-P)/\tau\) is the already audited exact one-step formula. For a fitted selector \(\tilde\ell_y=c_y+\langle u_y,\cdot\rangle\), the lifted affine functional of real Hermitian-space operators T is
\[
 \psi_y(T)=c'_y+\tau^{-1}\sum_\ell\langle r_{y,\ell},T P_\ell\rangle,\quad
 r_y=(L_N^\dagger)^*u_y,\quad c'_y=c_y-\tau^{-1}\langle r_y,P\rangle.
\]
The real direct sum satisfies \(\|P\|=\sqrt2\); the known left inverse has norm ≤1/4. Hence \(\|r_y\|\le1/(4\kappa)\). The total normalized rank-one coefficient weight of the linear functional is at most \(\|r_y\|\|P\|/|\tau|\le\sqrt2/(4\kappa|\tau|)\) by Cauchy--Schwarz over the four probes. The absolute constant is bounded by \(1/2+\sqrt2/(4\kappa|\tau|)\). This holds for real operators, and the real HS op norm agrees with its complexification.

After cancellation of the common right metaplectic unitary, contraction of the constant against the first full moment and the rank-one sum against the first slot of the second full tensor is norm-contractive with precisely the total absolute weights above. A normalized rank-one functional on one tensor slot is compression of the operator by unit source and range tensor embeddings, leaving the full other operator slot; it incurs no N factor. Thus (6) has the claimed RHS \((1/2+\sqrt2/(2\kappa|\tau|))\varepsilon\), and its reference output equals \(T_{g^y}/4\) by the exact selectors.

Use the earlier three-moment coefficient inverse to select y₀ and \(D_g\le2C_{\rm inv}|\tau|^{-3}\varepsilon\). For all z, the input parity actions are orthogonal, so \(\|h^z-g^{y_0+z}\|=D_g\) exactly. Lipschitz norm \(1+e_*\le2\) of F and linear selector norm ≤1/κ bound each candidate-selector deviation from its matched Kronecker delta by \(2D_g/\kappa\). All candidate adjoints have norm one; their average weighted sum differs from the single selected candidate /4 by at most \(2D_g/\kappa\). Multiplying both errors by 4 and substituting the coefficient bound gives
\[
                C_{\rm adj}=2+\frac{2\sqrt2}{\kappa|\tau|}
                             +\frac{16C_{\rm inv}}{\kappa|\tau|^3},
\]
exactly as in (1). Restoring the common right bare unitary does not change this norm. All signs in the label matching \(h^{y-y_0}\leftrightarrow g^y\) are consistent (the group is order two per coordinate anyway). The three nontrivial reference blocks must be nonzero for the selector tetrahedron; no assumption of similarly bounded candidate amplitudes is needed.

## 3. Correct projective canonical and transport precision

For unitaries U,V, the adjoint operator difference norm is \(\max_{i,j}|1-\lambda_i\overline\lambda_j|\) for eigenvalues of \(U^*V\). Fix one eigenvalue c; then \(\|V-cU\|_{\rm op}\) is at most that difference. Since the canonical statistic is invariant under common scalar phase, telescoping directly in this metric gives the weighted square-root difference at most \(C_{\rm adj}\epsilon(\sum_m m^2w(m/N))^{1/2}\). The compact band sum is \(O_w(N^3)\); since trivial energies are \(O_w(N)\), absolute additive error is \(O_w(C_{\rm adj} N^2\epsilon)\). Therefore the rates \(o(N^{-3/2})\) and \(o(N^{-2})\) stated for full operator moments are correct, without the coefficient-to-Duhamel factor N.

For microscopic transport, the squared overlap coefficients of orthonormal eigenbases are bistochastic and yield the exact chord-cost HS identity; \(d_{\mathbb T}\le\text{chord}/4\) on the circle by \(\sin(\pi d)\ge2d\) for \(0\le d\le1/2\). Cauchy--Schwarz and normalization give mean unfolded cost \(\le N C_{\rm adj}\epsilon/4\). This is a measure coupling (not a claimed max-label norm estimate); the scalar rotation is valid for uniform-origin observations. A W1-continuous local test needs its own continuity argument, as properly noted. The claimed threshold \(o(N^{-1})\) suffices for mean unfolded transport to vanish.

**Independent finite replay:** audit-three-moment-full-adjoint-replay.py verifies 50 perturbed rational affine tetrahedra with deliberately non-equivariant feature perturbations, 800 exact selector evaluations after row-matrix inversion, and 200 exact synthetic mixed first/second tensor contraction identities. It also checks the row bounds and contracted affine norms against the constants above. This is finite arithmetic supporting the analytic argument, not a numerical experiment on physical Heisenberg spectra. No complete formalization of the full operator-valued extraction is asserted.

**Conclusion.** This closes the missing direct-projective step for full three moments and hence improves the coefficient-only three-moment canonical precision. It does not derive these one-step data from controlled long-time quantities; the actual one-step calibrated comparison to a known limiting law remains a missing dynamical input.

