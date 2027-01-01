# Generic anisotropic stability from one irrational pure-gauge leaf

**Statement.** Let \(X=\mathbb R^2/\mathbb Z^2\). Let \(E\) be a smooth Hermitian bundle of rank \(n\), degree \(d\) coprime to \(n\), with a smooth unitary connection \(\nabla\). Let \(v_s,v_u\) be independent constant real directions, choose their orientation for \(d\), and suppose the only stable-leaf covariantly constant \(L^2(\operatorname{End} E)\) sections are the scalars. For \(a>0\) give \(X\) the constant complex structure in which \(\nabla_s+i a\nabla_u\) is the \((0,1)\)-operator up to scalar. Let \(E_a\) denote the induced holomorphic bundle. Then \(E_a\) is stable for all sufficiently small \(a>0\) at this fixed smooth connection, and is indecomposable for every \(a>0\) except a discrete set. For coprime rank and degree on an elliptic curve this is also stable off that discrete set, though the proof only needs indecomposability. In the actual native finite-cutoff gauge (any fixed \(N,p\)), the stable-invariant-section hypothesis holds exactly by the irrational physical deck Fourier calculation below. Thus the conclusion applies to **every** finite \(p\), however large compared with \(\log N\). No curvature positivity, lower spectral-gap estimate, or dimension-uniform small-\(a\) threshold is required. The actual infinite connection is only a bounded/continuous-coefficient limit; this argument is *not* asserted for its distributional curvature.

## 1. Degenerate complex structure and a weak Chern–Weil argument

Work in constant oriented coordinates \(s,u\) whose coordinate derivatives are \(v_s,v_u\); the volume form \(ds\,du\) on the quotient has fixed finite total mass. The Chern–Weil degree is \(i/(2\pi)\int\operatorname{Tr}F_\nabla\), irrespective of \(a\). Suppose there are destabilizing bundles for a sequence \(a_j\to0^+\). Saturate each destabilizing subsheaf; over a nonsingular curve this yields a holomorphic subbundle with at least the same slope. After subsequence its rank \(r\) is fixed, \(0<r<n\). Let \(P_j\) be its smooth orthogonal projection in the original metric. For a holomorphic subbundle in the complex structure \(a_j\), its second fundamental off-diagonal components \(B_s=(I-P_j)(\nabla_s P_j)P_j\), \(B_u=(I-P_j)(\nabla_u P_j)P_j\) obey
\[
  B_s+i a_j B_u=0,\quad B_u=(i/a_j)B_s.
\]
The curvature of the projected connection equals \(P_j F_\nabla P_j+P_j(\nabla P_j\wedge\nabla P_j)P_j\). Its second term in the \(s,u\) component is \(B_s^* B_u-B_u^* B_s=(2i/a_j)B_s^*B_s\). Taking the trace and multiplying by \(i/(2\pi)\) proves exactly
\[
 \deg(P_j E)=\frac{i}{2\pi}\int_X\operatorname{Tr}(P_j F_\nabla)
   -\frac{1}{2\pi a_j}\int_X\|\nabla_s P_j\|_F^2\,ds\,du .
\tag{1}
\]
The identity \(\|\nabla_s P_j\|_F^2=2\|B_s\|_F^2\) uses the Hermitian projection and unitary connection. The Frobenius norm is unnormalized. A destabilizing integer degree is \(\ge \lceil rd/n\rceil\), which is strictly greater than \(rd/n\), since \(d,n\) coprime. The curvature smooth and fixed, (1) and boundedness of \(P_j\) in \(L^\infty\) imply \(\|\nabla_s P_j\|^2_{L^2}\le C_{E,\nabla}a_j\).

Take a subsequence weakly convergent in \(L^2(\operatorname{End} E)\) to \(P_\infty\). The distributional derivative vanishes: against any smooth test \(\phi\), integrate by parts with \(\nabla_s\), which is skew-adjoint for volume \(ds\,du\), and use \(\|\nabla_s P_j\|_2\to0\). By the stable-invariant-section hypothesis the limit is a scalar section; the pointwise traces equal \(r\) for every \(j\), hence \(P_\infty=(r/n)I\). It is important that \(P_\infty\) need not be a projection. Weak convergence suffices to evaluate the first term of (1) because the curvature is smooth at the fixed finite cutoff. Its limit is \((r/n)d\). But that first term is at least \(\deg(P_j E)\ge\lceil rd/n\rceil>rd/n\), contradiction. This proves stability for all sufficiently small \(a>0\). Compactness here is weak \(L^2\), not strong compactness of the projections as the anisotropic derivative degenerates.

