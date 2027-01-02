# Unconditional complete loss of the genuine unmarked Bloch-return process fidelity at every Heisenberg clock

**Candidate, 02 Jan 2027; exact independent gates required.** In the original literal physical map FM-001, at fixed \(\tau=10^{-80}\), let \(N=41^n\), \(5N/4\le m\le7N/4\), \(H=L^{-T}\), \(\mathcal X_m=\ker(H^m-I)\) the actual whole finite rational returning-twist group, and \(F_{m,\chi}\), \(B_{m,\chi}\) the genuine full relative-fibre perturbed and bare returns (no selected roots). Then
\[
 \sup_{5N/4\le m\le7N/4}\frac1{|\mathcal X_m|}\sum_{\chi\in\mathcal X_m}
 \left|\operatorname{tr}_N(B_{m,\chi}^*F_{m,\chi})\right|^2\longrightarrow0.       \tag{1}
\]
All proper-period twists are included. In particular this true unmarked averaged full process fidelity tends to ZERO even at the bare scalar clock residues, with no change in input or strength. More generally the full space of operators \(a(\chi)B_{m,\chi}\) with arbitrary measurable bounded scalar weights has vanishing maximal stationary readout against any norm-one pointwise-bounded covariant field, uniformly in the clock. The mechanism is the exponential mesh of actual Heisenberg returning fibres: the physical bare adjoint displacement is asymptotically uniform modulo \(N\) even conditional on the slowly varying twist. This makes the genuine short relative propagator lose its self-correlation, then a cyclic Fejér argument treats the full long return. The independent all-twist exact algebraic escape result of Hilbert does not imply (1); unlike its proposed strict inequality it has a uniform limiting value. The maintained **TRACE1513** already gives stronger than a constant zero-twist gap (density-one \(O(1/\log N)\) mean squared with all-clock readout). Nothing below replaces that result, asserts (1) at the particular zero twist, or evaluates the unreferenced form factor/cold J2.

## 1. Conditional uniformity of the bare adjoint displacement

Use the actual physical flat gauge and ordinary midpoint on each rational position comb, as in TRACE1242 and the independently checked 69d059e8 (`native_full_heisenberg_return_transcendence_and_one_common_pure_probe_checked.md`, §2). With lifts \(\tilde\chi\in[0,1)^2\) and \(C=L^{Tm}-I\), one has
\[
 B_{m,\chi}W_0(u)B_{m,\chi}^*=e(\langle u,w\rangle/N)W_0(L^m u),
 \qquad w=C\tilde\chi\in\mathbb Z^2.                                 \tag{2}
\]
The physical choice of sign, basis identification of displacement labels or fixed lattice parity multiplies each mode by a unit scalar, independent of w in the flat formula; the ensuing Parseval estimate is unchanged. The integer label Weyl representative is always centered mod N, with its ordinary parity on reduction. This is a fixed choice of representative on each sheet, not a purported group homomorphism of w from arbitrary lifts.

The elementary invariant factors of C are \((q_m,q_m)\) or \((q_m,2q_m)\), where \(q_m=2u_m\) for odd m, \(q_m=2v_m\) for even m and \((1+\sqrt2)^m=u_m+v_m\sqrt2\). In particular \(\mathcal X_m\) contains the Cartesian \(q_m\)-grid and \(q_m\asymp\lambda^{m/2}\), uniformly (Hilbert fb2e4c04 §2, `native_twist_kick_observability_from_the_shortest_winding_moment.md`). These assertions follow from \(u_m^2-2v_m^2=(-1)^m\), the displayed identities there for C's entries, and the Smith normal form. No need to remove primes dividing N.

