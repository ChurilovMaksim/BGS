# Exact plane one-parameter stable/unstable transport and spectral averaging: a native quantum counterpart

**Scope.** Gives an exact plane-unitary group formulation of stable and unstable relative transports and their covariant averaging, rather than approximating large real rectangle sides by smooth classical flows. This is a structural mechanism; no spectral mixing/rank estimate for the resulting unitary groups is asserted.

Let \(\mathcal H=L²(\mathbb R)\) be the actual plane Bloch quantization at fixed odd N, with physical \(\hbar=(2\pi N)^{-1}\), ordinary real Weyl translations \(\mathcal T_d\) in physical displacement units, periodic kick K and metaplectic M, U=KM. Only the exact plane algebra, already underlying the actual fractional Bloch chart, is used. In particular \(\|\mathcal T_d^*K\mathcal T_d-K\|\le C N\tau |d|\) by periodic finite Fourier translation and unitary Duhamel; \(\mathcal T_{Ld}=M\mathcal T_d M^*\) exactly up to the fixed metaplectic scalar (which cancels).

Let e_s,e_u be real stable and unstable eigenvectors of L. Define

```math
V_s(t)=\lim_{j\to\infty} U^{-j}\mathcal T_{\lambda^{-j}t e_s/N}U^j,
\qquad
V_u(t)=\lim_{j\to\infty} U^{j}\mathcal T_{\lambda^{-j}t e_u/N}U^{-j}.
\tag{1}
```

These limits exist in operator norm for each real t, uniformly on compact sets: compare consecutive terms by one translated kick after exact bare covariance, whose norm cost is ≤Cτ|t|λ^-j. For the inverse clock use the reversed unitary kick comparison; same estimate. Each finite-j map is a strongly continuous one-parameter unitary group because its Weyl argument is collinear and symplectic phase is zero. Uniform convergence on compact t preserves both the group law and strong continuity. Thus the limits are genuine unitary groups with selfadjoint Stone generators \(B_s,B_u\),

```math
V_s(t)=e^{itB_s},\qquad V_u(t)=e^{itB_u}.
```

Let \(\ell_s(\hat z),\ell_u(\hat z)\) be the ordinary affine selfadjoint translation generators, so \(\mathcal T_{t e/N}=e^{it\ell_e(\hat z)}\). The finite-j generators in (1) are \(B_{s,j}=\lambda^{-j}U^{-j}\ell_sU^j\), and similarly inverse for u. Their consecutive differences extend to bounded selfadjoints of norm O(τ λ^-j): differentiate the exact translated kick comparison at t=0 using finite Fourier bounded generator derivative. Thus \(B_{s,j}=\ell_s+E_{s,j}\) with a norm-convergent bounded perturbation sequence on the common affine coordinate domain. The limit \(\ell_s+E_s\) is selfadjoint on that domain by the bounded perturbation theorem and its unitary group equals (1) by Duhamel. In particular

```math
B_s=\ell_s+E_s,\quad B_u=\ell_u+E_u,\qquad
\|E_s\|+\|E_u\|\le C\tau.\tag{2}
```

The periodic parts E_s,E_u commute with integer **physical** lattice deck translations, as follows also from the exact covariance below. Their scalar-free Bloch fibers agree, with orientation-consistent sign, with the bounded actual discounted derivative generators A_s,A_u developed in the prior open connection note. Indeed \(\mathcal T_{-t e_s/N} V_s(t)\) is precisely the normalized relative stable comparison in the appropriate moved fractional chart; differentiate at zero to subtract the affine translation generator. The same holds for unstable. No continuous fractional displacement is here claimed to be a closed single-fiber pulse.

Clock covariance is exact:

```math
U V_s(t)U^*=V_s(\lambda^{-1}t),\qquad
U V_u(t)U^*=V_u(\lambda t).
```

For any integer physical deck n∈Z², periodic K commutes with \(\mathcal T_n\), and \(U^j\mathcal T_n U^{-j}=\mathcal T_{L^j n}\) up to scalar. Symplectic Weyl covariance then yields

```math
\mathcal T_n V_e(t)\mathcal T_n^*=
 e^{\pm 2\pi i t\sigma(n,e)} V_e(t),\qquad
\mathcal T_n B_e\mathcal T_n^*=
 B_e\pm 2\pi\sigma(n,e)I.\tag{3}
```

The dense real set of these affine spectral shifts for the irrational eigenline implies \(\operatorname{spec}(B_e)=\mathbb R\). It does not by itself imply simple or absolutely continuous spectral multiplicity. Likewise the exact clock scaling is a strong constraint but not a spectral mixing proof.

## Connection transport and averaging in the periodic algebra

Let \(\mathfrak M_N\) be the algebra of bounded operators commuting with both physical integer deck translations (the Bloch direct-integral matrix algebra). Its canonical trace is Haar base average of normalized matrix trace, denoted τ_N. By (3), \(\operatorname{Ad}V_s(t)\) and \(\operatorname{Ad}V_u(t)\) preserve this algebra. In the exact scalar-free fractional chart, they act as base translation along the corresponding eigenline combined with the actual relative S/T transport; this follows directly by taking the finite products in (1) and the chart identification, hence with the same signs/decks as the actual holonomy dictionary. They preserve τ_N, since base translation preserves Haar and the fiber actions are unitary. Therefore they extend to strongly continuous unitary groups on the trace Hilbert space \(L²(\mathfrak M_N,\tau_N)\).

For a bounded curvature marker D_N(a) (e.g. the normalized log of a small actual real rectangle), its stable transported time average has exact interpretation

```math
\mathcal M_{s,T}(D_N)=T^{-1}\int_0^T
 \operatorname{Ad}V_s(t)(D_N)\,dt .
```

The unitary mean ergodic theorem gives the normalized-HS limit as \(T\to\infty\) for each fixed N: the orthogonal projection onto the fixed space of this stable group, equivalently onto \(L²\) of the relative commutant with B_s (with the usual affiliation interpretation). The corresponding UCP average on bounded matrices/sections is a trace-preserving average of actual conjugations. This is an exact quantum counterpart of the smooth regularized curvature flow average. Crucially its limit is a **spectral commutant conditional expectation**, not automatically the classical coordinate-only reciprocal marginal density. Interchanging N→∞ and T→∞, or asserting spectral simplicity of B_s from (2)–(3), would require new analysis.

## Conditional observability and the remaining spectral problem

The actual three-loop identity provides every polynomial real Wilson rectangle up to inverse-polynomial error as a product of genuine integer holonomies. Rectangles based at displaced points and parallel transported to a common base can be compared by exact rectangle tiling and same-leaf composition; the relevant finite path factors must be kept rather than replaced by free ordinary translations. Thus covariantly transported curvature markers are the natural *actual* family on which one may try averaging and Lie generation.

If near-invariant vectors under the true integer library furnish small additive defects for such transported curvature logarithms, any finite convex average retains the same defect, without multiplying by the number of samples. The exact group description above shows which operator averages would be needed. It still leaves the central quantum problem: identify those spectral strip averages of actual curvature at polynomial times, with enough independent positive covariance to give a sublinear near-mode rank. The bounded perturbation of an affine generator (2) makes spectral localization plausible but is far from a proof of a smooth coordinate-only observable; its generator may have singular spectral behavior precisely because the actual structural conjugacy is noncanonical. No actual F₂, Half, J₂, or BGS closure is asserted.
