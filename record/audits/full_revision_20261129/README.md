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

Repaired twelve links in active research records; eight references in
byte-pinned source notes instead have documented
[archive destinations](../../../evidence/README.md#relocated-evidence-cited-by-hash-pinned-notes).
Source checks now cover these active records. The two manuscript jobs
have distinct names, and their reference audit rejects both duplicate
and unresolved TeX labels. No DOI or release files changed.

## Dimension parity and scope of possible generalizations

The [single midpoint construction](../../../mathematics/fixed-map/all_dimensions_midpoint_quantization_20261129.md)
provides a unitary cat quantization at both parities and matches the
original odd kernel up to scalar. The [Lean arithmetic](../../../formalization/Bgs/AllDimensionsChirpArith.lean)
checks the integer chirp and shear identities. This does not extend
any odd-modulus arithmetic or spectral asymptotics to even dimensions.
The original model document remains a byte-pinned replay input.

The [pressure-preserving lift obstruction](../../../mathematics/fixed-map/pressure_only_universality_obstruction_20261129.md)
exhibits a different analytic kick with the base pressure and a rigorous
full-spectrum failure of Sine₂, due to an exact finite tensor factor.
[Uniform linear-time trace decay](../../../mathematics/fixed-map/weak_sine2_linear_trace_necessary_20261129.md)
is a necessary consequence of weak Sine₂ on this or any family, using
only preserved local first moments and the limiting variance. Neither
result decides BGS-001 for the original symbol.

## Even projective period and finite Pell return

The [signed return calculation](../../../mathematics/fixed-map/even_pell_return_void_certificate_20261129.md)
gives the exact bare even period and a unit-window void bound
above 0.73 at the single dimension $N=2u_{203}$ and literal coupling.
A separate empty weak limit holds only for a stated varying-coupling regime.
The exact replay recomputes the literal coefficients and both block norms;
Lean checks the outer rational arithmetic, not the operator estimate.

## Integral sector transfer

The [sector identity](../../../mathematics/fixed-map/integral_intertwiner_sector_transfer_20261129.md)
allows arbitrary nonzero determinant at either dimension parity for the
maintained cat (the odd-base, even-index case uses a signed invariant sector).
It transfers a transformed kick in one specified sector, not the original
symbol at a changed coupling. The integer determinant and sign identities
are checked in Lean.

## Canonical scope of the open full-spectrum comparison

Aligned the bilingual README, registry, project frontier, manuscript
conclusion and Lean statement comments with the standalone model.
TRACE-005 concerns exact Haar U(N) subtraction on the **full** given
odd-dimensional family with uniform origin. A block law is a different
statement. A mixed-resolvent route must prove a sufficient implication;
an unconditional converse between these criteria is not asserted.
The separate [Lean reference algebra](../../../formalization/Bgs/TraceToeplitzAlgebra.lean)
proves the diagonal sum and Hermitian symmetry from the kernel input,
not the analytic CUE comparison. Neither open claim changes status.

## Second finite even return and signed generator

The [grouped comparison](../../../mathematics/fixed-map/even_pell_r205_grouped_return_20261129.md)
bounds the unit-interval void probability above 0.42 at one dimension
N=2u_205 and the literal coupling. The exact [signed projection](../../../mathematics/fixed-map/even_pell_signed_first_order_projection_20261129.md)
evaluates the first-order Floquet generator at even Pell dimensions for
odd r>=7. Neither result proves a fixed-coupling spectral limit.

## Both sectors of the index-two cover

The [full-cover formula](../../../mathematics/fixed-map/full_index_two_cover_and_companion_20261129.md)
fixes the relative scalar between the two blocks and gives the signed
bare companion trace table. At one dimension the **transformed** literal
cover has unit-window void probability greater than 0.62; this is not the
untransformed certificate at the same dimension or an asymptotic theorem.
The loop replay checks both source returns separately.

## Invariant deck characters beyond the identity-parity hypothesis

The [lattice criterion](../../../mathematics/fixed-map/odd_base_even_cover_invariant_character_20261129.md) gives a necessary and sufficient
condition for an invariant deck sector at odd base and even lift. It
distinguishes the existence of an invariant sector from the existence
of a half-period correction. An index-two example has no invariant
sector and exact pairing, but its CUE obstruction uses two separated
origins and does not concern the original fixed one-origin Sine2 law.

## All deck cycles and two distinct spectral tests

The [phased orbit decomposition](../../../mathematics/fixed-map/integral_cover_cycles_20261129.md) computes each finite
cover spectrum, including the relative phases. At index seven the
cube fails the usual one-window Sine2 test, and the unpowered cover
fails a different two-window test at separated origins. Neither is
a one-origin limiting statement for the original fixed map.

## Exact index-seven Pell orders and finite full-cover departures

The [index-seven analysis](../../../mathematics/fixed-map/index_seven_pell_void_20261129.md)
gives the exact bare projective order at every odd index r ≥ 3. At
r = 199, 201, 203 and cover coupling 10⁻⁸⁰/7 its full transformed
unit-window void exceeds 0.9837, 0.7765 and 0.4363, respectively. A signed-harmonic
return extends finite separation to r = 205, with void above 0.47
versus finite Haar below 0.182.
The separate three-origin mixed-occupancy deficit survives a quantified
sector leakage budget. No original-symbol or one-origin asymptotic
assertion is made. The [arithmetic replay](../../../computations/verification/index_seven_pell_void_replay.py)
verifies the finite inputs and all candidate divisors up to r = 999.

## A common finite void comparison

The [folded-phase inequality](../../../mathematics/fixed-map/folded_return_void_20261129.md)
strengthens four already certified finite results without changing
their return estimates. The [six-polynomial reference](../../../mathematics/fixed-map/finite_cue_unit_window_enclosure_20261129.md)
certifies both sides of the finite Haar unit-window void probability.
The four applications keep separate the literal, double-cover and
index-seven symbols and their couplings.

## Finite original-symbol bounds at three eightfold Pell dimensions

For the original symbol and the literal coupling, the
[eightfold certificate](../../../mathematics/fixed-map/even_pell_eightfold_20261129.md)
gives void \(>0.8933,0.6463,0.64267\) in dimensions \(8u_{199},8u_{201},8u_{203}\)
respectively. At \(r=203\) the top two commutator levels use signed
parity cancellation; two exact implementations agree on every
retained squared norm. This is not a fixed-coupling asymptotic
statement.

## CRT factorization and all-time nontranslation of the literal kick

In [the CRT analysis](../../../mathematics/fixed-map/even_crt_nonfactorization_20261129.md),
the kicked operator in CRT position coordinates does not factor at any
nonzero real algebraic coupling. Perturbatively there is a quantitative
normalized distance bound. At every fixed nonzero real coupling, for
fixed small factor and growing coprime factor, the reduced channel tends
to the depolarizing channel. The classical input is an all-time
obstruction to translation symmetry established by two different
equilibrium shears. This is not a statement about microscopic spacings.

## Successor crowding at finite literal Pell dimensions

The [level-rooted comparison](../../../mathematics/fixed-map/successor_crowding_20261129.md)
uses capped window counts, fourth-chord returns and a finite Haar Cauchy
bound. At dimension 2u203 and literal coupling, over 10.1% of indexed
levels have ten successors within one mean spacing, versus Haar
random-level probability below 10⁻⁷³. Twenty successors within two
spacings have the same literal lower bound versus Haar below 10⁻²⁴².
These probabilities root at a level, not at a uniform window origin.
The fixed-coupling limit remains open.

The same note also gives a sublevel stability estimate, a finite overflow
correction and a full layer-cake constraint. Lean checks the abstract
positive-linear-functional rearrangement, not the spectral identity.

### Growing dyadic Pell towers

The [nonlinear return bound](../../../mathematics/fixed-map/even_pell_growing_return_20261129.md)
makes the error uniform when the power of two in the dimension grows. The
modulo-odd reduction and correlated 2-adic lag count are both included.
The new weak limit is for varying couplings tending to zero; it has no
implication for the literal fixed-coupling microscopic limit. Exact Python:
410,496 clustered gap controls, 256,384 lag controls, and 1,120 signed
quarter cases. Pinned Lean proves exactly the improved norm congruence.

### Odd literal dimension: the prescribed band-two comparison

The [finite signed and bounded deficits](../../../mathematics/fixed-map/inert_band_two_20261129.md)
use the actual prescribed test and a certified inert odd dimension.
The exact smoother replay, prime and operator input arithmetic, and
Lean terminal inequalities are distinct from the analytic arguments.
No infinite subsequence or Sine₂ claim is asserted.
