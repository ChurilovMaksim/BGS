# Independent audit of fixed physical broad-box POVM collision/entropy floor

**PASS** for exact source SHA256
`e47738cce06ed4a22f2b3f0bf9cff95c5378261aecdb22f411ad2c13e7f166bb`
(`native_arbitrary_povm_bidirectional_entropy_floor.md`), conditional for its native
application on its stated ragged projective input `be02e65e…`. The finite measurement
theorem itself does not need any physical hypothesis.

Independently checked the positivity trace step, HS weighted Cauchy–Schwarz in both
directions (the denominator is the trace of the **opposite** effect), the rank-N
largest-eigenvalue LP comparison including ties and zero eigenvalues, positivity of
the discarded effects, and $TT^*\le I$ before squaring singular values. A square
polar unitary completion exists even when eigenvectors chosen at ties are dependent.
Because the discarded effects are positive, their summed trace norm is exactly
$L$. The trace-norm product argument uses the sums of the squared block HS norms
and therefore has no dependence on the number of outcomes. Both the POVM and PVM
differences are Hermitian in the TV estimate and both telescoped other measurements
are complete; arbitrary small marginals do not enter a denominator in the TV argument.
The global 3-Lipschitz collision bound uses a common larger row denominator and handles
zero marginals separately. The factual historical source was independently checked
against the author's arXiv:2103.14126v2 Theorem 1.2 and journal DOI
10.5802/crmath.326 (Comptes Rendus Mathématique 360 (2022), 549–560, Theorem 2).
It treats the same general POVM orthogonalization problem; this proof does not
appropriate that theorem as a new physical result.

The new linear comparison is valid pointwise in *every* unitary, not merely on the
given ensemble. With $T_i,V_i$ kept in the same column order, the squared outgoing
component of $T_i$ is bounded by the squared distance to $V_i$; sum and use the
full polar trace defect. $\sqrt E_i\ge E_i$ is valid since each effect is a positive
contraction. The amplitude identity and exact completeness give the normalized direct-sum
triangle bound $2\sqrt{\alpha_E}+2\sqrt{\alpha_F}\le4\sqrt g$. Strict dual
majorities form a partial matching, but ties or unmatched rows/columns need not be
routed: omitted original probability is at most $4g$, and the square of the norm of
the complementary-amplitude projection in the rounded system is at most $36g$.
For any selected partial matching each directional deficit of the new distribution
is at most twice its unselected mass; hence the claimed pointwise 72 factor. Applying
balance at $\epsilon/2$, only after controlling the changes in the marginalized traces,
retains the *same* exponent. Shannon is bounded through the scalar entropy lower bound,
not through any false alphabet-independent TV continuity estimate.

Independent alternative proof: `native_povm_linear_risk_transfer.md`
SHA256 `c3a2632782b0fc4f14e470d33c4075dd372d89a23a1b2b3c271ffb933e79f023`.
It obtains a factor 50 by stacking the two original MAP-decoding failure events;
it also gives two-sided comparisons of arbitrary rare-event risks under the same
two fixed PVMs, with label-dependent events permitted. The original paper's 72
factor is fine and need not be altered to match the check. The earlier threshold
rounding route `6346733f…` is a weaker independent working proof, **not an
additional independent registered result**.

Finite replay `verify_povm_linear_risk_independent.py` SHA256
`3faf9c6f7e492da99e533cacc9aefddf2df98eff288fec170a811fa58a4b10f0`:
4,095 exact scalar decoder tables including zeros; 360 exact fractional spectral
selections; 270 floating-point PSD/measurement/SVD checks (110 noncommuting-source,
45 small-defect, 9 rank-deficient polar cases). Tests pointwise 72, independent MAP
50, the amplitude/Hellinger and TV bounds, and the singular polar construction.
Normal Python passed; -O, -OO and PYTHONOPTIMIZE=1 stop at an explicit guard.
`NativePovmLinearRiskFinite.lean` SHA256
`1201c348bf70fcd171ad4f0895098f1b072973fbb9d5ab675bc6fcb5477a5ce7`:
nine declarations compiled on pinned Lean 4.33.1; no sorryAx, only standard
kernel axioms. The Lean source certifies finite natural-number accounting kernels
with denominators cleared (majority uniqueness, polar/selected-mass arithmetic,
linear 72 and MAP accounting), not matrix decomposition, semigroup statistics,
the analytic physical hypotheses, or full BGS. Exact logs: `povm-finite.log`
ff1e2328…, `povm-lean.log` bda3ba10….