## 2. Analytic Fredholm discreteness of exceptions

On the traceless bundle \(F_0=\operatorname{End}_0 E\) define the bounded operator family between fixed complex Hilbert spaces
\[
 D(a)=\nabla_s+i a\nabla_u:H^1(F_0)\longrightarrow L^2(F_0),\qquad \Re a>0.
\tag{2}
\]
It is holomorphic in \(a\); it is elliptic (the two real directional covectors span the cotangent space, and the real part of \(a\) is nonzero). Its Fredholm index is zero. For real \(a>0\) this follows from degree zero of \(F_0\) and genus-one Riemann–Roch; for complex \(a\) index is locally constant and the right half-plane connected. One can identify the target with \((0,1)\)-forms via the constant complex structure at real \(a\); the irrelevant normalization is nonzero. When \(E_a\) is stable, it is indecomposable (otherwise a direct summand destabilizes). By Atiyah 1957 Lemma 22, its endomorphism bundle in the coprime case is a direct sum of distinct torsion lines, exactly one trivial, so the traceless holomorphic kernel is zero. By index zero \(D(a)\) is invertible at such a small real \(a\).

Analytic Fredholm discreteness in this situation can be seen locally: at any parameter decompose domain/range into finite-dimensional kernel/cokernel plus closed complements. The complementary corner is invertible in a neighborhood by Neumann series. Invertibility of the full operator is equivalent to that of a finite square Schur complement holomorphic in \(a\). The determinant of this matrix either vanishes identically in a neighborhood or has isolated zeros. Along a chain of overlapping neighborhoods from any known invertible point, the identically-zero possibility cannot first occur (a neighborhood intersecting a previous region with isolated zeros contains invertible points). Consequently noninvertibility is discrete on this connected parameter domain. This is the standard analytic Fredholm theorem for a holomorphic Fredholm family of index zero; no bounds on the inverse are inferred.

If \(D(a)\) is invertible, \(E_a\) is indecomposable: any nontrivial holomorphic direct decomposition would give a nontrivial holomorphic projection, from which a scalar multiple of identity can be subtracted to obtain a nonzero traceless section. Conversely Atiyah's cited Lemma 22 proves injectivity for every indecomposable coprime \(E_a\). Thus the exceptional set is precisely the real slice of the discrete noninvertibility set. The stability assertion off this set also follows from the usual slope decomposition on an elliptic curve (unstable bundles split their distinct-slope HN filtration because \(\operatorname{Ext}^1(\text{lower},\text{higher})=\operatorname{Hom}(\text{higher},\text{lower})^*=0\)); it is unnecessary for any downstream determinant statement.

## 3. Native finite-\(p\) stable invariants are scalar, exactly

Use the genuine degree-one physical bundle and finite forward/inverse log-derivative connection in native_elliptic_chiral_rank_and_permutation_signature.md, §2. On End sections the scalar connection cancels and the stable derivative is
\[
 \nabla_{s,p}f=\partial_{v_s}f+[\Omega_{s,p}(x),f],\qquad
 \Omega_{s,p}=P_p(x)^*\partial_{v_s}P_p(x).
\]
Conjugate by the actual finite forward product, \(\tilde f=P_p fP_p^*\); then \(\partial_{v_s}\tilde f=P_p(\nabla_{s,p} f)P_p^*\), also distributionally. The deck relation is
\[
  \tilde f(x+z)=\operatorname{Ad}G_{L^p z}\,\tilde f(x).
\tag{3}
\]
These ordinary balanced deck adjoints commute exactly, diagonalizable on the usual finite Weyl basis, with eigenphases rational modulo integers of denominator \(N\) (scalar signs of the ordinary physical Weyls disappear under adjoint). On each diagonal fibre coordinate the allowed flat Fourier frequencies are \(m+\rho\), \(m\in\mathbb Z^2\), \(\rho\in N^{-1}\mathbb Z^2\) modulo \(\mathbb Z^2\). Stable invariance forces \((m+\rho)\cdot v_s=0\). The actual quadratic stable eigenline has irrational slope, so the only rational vector perpendicular to it is zero. Thus only the trivial deck character contributes, and its finite matrix fibre is the commutant of all \(G_{L^p z}\), equivalently all \(G_z\) because \(L^p\) is integral unimodular. The ordinary shift and clock act irreducibly; their commutant is exactly scalar. This proves the required hypothesis for all finite \(N,p\) in the literal model (oddness is needed only for the subsequent signed formula).