**Key joint measure lemma.** For an axis-parallel half-open rectangle J in \([0,1)^2\) and any residue w₀ mod N, the number of actual \(\chi\in J\cap\mathcal X_m\) with \(w(\chi)=w_0\pmod N\) is
\[
  \frac{|\mathcal X_m|}{N^2}\left(|J|+O(N/q_m)\right),                 \tag{3}
\]
with the absolute error uniform over all residues and rectangles. To see it, rescale \(y=\tilde\chi/N\in J/N\subset [0,1)^2\). The equation is \(Cy=w_0/N\pmod{\mathbb Z^2}\). Its solutions in the torus are one translate of the *full* group \(\mathcal X_m=\ker C\), because C has full rank over the reals. Each translate partitions into one or two translates of the Cartesian \(q_m\)-grid (or just use its finite number of cosets), independently of the residue even when C has large 41-adic divisibility. Counting its points in J/N by the two one-dimensional floor bounds gives count \(q_m^2 |J|/N^2+O(q_m/N+1)\) per coset. Divide by the total group size/N² to get (3), since \(q_m\gg N\). Conversely a point in J/N of that translate has \(C\tilde\chi\in w_0+N\mathbb Z^2\), giving a literal returning twist. Thus there is no aliasing, no discarded edges of a fundamental domain, and no use of equidistribution of exponentially large numerical phases at fixed N. Summing (3) times bounded functions of (J,w₀) gives a joint uniformity error O(N/q_m) per cell. This argument also applies with either transpose/inverse of the physical return, since the group is unchanged.

## 2. Short relative propagators on actual fibres, uniformly in their slowly varying twist

For fixed integer r≥1 let \(V_{r,\chi}\) be the actual r-step perturbed map from fibre \(\chi\) to \(\zeta=H^r\chi\); \(M_{r,\chi}\) the corresponding bare map, and \(K_{r,\zeta}=V_{r,\chi}M_{r,\chi}^*\) on the final fibre. Purely by the true full-plane metaplectic covariance this is a finite product of \(r\) kick factors, each the exponential of \(i\tau N\) times the physical quantization of a fixed smooth Fourier polynomial obtained by transporting g by a fixed power of L. Indeed \((K\mu)^r \mu^{-r}=K(\mu K\mu^{-1})\cdots(\mu^{r-1}K\mu^{-(r-1)})\) before restricting to the final fibre. There is no additional metaplectic scalar in this identity.

