# Independent controls: opposite arc sources, mixing Gram, and physical marked gaps

* `python3 replay_two_end_exact.py` (stdlib, <1 s) generates
  `two_end_exact_receipt.json`. Exhaustive small raw spatial differences and
  3,000 further arbitrary lifted integer words check equality of the right
  harmonic label to $u_{\ell-1}$ times its left counterpart. Independent
  integer inverse/forward mode selection and 320 arbitrary-test rotated
  Gram Bessel windows are also checked. These are finite algebra controls,
  not evidence of large-clock spectral mixing.
* `python3 replay_two_end_unitaries.py` (mpmath/NumPy/SciPy, about 12 s)
  generates `two_end_unitary_receipt.json`. Compare concentrated physical
  source $a+bu_{\ell-1}$ with separate first/last sources, retaining
  centered HS endpoint multipliers, across 64 complete native character
  words (odd dimensions 3 and 5, bare, literal, and stress pins). Other
  rows compare an independently constructed pair of stationary entrance/
  exit words at lengths 5 to 40. Native word comparisons use 95 decimal
  digits. Unitary Schur diagonalization of the resulting small stationary
  meters uses binary64 only for the separate positive transport-pairing
  formula, not for estimating a literal $10^{-80}$ perturbation.
* `python3 replay_marked_spectral_blocks.py` (mpmath, 120 digits, ~2 s)
  generates `marked_spectral_blocks_receipt.json`. Use the actual N=7
  scalar-kick spectral projectors (ranks 2,2,3) of the frozen operator
  and the full length-38 numerical-endpoint relative echo. The direct
  transition weights are compared with nine signed-lag trace identities,
  including the generally different sign-reversed harmonic, and the exact
  mass decomposition after centering. This avoids diagonalizing a nearly
  degenerate matrix at insufficient numerical precision.
* `lean TwoEndClockMixingGuard.lean` with Lean 4.33.1 validates the
  forward-vs-backward momentum rejection, residual location, screening
  congruence and opposite incoming/outgoing bare horizontal frequencies.
  Standard Lean dependencies are in `two_end_clock_mixing_lean.txt`.
  The logarithmic-time Egorov estimates, real analytic spectral density,
  positivity and density-one eigenstate conclusions are mathematical
  arguments, **not** Lean-formalized in this packet.

The necessary mathematical ancestors are the mixed Dirichlet arc, the
centered all-Weyl scattering construction, the single-end tracial
calculus/lacunary calibration, the true fixed-map midpoint model and
FM-018/O11 on Gibbs mixing of physical area. No other checkout is needed
for the finite replay scripts, which share their local helper functions.
