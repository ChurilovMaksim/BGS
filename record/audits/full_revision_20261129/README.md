# Full revision: reviewed units and remaining coverage

This is the working scientific audit, starting at main
[6a4930d](https://github.com/ChurilovMaksim/BGS/commit/6a4930d99001c1f679beb961d6349bb955ed658a).
The registered baseline has 448 claims. Presence of a registry link, exact
finite arithmetic, a compiled proposition, and a complete analytic proof
are different kinds of evidence. This log records reviewed portions, not
an assertion that every claim was re-proved.

| Unit | Work in this pass | Still outside this pass |
| --- | --- | --- |
| FM-001, model and Weyl conventions | Reconstructed the modular matrix-kernel identity and checked lift signs, the ordinary half-shift, and the order of the classical pullback against the raw quantization. | Full classical centralizer and fixed-coupling quantitative audit. Existing Lean proves the coefficient dictionary, not all of FM-001. |
| FM-021, cyclic diagonals | Reconstructed the unmarked cyclic multiplicity and proper-divisor bound; the Frobenius estimate upgrades diagonal removal to uniform absolute summability and therefore includes weights meeting zero. | This uses the existing FM-021 position-chain estimate; the four-branch parametrix was not re-proved in this pass. No signed nonrotation estimate or Lean proof of the analytic limit is claimed. |
| RES-006, scalar pair comparison | Checked the Poisson normalization and adjoint pair kernel. Uniform Taylor expansion gives the sharp leading comparison constant \(1/(3N)\) over arbitrary unitary spectra on compact positive \(s\)-sets. | No limit for the fixed model, higher joint traces, or formal proof of the spectral identity. |
| TRACE-005 and BGS-001 | Aligned the fixed-family question with the standalone full-spectrum formulation, its established ramp subtraction, and the exact scope of the known reversor exclusion. | Both remain open. Lean's existing Fourier and hierarchy definitions are statements, not a signed comparison proof. |
| Workspace replay | Reproduced a verifier overwriting retained evidence in source-archive mode. The runner now isolates byte-identical inputs and hashes fresh outputs; added regression tests for the path and refusal to reuse staging. | This addresses the audited verifier, not a certificate of side-effect freedom for every program. |

## Additional finite checks of the model conventions

The [Lean covariance module](../../../formalization/Bgs/FrozenWeylCovariance.lean)
covers the two kernel products over an arbitrary finite commutative
phase ring with an inverse of eight, as well as the midpoint parity.
It was compiled individually with the pinned toolchain. Separately,
the [independent rational replay](fm001_period_three_replay.py) checks
the four fixed-point gradients and Hessians and the three published
period-three intervals. Run it with ordinary Python and assertions
enabled. It does not prove the nonlinear interval propagation,
the uniform quadratic remainder, or the centralizer classification.

## Finite Pell certificate and editorial checks

The second-return certificate now verifies the order and moment inputs
at the single dimension \(N=u_{207}\):
\(\lvert N^{-1}\operatorname{Tr}U_N^{414}\rvert<0.689061\).
See the [proof](../../../mathematics/fixed-map/pell_u207_spherical_certificate_20261129.md),
[execution scope](../../../evidence/research/20261129_u207_certificate/README.md)
and [Lean geometry](../../../formalization/Bgs/PellSphericalTransfer.lean).
The Lean result is about real inner-product projections and rational
inequalities; it does not certify the whole numerical pipeline.

Repaired thirteen links in active research records; seven references in
byte-pinned source notes instead have documented
[archive destinations](../../../evidence/README.md#relocated-evidence-cited-by-hash-pinned-notes).
Source checks now cover these active records. The two manuscript jobs
have distinct names, and their reference audit rejects both duplicate
and unresolved TeX labels. No DOI or release files changed.

## Dimension parity

Finite stochastic and Hilbert-space comparisons need not assume \(N\)
odd when their matrix hypotheses are given directly. The maintained
quantization uses \(2^{-1},8^{-1}\) modulo \(N\) and a parity convention
for integer Weyl lifts, so its conclusions are still stated on odd
dimensions, with no primality restriction unless an individual theorem
says otherwise. An even-dimensional extension would have to specify a
quantization and check the covariance and symmetry-class hypotheses;
none is inferred from this audit.