In the original flat comb formula each fixed physical Fourier mode contributes its zero-characteristic Weyl matrix times \(e(\langle u,\tilde\zeta\rangle/N)\) with u fixed (depending on r), up to a fixed identification of the coordinates. Thus the respective generator operator-norm differences across \(\zeta,\zeta'\) in the lift square are bounded by \(C_r|\tilde\zeta-\tilde\zeta'|/N\) (finite absolute coefficient sum). Duhamel for the Hermitian exponentials and telescoping unitary products yields
\[
             \|K_{r,\zeta}-K_{r,\zeta'}\|_{\mathrm{op}}
             \le C_{r,\tau}|\tilde\zeta-\tilde\zeta'|.              \tag{4}
\]
The matrices on different fibres are identified here in the flat comb coordinate basis, not as an assertion of physical transport across them. No bound uniform in diverging r is required.

For every fixed r,
\[
       \max_{\zeta,\ u\bmod N}
       |k_{r,\zeta}(u)|\longrightarrow0,
       \qquad k_{r,\zeta}(u)=\operatorname{tr}_N(W_0(u)^*K_{r,\zeta}).  \tag{5}
\]
Here the maximum can be over all rational lifts. Proof: in the maintained classical convention, the relative r-step map implemented by \(K_r\) is the relative product between the true analytic map \(G^r\) and its bare \(S^r\), in one of the equivalent inverse/conjugate orders. It cannot itself be a translation, for any fixed nonzero r. Otherwise \(G^r\) is an affine torus map \(T(x)=S^r x+b\). The map G commutes with G^r. On lifts write \(\widetilde G(x)=Sx+d(x)\), d periodic. Commutation mod integer forces \(d(Tx)-S^r d(x)\) equal to one constant vector. Since \(I-S^r\) is invertible, subtract a constant d₀ solving the corresponding affine equation. The resulting bounded function \(h=d-d_0\) satisfies \(h(Tx)=S^r h(x)\); both positive and negative integer iterates exist and are bounded. Hyperbolicity forces h=0 identically. Thus G would be affine. But its actual kick has nonzero first fundamental Fourier component of its lift displacement, since the ordinary symbol has \(c_{10}=1/20+i\gamma\) and \(c_{01}=e^{-i\alpha}/200\), and the fixed tiny time flow displacement differs from \(\tau X_g/(2\pi)\) by at most \(\tfrac12(\tau/(2\pi))^2(400)(3000)\). This bound is obtained directly by integrating the flow, with the fixed-map source's vector field and derivative bounds. Hence G is not affine. This argument works even for fixed r so large that no perturbative-in-r bound is possible. Analyticity of the actual flow on the torus implies that its relative map cannot coincide with any translation on a positive-volume set.

The fixed-time trace-null lemma needed for (5) is proved here to avoid an unstated long-time FIO asymptotic. For given fixed smooth symbols the Weyl product, normalized trace (integral up to o(1)), and Egorov for any fixed r-step map hold uniformly over all rational twists. They follow from the absolutely rapidly converging Fourier sums, the ordinary midpoint Weyl product, and differentiating the finite Fourier Hamiltonian: the commutator divided by \(1/N\) has an operator-norm error O_f(N^{-1}) from the sine expansion on bounded smooth families; Duhamel then gives fixed-time Egorov. Exact Weyl conjugation by a possibly moving discrete label is simply a translation of each fixed test symbol, with uniform seminorms. Conjugation by \(W_0(u_N)^*K_r\) consequently converges on each such test to a relative composition with a limiting translation along any subsequence \(u_N/N\to u_*\). This composition has null fixed set by the non-affinity and analyticity just proved. For any sequence of unitaries with this property, its normalized trace tends to zero: cover the closed fixed set by an open set of arbitrarily small measure ε, and cover the compact complement by open neighborhoods disjoint from their images. A smooth finite square partition \(\sum f_i^2=1\) subordinate to this cover gives the trace as \(\sum\operatorname{tr}_N(\operatorname{Op}(f_i)V_N\operatorname{Op}(f_i))+o(1)\). Off the fixed set each term tends to zero by the product/Egorov formulas (the supports are disjoint); for the small-neighborhood terms the sum is bounded by the sum of \(\|\operatorname{Op}(f_i)\|_{2,N}^2\le\epsilon+o(1)\) by HS Cauchy–Schwarz. This proves trace nullity, and the compactness of the translation parameter proves the uniform maximum (5). This uses no long-time semiclassical approximation, since r is fixed throughout.

## 3. Complete sheet average kills the cyclic short self-correlation, even at scalar bare clock residues

Put
\[
 c_{m,\zeta}(r)=\operatorname{tr}_N(B_{m,\zeta}^*K_{r,\zeta} B_{m,\zeta}K_{r,\zeta}^*).
\]
Fix r and partition the twist lift square into finitely many rectangles of diameter at most η (fixed as N grows). Within a cell J replace \(K_{r,\zeta}\) by one fixed unitary \(K_{r,J}\) at a chosen rational point of J. By (4) the resulting error in the correlation is O_r(η); every correlation is bounded by one. Keep the actual bare operator completely unaltered. Using (2), its correlation with fixed K is exactly a finite character polynomial in \(w\pmod N\), with coefficients of modulus \(|k(u)| |k(L^m u)|\) in the distinct characters labelled by u (up to a harmless permutation and unit phases). The normalized characters span \((\mathbb Z/N)^2\) and are exactly orthogonal. In particular
\[
 \frac1{N^2}\sum_{w\bmod N}|c_J(w)|^2
     =\sum_{u\bmod N}|k(u)|^2 |k(L^m u)|^2
     \le\max_u |k(u)|^2,                                             \tag{6}
\]
where \(\sum|k(u)|^2=1\) by normalized Weyl orthogonality and K unitary. If the physical formula uses an opposite transpose, its permutation and character labels are still invertible; the same calculation applies. No Weyl phase is dropped before taking this exact character average.

Apply (3) to each square cell and its bounded function \(|c_J(w)|^2\). The error is \(O(\#\text{cells}\,N/q_m)\), uniformly for all m. Equations (5)–(6) now show
\[
 \limsup_{N\to\infty}\sup_m\frac1{|\mathcal X_m|}\sum_{\zeta\in\mathcal X_m}
          |c_{m,\zeta}(r)|^2 \le C_{r,\tau}\eta.
\]
Let η tend to zero. Consequently \(\sup_m \mathbb E_\zeta |c_{m,\zeta}(r)|\to0\) for every fixed positive r. The proof includes all m in band, not just good bare-period residues. In particular at \(L^m=I\pmod N\), the shear in (2) is still genuinely distributed over residue characters when the actual returning twist varies; discarding that shear would invalidate (6).

## 4. Exact cyclic stationarity leads to vanishing full fidelity, even with separate scalar phase and amplitude adaptation on each sheet

On the finite matrix-field Hilbert space with norm \(\|X\|^2=\mathbb E_\chi\operatorname{tr}_N(X_\chi^*X_\chi)\), let \(\mathscr Q\) be exact conjugation by the one physical Bloch step together with the permutation H of sheets. This is a unitary. The unmodified field \(F_\chi=F_{m,\chi}\) is stationary by exact cyclic chronology \(F_{H\chi}S_\chi=S_\chi F_\chi\), and its norm is 1. The corresponding bare chronology yields \(M_{r,\chi}B_{m,\chi}M_{r,\chi}^*=B_{m,\zeta}\). Therefore for \(X_\chi=a_\chi B_{m,\chi}\) with \(|a_\chi|\le1\),
\[
   |\langle X,\mathscr Q^r X\rangle|
        \le \mathbb E_\zeta |c_{m,\zeta}(r)|.                         \tag{7}
\]
This permits a different completely adaptive scalar per sheet, since only its absolute bound is used. Let \(\mathcal A_R=R^{-1}\sum_{j=0}^{R-1}\mathscr Q^j\). On the fixed subspace it is the identity. For any field Y of norm≤1 and \(\mathscr QY=Y\), Cauchy–Schwarz gives (even without assuming any pointwise bound on Y)
\[
 |\langle X,Y\rangle|^2\le\|\mathcal A_R X\|^2
   \le \frac{\|X\|^2}{R}+
      \frac{2}{R}\sum_{r=1}^{R-1}(1-r/R)\mathbb E|c_{m,\zeta}(r)|.   \tag{8}
\]
For every fixed R the error tends to zero uniformly in m; then R→∞. Taking \(Y=F\) and \(a_\chi=\operatorname{tr}_N(B_{m,\chi}^*F_\chi)\), the left side equals \(\mathcal L_m^2\) with \(\mathcal L_m\) the nonnegative average in (1), and \(\|X\|^2=\mathcal L_m\). Hence \(\limsup\sup_m \mathcal L_m\le1/R\) for every R and (1) follows. Equivalently, almost all genuine actual sheets at each clock have squared optimal projective relative HS distance tending to 2 in probability, uniformly over clocks. This is not a statement for each sheet or a substitute for TRACE1513 at the closed zero twist.

**Scope.** The conclusion concerns the positive bare-referenced full echo at a single literal coupling. It is not a randomization of U or a Haar assumption, and the averaging measure is exactly the finite all-returning-Bloch ensemble, including scalar bare residues. The resulting information controls bare-relative process fidelity, not \(\operatorname{Tr}U_N^m\) or cold local spectral spacings. Full fixed-strength Sine2, J2 and signed Half remain open. No polynomial or logarithmic rate for the supremum is claimed here. The proof is at stated scope and must be independently reviewed, including the actual gauge (2) and the true classical convention. Prior TRACE1513 credited for the untwisted quantitative result; the new conditional phase-mesh mechanism is different and gives all genuine returning sheets at every Heisenberg clock.
