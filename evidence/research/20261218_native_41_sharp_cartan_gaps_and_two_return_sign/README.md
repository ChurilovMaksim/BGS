# Reproduction: sharp Cartan gaps and a conditional two-return sign test

[BGS-TRACE-830](../../../mathematics/fixed-map/physical_native_41_n33_sharp_cartan_small_gaps.md) · [BGS-TRACE-831](../../../mathematics/fixed-map/physical_native_41_n33_two_return_canonical_sign_certificate.md) · [Hash receipt](receipt.json).

TRACE-830 is a stronger finite gap statement using TRACE-825 as its only dynamical input and explicit finite CUE/Sine-two benchmark inequalities. TRACE-831 gives an exact conditional certificate for the whole native unshifted form factor; the second return required by it is not evaluated. Independent internal review checked the Cartan packing endpoints, rational reference enclosures, polynomial nonnegativity by Bernstein subdivision, and weighted Cauchy. No Lean certificate or external referee report is asserted for these proofs.

From the root run:

- `python -B computations/verification/replay_native_41_n33_sharp_cartan_small_gaps.py` (also run with `-OO`)
- `python -B computations/verification/replay_native_41_n33_two_return_canonical_sign_certificate.py` (also run with `-OO`)

The outputs in normal and optimized Python are byte-identical for each script. These small replays perform rational scalar checks only. They neither diagonalize the physical operator nor recompute TRACE-825 nor its still-unknown whole trace at the thirteenth return.
