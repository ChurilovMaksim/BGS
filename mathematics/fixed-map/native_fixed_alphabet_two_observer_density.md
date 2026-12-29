# Two exact finite-alphabet observations generate the full native special unitary group

**Registry:** BGS-TRACE-2023. The analytic proof and finite constituent verification are distinct.

**Scope.** This is a fixed-dimension topological density theorem at the *literal algebraic coupling*, uniform in its statement over every indicated dimension and offset. It completely identifies the exact lossless subspace, even at a fixed alphabet of 11 or 41; it is **not a dimension-uniform bound on almost-lossless vectors**. No ensemble is used to prove density.

## 1. Statement

Let \(N\) be odd, \(K\mid N\) odd, \(K\ge 11\), \(h=N/K\). Use the actual raw modular Weyl convention, \(Z=T_N(0,1)\), the literal Hermitian kick \(A_N\) and metaplectic \(M_N\) of [FM-001 §1](fixed_model_symmetry_theorem.md). Write \(U(s)=e^{isA_N}M_N\), for real \(s\), and allow *any* integer preceding low offset \(b\), including each prescribed native one. Define the first two chronological generators in the initial frame:
\[
       D=Z^h,\qquad E_s=(U(s)Z^b)^*Z^h(U(s)Z^b).
\]
These are exactly the generators underlying the first two projections in [TRACE-2001](native_fixed_residual_alphabet_discrete_group_barriers_and_conditional_gap_criterion.md) and [the subgroup chronology §1, (1)–(3)](native_polynomial_index_arithmetic_subgroup_affine_monitor_design.md); no zero-coset replacement or third-time generator is made. For **every** nonzero real algebraic \(s\), in particular \(s=N10^{-80}\),
\[
                  \overline{\langle D,E_s\rangle}=SU(N).                 \tag{1}
\]
Both generators have order K. Their determinants are one: \(\det Z=e_N(N(N-1)/2)=1\) since N is odd, and conjugation does not change it.

For all finite \(p,q\ge0\), write \(R=U^{\otimes p}\otimes\bar U^{\otimes q}\) for the corresponding representation and \(\mathcal I=\mathrm{Fix}\,R(SU(N))\). The common affine eigenspace of the actual first two generators in R is \(\mathcal I\) for both zero residues, and zero otherwise. The same holds for all three native observations, with all three residues zero, respectively at least one nonzero. Thus at *each* stated dimension the two-projection product already has norm strictly below one on the invariant complement for any residues. For \(p=q=r\), the invariant space in the usual endomorphism realization is the place-permutation span (dependencies allowed when r>N). For \(p-q\not\equiv 0\bmod N\), it is zero by the center test. One must not discard determinant-tensor invariants when the nonzero charge is a multiple of N.

## 2. First jet of a genuine scalar relator

Use raw labels \(l=(a,d)\), \(T_lT_k=e_N(\omega(l,k)/2)T_{l+k}\), \(\omega(l,k)=a k_2-d k_1\); half is the modular inverse. By the exact native bare covariance and trace orthogonality (odd trace/algebraic rigidity proof (10.1)--(10.2)), \(M_N^*T_lM_N=T_{S^{-1}l}\) in this raw convention, where \(S^{-1}=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\). Put \(v=(0,1)\), \(w=S^{-1}v=(-4,3)\), \(P=M_N Z^b\), \(B=P^*DP\), and \(H=P^*A_NP\). Then \(D=T_{hv}\), B is a scalar times \(T_{hw}\), and exactly
\[
       E_s=e^{-isH}B e^{isH}.
\]
In particular \(DBD^{-1}B^{-1}=\zeta I\) for an N-th root of unity; this includes the commuting case. The smooth group word \(C_s=D E_s D^{-1}E_s^{-1}\) has the expansion
\[
 \zeta^{-1}C_s= I+isJ+O_N(s^2),\qquad
 J=(\mathrm{Ad}_D-I)(\mathrm{Ad}_B-I)H .                       \tag{2}
\]
Indeed \(E'_0 B^{-1}=i(\mathrm{Ad}_B H-H)\). Taking the right logarithmic derivative of the commutator at zero gives the stated difference because its value there is scalar. For every fixed \(u,v'\), conjugating \(C_s\) by \(D^u E_s^{v'}\) preserves its scalar value at zero and conjugates its first derivative by \(D^uB^{v'}\): the derivatives of the conjugator cancel on the scalar. All these are genuine words in the two group generators. In particular no fractional powers, kick controls external to the group, or passage to a continuous observation subgroup at fixed K is involved.