It follows that for each fixed finite \(N,p\) there exist real anisotropies \(a_{N,p}\) arbitrarily close to \(1\), in fact in any open interval of positive reals, for which the physical holomorphic bundle of the actual finite-\(p\) logarithmic connection is indecomposable. No uniformity of the distance to the exceptional set, eigenvalue gap, or gauge metric closeness is claimed. In particular it is permissible, for each fixed \(N,p\), to choose a generic \(a\) within an arbitrarily prescribed positive tolerance of \(1\). This removes the previously unverified indecomposability premise for *generic anisotropic finite-\(p\)* chiral identities.

## 4. Boundary for actual signed determinants

At generic finite cutoff and odd \(N\), the Atiyah decomposition gives \(\operatorname{Sym}^2\operatorname{End}(E_a)\simeq\Lambda^2\operatorname{End}(E_a)\oplus\operatorname{End}(E_a)\). For acyclic flat twists one can use the metric-invariant relative Dolbeault determinant theorem. At an exceptional anisotropy, the decomposable case may have positive-degree End summands: arbitrary flat twists need not make their Dolbeault operators acyclic, and the corresponding determinant can develop zeros. Thus generic anisotropy cannot be silently replaced by the exact value \(a=1\) in an acyclic zeta-determinant identity. Any later comparison at fixed finite time may choose \(a\) arbitrarily close to \(1\), but must justify its own continuous error bounds and treatment of eigenvalues near zero. In the actual infinite transport a mixed curvature distribution cannot be paired against a merely weakly convergent sequence \(P_j\) by this proof. No signed Heisenberg anti-root pulse, full native coherent rank, Half/J₂ or Sine₂ closure follows directly.

## 5. Both parity sectors of the actual isotropic Wilson form contain quadratically many coarse modes

Combining the generic anisotropy theorem with the curvature-energy theorem in native_elliptic_chiral_rank_and_permutation_signature.md gives a useful sharper **parity-wise lower-rank obstruction**. For odd \(N\) and fixed finite \(p\), choose any generic \(a\in[1/2,2]\) (even arbitrarily close to \(1\)). Its chiral kernel on \(F_N^{\otimes2}\) has even and odd dimensions \((N^2+1)/2\) and \((N^2-1)/2\) by the exact permutation character. The identity
\[
  \|(P_{s,p}+iaP_{u,p})f\|^2
  =\|P_{s,p}f\|^2+a^2\|P_{u,p}f\|^2
    +a\langle f,i[P_{s,p},P_{u,p}]f\rangle
\]
implies each chiral kernel vector has **isotropic** finite Wilson energy at most \(C\|[P_{s,p},P_{u,p}]\|_{\rm op}\|f\|^2\), with an absolute constant because \(a\in[1/2,2]\). Tensor permutation commutes exactly with all finite and true infinite real leaf generators; the coefficient tails give the same estimate with an additional \(C\lambda^{-2p}\) for the actual infinite isotropic Wilson form. Minmax separately in the two exact swap eigenspaces thus yields at least \((N^2+1)/2\) even and \((N^2-1)/2\) odd actual eigenvalues below a common threshold \(C((1+p)^2N^{-1}(\Lambda/\lambda)^{2p}+\lambda^{-2p})\). With \(p=\lceil1.3\log_\lambda N\rceil\) this is \(C N^{-1+\eta}\operatorname{polylog}N\) at the same fixed tiny exponent as above. These two lower bounds do not identify the *difference* of the actual spectral counts: there may be further modes in either parity and narrower eigenvalue distributions can differ. Nor do they compare exponentially thin leaf spectral overlaps or the anti-root pulse product. They certify that both sectors, not only a topological surplus on the even one, have genuine quadratically large near-horizontal coarse derivative rank.