Conjugation by D and B multiplies a transformed raw label \(k=S^{-1}(a,d)\) by the two characters
\[
 e_K(\omega(v,k))=e_K(-3a+4d),\qquad
 e_K(\omega(w,k))=e_K(-a).                                       \tag{3}
\]
The low offset multiplies Fourier coefficients of H by nonzero unit scalars only. All native raw coefficients have \(a=0,\pm1\). At nonzero \(a\) their second index is \(d\in\{0,\pm1,\pm6,\pm7,\pm8\}\), since the momentum term is \(r(q)\cos(2\pi p-\alpha)/100\) and
\[
  r(q)=(1-\cos 14\pi q)(1+\cos 2\pi q).
\]
In particular each of \((1,0),(1,1)\) and their negatives has a nonzero raw coefficient: \(r_0=1,r_{\pm1}=1/2\). On the ordinary convention the multiplying sign \((-1)^{ad}\) does not change that assertion. The second difference factor of J in (2) kills \(a=0\). At the chosen two positive labels the two residue pairs in (3) are \((-3,-1),(1,-1)\); at their negatives the signs reverse. Neither factor is zero modulo K. Moreover (3) determines \((a,d)\bmod K\), since 4 is invertible modulo odd K. Each target is isolated among the native nonzero-a labels: \(a\in\{-1,1\}\) is determined exactly, and for \(d_*\in\{0,1,-1\}\), \(|d-d_*|\le9<K\). This also rules out wrap collisions at N, since K divides N. The claim does *not* presume every pair of labels in the full support is distinguished.

The adjoints \(\mathrm{Ad}_D,\mathrm{Ad}_B\) commute even when D and B commute only projectively. Filtering \(J\) in its two characters by the finite sums of \(\mathrm{Ad}_{D^uB^{v'}}J\) for \(0\le u,v'<K\), with the corresponding conjugate Fourier weights, therefore isolates separately
\[
         T_x,\quad T_{-x},\quad T_y,\quad T_{-y},
\qquad x=S^{-1}(1,0),\quad y=S^{-1}(1,1),                         \tag{4}
\]
up to nonzero constants. This is a **complex linear span of tangent directions at zero**, not an assertion that individual finite group elements at the literal kick are those Weyls.

The four matrices in (4) generate \(\mathfrak{sl}_N(\mathbb C)\) as a complex Lie algebra. Indeed \(\omega(x,y)=1\). For raw modular Weyls a bracket is a nonzero scalar times the sum-label Weyl whenever the determinant of the input labels is not zero modulo N; it need not be a unit modulo N. Repeated bracketing with \(T_x\) gives all \(T_{jx+y}\). For any \(j\not\equiv0\), successive brackets with \(T_y\) give all \(T_{jx+ly}\), since the tested determinant is always \(\pm j\). For \(l\ne0\), the bracket of \(T_{x+ly}\) with \(T_{-x}\) yields \(T_{ly}\). These are all the \(N^2-1\) nonidentity Weyls in a unimodular basis; they form a complex basis of traceless matrices by trace orthogonality. This proof includes nonprime and nonsquarefree N.

## 3. Specialization of fixed tensor vectors and arithmetic rank transfer

Fix N,K,b,p,q for this paragraph; all limits here are in **fixed finite dimension**. The space \(\mathcal I\) is fixed by \(R(D),R(E_s)\) for every real s. Suppose for nonzero \(s_i\to0\) a further common invariant exists. Subtract its component in \(\mathcal I\) and take unit common invariants \(z_i\in\mathcal I^\perp\); after passing to a subsequence \(z_i\to z\) of norm one. The commutator fixes each \(z_i\), so at the limit \(\zeta^{p-q}=1\), or there is already a contradiction. When this scalar is one, apply each conjugated commutator to \(z_i\), subtract identity, divide by \(s_i\), and pass to the limit. The resulting equation is
\[
       dR(i\,\mathrm{Ad}_{D^uB^{v'}}J)z=0 \qquad (0\le u,v'<K).
\]
This division applies to the **operator** difference from the identity, not to \(z_i-z\); no rate of convergence of the vectors or perturbative eigenbasis is required. The infinitesimal action of the *real* compact Lie algebra extends complex-linearly and preserves brackets (on conjugate factors this is the usual dual action). By (4) and the Lie generation just proved, the whole complexified \(\mathfrak{sl}_N\) annihilates z. In particular \(\mathfrak{su}(N)\) kills it, and exponentiating gives \(z\in\mathcal I\). This contradicts \(z\in\mathcal I^\perp\). Consequently for every sufficiently small punctured real s the common kernel is exactly \(\mathcal I\); this neighborhood is not claimed to be uniform in any parameter.

Consider the stacked linear map
\[
              z\longmapsto ((R(D)-I)z,(R(E_s)-I)z).
\]
By the preceding paragraph it has a minor of size \(N^{p+q}-\dim\mathcal I\) nonzero for at least one real s (the zero-size case is vacuous). Every entry of this minor and its determinant are finite sums of \(c e^{is\lambda}\) with algebraic c and real algebraic \(\lambda\). Indeed the physical \(A_N\) is Hermitian algebraic-entry, including \(e^{\pm i\alpha}=-3/5\pm4i/5\); for its distinct eigenvalues, Lagrange interpolation gives algebraic spectral projectors without any simplicity input. All other matrix factors are algebraic. Taking matrix adjoints and conjugate tensor factors along the real axis reverses frequency and conjugates algebraic coefficients; finite products merely add frequencies. Group equal frequencies. Since the minor is not identically zero, Lindemann–Weierstrass (the exact input of [FM-008 §4](frozen_algebraic_spectral_simplicity.md#4-fixed-algebraic-times-and-spectral-consequences), the independently reviewed EXT-POPESCU-2023 Theorem 3.2; no spectral-simplicity assumption on the kick or the propagator is used) makes its value nonzero at *every* nonzero real algebraic s. The rank is at least the displayed size and cannot be larger since \(\mathcal I\) is always in the kernel. Thus the group at the actual s has exactly the same fixed tensors as \(SU(N)\) in **every** bidegree.

For clarity this implies (1), not just irreducibility. The normalized Haar integrals on the closed generated subgroup and on \(SU(N)\) are the same in these representations: the integral of each representation is the orthogonal projection onto its fixed space. Every monomial in entries and their conjugates is a matrix coefficient of some such representation. Their linear span is a unital self-adjoint algebra separating points on the compact group, hence uniformly dense in its continuous functions by Stone–Weierstrass. A proper closed subgroup cannot have the same integrated continuous functions as full Haar (use the distance to the subgroup and a nonempty open set on which it is positive). This proves (1).

A common affine eigenvector spans an invariant line under the dense group, hence under \(SU(N)\). The induced one-dimensional representation is trivial: the derived Lie algebra of \(\mathfrak{su}(N)\) is itself and the group is connected. So the affine and tensor conclusions in §1 follow. A vector loses no norm under consecutive orthogonal projections precisely when it belongs to both ranges (to all ranges for three in the initial frame). Compactness gives strict contraction on \(\mathcal I^\perp\) at each fixed N, all offsets and phases (finitely many mod N and K). No rate follows from this compactness or from the transcendence argument.

## 4. Boundaries and attribution

* At zero kick and \(K^2\mid N\), D and B commute. Their simultaneous one-body phase spaces all have dimension \(N/K^2\): expand the two character projectors, use Weyl trace zero except at zero label, and use that \(uv+v'w=0\bmod K\) forces \(u=v'=0\bmod K\) since \(\omega(v,w)=4\) is a unit. Thus a genuine lossless non-invariant line exists there; taking a sequence of nonzero algebraic s tending to zero at this *fixed* dimension gives singular values tending to one by continuity. A positive lower bound for the gap uniform over nonzero algebraic kick parameters approaching zero is therefore false at those dimensions. This example does not address a rate along the prescribed sequence \(s=N10^{-80}\).
* The density here uses only **two** exact finite-order observations, even at a fixed residual alphabet, on the pinned physical fibre. The previously proved full Bloch holonomy density (TRACE-1522) uses varying base loops, and the [equal-offset companion of TRACE-1893, §§1–3](native_equal_offset_pair_peripheral_exclusion.md) uses all chronological conjugates of the primitive observation at the tower. [TRACE-1606](native_actual_log_clock_no_lossless_high_survivor.md) treats a different broad aperture at a logarithmic clock, sharing the idea of transferring rank by algebraic exponential-polynomial nonvanishing. The bulk estimates TRACE-2010/2015 neither imply this exact classification nor follow from it quantitatively. No general novelty or priority claim about compact-group density methods is made.
* Absolute exclusion of near-unit singular values **uniformly as N grows** remains open in the fixed-alphabet regime. The argument does not bound how long one must observe to see mixing as a function of N, decondition a fixed mark history, control the pinned signed scalar moment, or establish BGS.
